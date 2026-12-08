# Correct GP-ANXD / PGC-MDD multivariable MR for manuscript 3082992.
# Exposures: GP-ANXD ukb-b-6991 and PGC-MDD ieu-a-1187.
# Outcome: CNSP ukb-b-16118. OpenGWAS token is read from OPENGWAS_JWT.

suppressPackageStartupMessages(library(TwoSampleMR))

args <- commandArgs(trailingOnly = FALSE)
file_arg <- grep("^--file=", args, value = TRUE)
script_dir <- if (length(file_arg)) dirname(sub("^--file=", "", file_arg[1])) else getwd()
outdir <- Sys.getenv("MR_MVMR_OUT", file.path(script_dir, "..", "original_outputs"))
dir.create(outdir, recursive = TRUE, showWarnings = FALSE)

jwt <- Sys.getenv("OPENGWAS_JWT")
if (!nzchar(jwt)) stop("OPENGWAS_JWT is not set")
exposure_ids <- c("ukb-b-6991", "ieu-a-1187")
outcome_id <- "ukb-b-16118"
cat("MVMR exposures: GP-ANXD=ukb-b-6991; PGC-MDD=ieu-a-1187\n")
cat("MVMR outcome: CNSP=ukb-b-16118\n")
cat("TwoSampleMR:", as.character(packageVersion("TwoSampleMR")), "\n")
cat("Instrument threshold: p < 5e-8; clumping r2 < 0.001; window 10000 kb\n")

exposure_dat <- mv_extract_exposures(
  exposure_ids,
  clump_r2 = 0.001,
  clump_kb = 10000,
  harmonise_strictness = 2,
  opengwas_jwt = jwt,
  find_proxies = TRUE,
  pval_threshold = 5e-8,
  pop = "EUR"
)
cat("Exposure rows after multivariable extraction and harmonisation:", nrow(exposure_dat), "\n")
print(table(exposure_dat$id.exposure))

outcome_dat <- extract_outcome_data(
  snps = unique(exposure_dat$SNP),
  outcomes = outcome_id,
  proxies = TRUE,
  opengwas_jwt = jwt
)
cat("Outcome rows before multivariable harmonisation:", nrow(outcome_dat), "\n")
mvdat <- mv_harmonise_data(exposure_dat, outcome_dat, harmonise_strictness = 2)

shared_n <- nrow(mvdat$exposure_beta)
cat("Complete harmonised shared MVMR instruments:", shared_n, "\n")
if (shared_n < 3) stop("Fewer than three complete harmonised instruments")
if (any(!is.finite(mvdat$exposure_beta)) || any(!is.finite(mvdat$exposure_se)) ||
    any(!is.finite(mvdat$outcome_beta)) || any(!is.finite(mvdat$outcome_se)) ||
    any(mvdat$exposure_se <= 0) || any(mvdat$outcome_se <= 0)) {
  stop("Non-finite coefficients or non-positive standard errors after harmonisation")
}

fit <- mv_multiple(mvdat, intercept = FALSE, instrument_specific = FALSE)
result <- fit$result
result$OR <- exp(result$b)
result$OR_lower <- exp(result$b - 1.96 * result$se)
result$OR_upper <- exp(result$b + 1.96 * result$se)
result$shared_instruments <- shared_n
print(result)

input_data <- data.frame(
  SNP = rownames(mvdat$exposure_beta),
  beta_gpanxd = mvdat$exposure_beta[, "ukb-b-6991"],
  se_gpanxd = mvdat$exposure_se[, "ukb-b-6991"],
  pval_gpanxd = mvdat$exposure_pval[, "ukb-b-6991"],
  beta_mdd = mvdat$exposure_beta[, "ieu-a-1187"],
  se_mdd = mvdat$exposure_se[, "ieu-a-1187"],
  pval_mdd = mvdat$exposure_pval[, "ieu-a-1187"],
  beta_out = mvdat$outcome_beta,
  se_out = mvdat$outcome_se,
  pval_out = mvdat$outcome_pval,
  stringsAsFactors = FALSE
)
stopifnot(nrow(input_data) == shared_n, !anyDuplicated(input_data$SNP))
write.csv(input_data, file.path(outdir, "03_MVMR_input_data.csv"), row.names = FALSE)
write.csv(result, file.path(outdir, "03_MVMR_results_summary.csv"), row.names = FALSE)
write.csv(exposure_dat, file.path(outdir, "03_MVMR_exposure_harmonised.csv"), row.names = FALSE)
writeLines(capture.output(sessionInfo()), file.path(outdir, "03_MVMR_session_info.txt"))
cat("MVMR_COMPLETE\n")
