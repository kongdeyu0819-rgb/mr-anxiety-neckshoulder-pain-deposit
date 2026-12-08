# egger_wm_recompute.R
# Standard MR-Egger / weighted median / IVW recomputation for PRI ms 3082992 (R6).
# This script produces the standard re-fit outputs described in HARMONISATION.md.
#
# Run FROM THIS SCRIPT'S DIRECTORY (relative entry point):
#   cd "<package>/analytical_outputs/code"
#   Rscript egger_wm_recompute.R
#
# Input is read ONLY. Paths are resolved relative to this script's own
# directory, so the entry point runs unchanged from a fresh copy of the
# package (as analytical_outputs/code/ or verification/code/) with no
# absolute/non-ASCII path literals in the source.

suppressPackageStartupMessages(library(TwoSampleMR))

# ---- resolve paths at runtime (relative to the working directory) ----
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(trailingOnly = FALSE), value = TRUE)[1])
script_dir  <- normalizePath(dirname(script_path))
data_path   <- normalizePath(file.path(script_dir, "..", "original_outputs", "real_snp_data.csv"))
if (!file.exists(data_path)) {
  stop("Input not found at ", data_path,
       " - run this script from the analytical_outputs/code directory of the package")
}

cat("script dir :", script_dir, "\n")
cat("input data :", data_path, "\n")

# ---- instrument selection (primary analysis) ----
dat  <- read.csv(data_path, stringsAsFactors = FALSE)
inst <- dat[as.character(dat$mr_keep) == "TRUE" & dat$pval.exposure < 5e-8, ]
cat("rows total :", nrow(dat), "\n")
cat("N SNPs     :", nrow(inst), "\n")
stopifnot(nrow(inst) == 40L)

# ---- harmonise to exposure effect allele; action=2 keeps all 40 ----
ex <- inst[, c("SNP","beta.exposure","se.exposure",
               "effect_allele.exposure","other_allele.exposure",
               "eaf.exposure","id.exposure","exposure")]
ou <- inst[, c("SNP","beta.outcome","se.outcome",
               "effect_allele.outcome","other_allele.outcome",
               "eaf.outcome","id.outcome","outcome")]
h  <- harmonise_data(ex, ou, action = 2)
h  <- h[h$mr_keep, ]
cat("harmonised SNPs:", nrow(h), "\n")
cat("bx<0 before internal re-orientation:", sum(h$beta.exposure < 0), "\n")
stopifnot(nrow(h) == 40L)

# ---- reproducibility settings ----
SEED     <- 20261204L
NBOOT    <- 10000L
p        <- default_parameters()
p$nboot  <- NBOOT

# ---- TwoSampleMR estimators ----
# mr_egger_regression internally re-orients to bx>0, fits lm(by ~ bx,
# weights=1/se_out^2), and uses SE = nominal_SE / min(1, sigma) (the standard
# clipped residual-variance rule). p-value is t-based (df = n-2).
set.seed(SEED)
ivw <- mr_ivw(h$beta.exposure, h$beta.outcome, h$se.exposure, h$se.outcome, p)
eg  <- mr_egger_regression(h$beta.exposure, h$beta.outcome, h$se.exposure, h$se.outcome, p)
# mr_weighted_median uses a Gaussian-perturbation bootstrap (nboot) for its SE
# and a normal-approximation p-value; seed is set immediately before the call.
set.seed(SEED)
wm  <- mr_weighted_median(h$beta.exposure, h$beta.outcome, h$se.exposure, h$se.outcome, p)

# ---- helpers: log-scale Wald CI and two-sided normal p ----
wald <- function(b, se) {
  c(b = b, se = se, OR = exp(b),
    lo = exp(b - 1.96 * se), hi = exp(b + 1.96 * se),
    p_z = 2 * pnorm(abs(b / se), lower.tail = FALSE))
}

eg_s   <- wald(eg$b,   eg$se)
eg_i   <- wald(eg$b_i, eg$se_i)
wm_s   <- wald(wm$b,   wm$se)

# ---- independent base-R WLS cross-check (no TwoSampleMR helper functions) ----
# X = [1, bx], bx re-oriented positive, weights 1/sy^2,
# residual variance sigma^2 = sum(w*resid^2)/(n-2),
# Var(beta) = (X'WX)^-1 * max(1, sigma^2)  (same clipping as TwoSampleMR).
wls_egger <- function(bx, by, sy) {
  s  <- sign(bx); s[s == 0] <- 1   # capture orientation BEFORE abs()
  bx <- abs(bx); by <- by * s
  w  <- 1 / sy^2
  X  <- cbind(1, bx)
  XtW <- t(X) %*% (w * X)
  bhat <- solve(XtW, t(X) %*% (w * by))
  resid <- as.vector(by - X %*% bhat)
  sig2 <- sum(w * resid^2) / (length(bx) - 2L)
  V  <- solve(XtW) * max(1, sig2)
  se <- sqrt(diag(V))
  list(b = bhat[2], se = se[2], b_i = bhat[1], se_i = se[1],
       sigma = sqrt(sig2),
       p_slope_z = 2*pnorm(abs(bhat[2]/se[2]), lower.tail=FALSE),
       p_int_z   = 2*pnorm(abs(bhat[1]/se[1]), lower.tail=FALSE))
}
chk  <- wls_egger(h$beta.exposure, h$beta.outcome, h$se.outcome)
chk_signed <- NULL
{
  # same WLS but WITHOUT re-orientation (contrast to the manuscript's signed fit)
  bx <- h$beta.exposure; by <- h$beta.outcome; sy <- h$se.outcome
  w <- 1/sy^2; X <- cbind(1, bx)
  XtW <- t(X) %*% (w*X)
  bhat <- solve(XtW, t(X) %*% (w*by))
  resid <- as.vector(by - X %*% bhat)
  sig2 <- sum(w*resid^2)/(length(bx)-2L)
  se <- sqrt(diag(solve(XtW)*max(1,sig2)))
  chk_signed <- list(b=bhat[2], se=se[2], b_i=bhat[1], se_i=se[1],
                     sigma=sqrt(sig2),
                     p_slope_z=2*pnorm(abs(bhat[2]/se[2]),lower.tail=FALSE),
                     p_int_z=2*pnorm(abs(bhat[1]/se[1]),lower.tail=FALSE))
}

