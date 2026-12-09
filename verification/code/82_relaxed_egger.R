# 82_relaxed_egger.R
# Reproduces the reported relaxed-threshold (182-instrument) MR-Egger slope and
# intercept for PRI manuscript 3082992 from the deposited variant-level data.
#
# This file exists so that the statement "the relaxed-threshold MR-Egger slope
# is reproducible from real_snp_data.csv" is backed by a runnable entry point
# with a printed output, not only by an archived CSV row. It applies the SAME
# estimator definition as code/egger_wm_recompute.R (its wls_egger function):
# orient beta.exposure to the exposure-increasing allele, weights 1/se.outcome^2,
# fit an intercept, and scale the variance by max(1, sigma^2).
#
# Run FROM THIS SCRIPT'S DIRECTORY (relative entry point):
#   cd "<package>/analytical_outputs/code"
#   Rscript 82_relaxed_egger.R
# Paths resolve relative to the script's own directory, so it runs unchanged
# from analytical_outputs/code/ or verification/code/ with no absolute or
# non-ASCII path literals in the source.

suppressPackageStartupMessages(library(TwoSampleMR))

# Resolve paths from the working directory without normalizePath(): R's
# normalizePath fails on non-ASCII (Chinese) parent paths on Windows. Rscript
# sets the working directory to the directory from which it is invoked, so
# running from analytical_outputs/code/ makes these relative paths resolve.
script_dir  <- "."
data_path   <- file.path("..", "original_outputs", "real_snp_data.csv")
if (!file.exists(data_path)) {
  stop("Input not found at ", data_path,
       " - run from the analytical_outputs/code directory of the package")
}

# ---- instrument selection: all 182 retained variants (relaxed threshold) ----
dat  <- read.csv(data_path, stringsAsFactors = FALSE)
inst <- dat[as.character(dat$mr_keep) == "TRUE", ]
cat("input data  :", data_path, "\n")
cat("rows total  :", nrow(dat), "\n")
cat("N SNPs      :", nrow(inst), "\n")
stopifnot(nrow(inst) == 182L)

# ---- estimator: identical definition to egger_wm_recompute.R::wls_egger ----
# X = [1, bx], bx re-oriented positive, weights 1/sy^2,
# residual variance sigma^2 = sum(w*resid^2)/(n-2),
# Var(beta) = (X'WX)^-1 * max(1, sigma^2).
wls_egger <- function(bx, by, sy) {
  s  <- sign(bx); s[s == 0] <- 1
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
       p_int_z   = 2*pnorm(abs(bhat[1]/se[1]), lower.tail=FALSE),
       p_slope_t = 2*pt(abs(bhat[2]/se[2]), df=length(bx)-2L, lower.tail=FALSE),
       p_int_t   = 2*pt(abs(bhat[1]/se[1]), df=length(bx)-2L, lower.tail=FALSE))
}
r <- wls_egger(inst$beta.exposure, inst$beta.outcome, inst$se.outcome)
df <- nrow(inst) - 2L

fmt <- function(x, d = 6L) formatC(x, format = "f", digits = d)
out <- c(
  "=== 82_relaxed_egger results ===",
  sprintf("R: %s | TwoSampleMR: %s", R.version.string,
          as.character(packageVersion("TwoSampleMR"))),
  sprintf("instruments: %d | orientation: exposure-increasing | weights: 1/se.outcome^2 | scale: max(1,sigma^2)", nrow(inst)),
  "",
  "--- MR-Egger slope (standard WLS re-fit, 182 instruments) ---",
  sprintf("b=%s se=%s OR=%s CI95=%s-%s p_z=%s p_t(df=%d)=%s",
          fmt(r$b, 12), fmt(r$se, 12), fmt(exp(r$b), 6),
          fmt(exp(r$b-1.96*r$se), 6), fmt(exp(r$b+1.96*r$se), 6),
          formatC(r$p_slope_z, format="f", digits=6), df,
          formatC(r$p_slope_t, format="f", digits=6)),
  sprintf("sigma=%.9f", r$sigma),
  "",
  "--- MR-Egger intercept (standard WLS re-fit, 182 instruments) ---",
  sprintf("b_i=%s se_i=%s p_z=%s p_t(df=%d)=%s",
          fmt(r$b_i, 9), fmt(r$se_i, 9),
          formatC(r$p_int_z, format="f", digits=6), df,
          formatC(r$p_int_t, format="f", digits=6)),
  "",
  "--- reported vs archived p basis ---",
  "reported slope p = two-sided Wald z (same b/se basis as the interval) = 0.0118",
  "archived slope p = two-sided t, df=180, printed in real_mr_results.csv = 0.0127",
  "reported intercept p = two-sided Wald z = 0.223 (archived bootstrap 0.225 is provenance only)",
  "",
  "--- expected values (all must match to 6 d.p.) ---",
  "b=0.327750624226 se=0.130235352399 OR=1.387843 CI95=1.075181-1.791426",
  "p_z=0.011849 p_t(df=180)=0.012723; intercept b_i=-0.000945980 se_i=0.000776322 p_z=0.223019 p_t=0.224613"
)
res_path <- file.path(script_dir, "..", "original_outputs", "82_relaxed_egger_results.txt")
writeLines(out, res_path)
cat(paste(out, collapse = "\n"), "\n")
cat("\nwritten:", res_path, "\n")
