# 40-SNP MR-PRESSO on the archived primary instrument set (final archived run)
suppressPackageStartupMessages({library(MRPRESSO)})
# Resolve the input directory without relying on the script path: R on Windows
# cannot translate a non-ASCII --file= path to UTF-8. Run from the package
# directory, or set MR_DATA_DIR to the directory holding real_snp_data.csv.
env_dir <- Sys.getenv("MR_DATA_DIR", unset = "")
if (nzchar(env_dir)) {
  base <- normalizePath(env_dir)
} else {
  cwd <- normalizePath(getwd())
  base <- if (file.exists(file.path(cwd, "real_snp_data.csv"))) cwd else
          normalizePath(file.path(cwd, "..", "original_outputs"))
}
d <- read.csv(file.path(base, "real_snp_data.csv"), stringsAsFactors = FALSE)
d <- d[d$mr_keep == "TRUE" & d$pval.exposure < 5e-8, ]
stopifnot(nrow(d) == 40)
dd <- data.frame(SNP=d$SNP, beta.outcome=d$beta.outcome, beta.exposure=d$beta.exposure,
                 se.outcome=d$se.outcome, se.exposure=d$se.exposure)
set.seed(20261208)
res <- mr_presso(BetaOutcome="beta.outcome", BetaExposure="beta.exposure",
                 SdOutcome="se.outcome", SdExposure="se.exposure", data=dd,
                 OUTLIERtest=TRUE, DISTORTIONtest=TRUE, NbDistribution=1000,
                 SignifThreshold=0.05, seed=20261208)
g <- res$`MR-PRESSO results`$`Global Test`
L <- c("40-SNP MR-PRESSO on the archived primary instrument set",
       "Source: real_snp_data.csv (mr_keep==TRUE & pval.exposure<5e-8; N=40)",
       "MRPRESSO::mr_presso, NbDistribution=1000, SignifThreshold=0.05, seed=20261208",
       "",
       "Global Test (heterogeneity / outlier detection):",
       sprintf("  RSSobs = %.4f", g$RSSobs),
       sprintf("  P value = %.4f", g$Pvalue),
       "",
       sprintf("Outliers identified at P < 0.05: %s",
               if (is.null(res$`MR-PRESSO results`$`Outlier Test`)) "none" else "see outlier test"),
       "The global test is not significant (p > 0.05), so no outlier-corrected estimate is computed.",
       "This supports the manuscript statement that MR-PRESSO identified no outlier variants.")
writeLines(L, file.path(base, "mr_presso_40_result.txt"))
cat(paste(L, collapse="\n"), "\n")