# ---- emit results ----
fmt <- function(x, d = 6L) formatC(x, format = "f", digits = d)
out <- c(
  "=== egger_wm_recompute results ===",
  sprintf("R: %s | TwoSampleMR: %s", R.version.string,
          as.character(packageVersion("TwoSampleMR"))),
  sprintf("instruments: %d | seed: %d | WM nboot: %d | action: 2", nrow(h), SEED, NBOOT),
  "",
  "--- MR-Egger slope (TwoSampleMR, oriented to bx>0) ---",
  sprintf("b=%s se=%s OR=%s CI95=%s-%s p_z=%s p_t(df=%d)=%s",
          fmt(eg_s["b"],9), fmt(eg_s["se"],9), fmt(eg_s["OR"],6),
          fmt(eg_s["lo"],6), fmt(eg_s["hi"],6),
          formatC(eg_s["p_z"],format="e",digits=6), nrow(h)-2L,
          formatC(eg$pval,format="e",digits=6)),
  sprintf("sigma=%.9f  Q_Egger=%.6f df=%d p=%.6f",
          eg$mod$sigma, eg$Q, eg$Q_df, eg$Q_pval),
  "",
  "--- MR-Egger intercept (TwoSampleMR) ---",
  sprintf("b_i=%s se_i=%s p_z=%s p_t(df=%d)=%s",
          fmt(eg_i["b"],9), fmt(eg_i["se"],9),
          formatC(eg_i["p_z"],format="e",digits=6), nrow(h)-2L,
          formatC(eg$pval_i,format="e",digits=6)),
  "",
  "--- Weighted median (TwoSampleMR, built-in bootstrap SE) ---",
  sprintf("b=%s se=%s OR=%s CI95=%s-%s p_z=%s",
          fmt(wm_s["b"],9), fmt(wm_s["se"],9), fmt(wm_s["OR"],6),
          fmt(wm_s["lo"],6), fmt(wm_s["hi"],6),
          formatC(wm_s["p_z"],format="e",digits=6)),
  "",
  "--- Cochran's Q from the IVW model (reported diagnostic) ---",
  sprintf("Q=%.6f df=%d p=%.6f sigma=%.9f",
          ivw$Q, ivw$Q_df, ivw$Q_pval, sqrt(ivw$Q/ivw$Q_df)),
  "",
  "--- base-R WLS cross-check (oriented; should match TwoSampleMR Egger) ---",
  sprintf("slope b=%s se=%s p_z=%s OR=%s",
          fmt(chk$b,9), fmt(chk$se,9),
          formatC(chk$p_slope_z,format="e",digits=6), fmt(exp(chk$b),6)),
  sprintf("intercept b=%s se=%s p_z=%s sigma=%.9f",
          fmt(chk$b_i,9), fmt(chk$se_i,9),
          formatC(chk$p_int_z,format="e",digits=6), chk$sigma),
  "",
  "--- base-R WLS cross-check (signed, NOT re-oriented; contrast) ---",
  sprintf("slope b=%s se=%s p_z=%s OR=%s CI95=%s-%s",
          fmt(chk_signed$b,9), fmt(chk_signed$se,9),
          formatC(chk_signed$p_slope_z,format="e",digits=6),
          fmt(exp(chk_signed$b),6),
          fmt(exp(chk_signed$b-1.96*chk_signed$se),6),
          fmt(exp(chk_signed$b+1.96*chk_signed$se),6)),
  sprintf("intercept p_z=%s", formatC(chk_signed$p_int_z,format="e",digits=6))
)
res_path <- file.path(script_dir, "..", "original_outputs", "egger_wm_recompute_results.txt")
writeLines(out, res_path)
cat(paste(out, collapse = "\n"), "\n")
cat("\nwritten:", res_path, "\n")

# ---- machine-readable frozen numbers ----
tab <- data.frame(
  quantity = c("egger_slope_OR","egger_slope_CI_lo","egger_slope_CI_hi",
               "egger_slope_p_z","egger_slope_p_t","egger_slope_b","egger_slope_se",
               "egger_intercept_b","egger_intercept_se","egger_intercept_p_z","egger_intercept_p_t",
               "wm_OR","wm_CI_lo","wm_CI_hi","wm_p","wm_b","wm_se",
               "Q_ivw","Q_df","Q_p"),
  value    = unname(c(eg_s["OR"],eg_s["lo"],eg_s["hi"],eg_s["p_z"],eg$pval,eg$b,eg$se,
               eg_i["b"],eg_i["se"],eg_i["p_z"],eg$pval_i,
               wm_s["OR"],wm_s["lo"],wm_s["hi"],wm_s["p_z"],wm$b,wm$se,
               ivw$Q,ivw$Q_df,ivw$Q_pval)),
  stringsAsFactors = FALSE
)
csv_path <- file.path(script_dir, "..", "original_outputs", "egger_wm_results.csv")
write.csv(tab, csv_path, row.names = FALSE)
cat("written:", csv_path, "\n")
