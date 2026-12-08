# NOTE: This is the archived reverse-MR instrument/R2 script, de-credentialed for
# public deposit. Set OPENGWAS_JWT in your environment before running; the token
# that produced the archived outputs is not included. Re-running with current
# OpenGWAS data reproduced a combined R2 of 0.001152382 (26 instruments) and
# regenerated 04_CNSP_instruments_R2_Fstat.csv, supplied in original_outputs/.
# The fixed-parameter power calculation is in 04_reverse_MR_power_calculation.R.
###############################################################################
# Run Script 04: 逆向MR统计功效计算 (基于实际数据)
# 回应编辑质疑#4: 结论过强——逆向MR零结果可能是功效不足
# 方法: 从CNSP GWAS实际提取工具变量，计算R²和功效
###############################################################################

Sys.setenv(OPENGWAS_JWT = Sys.getenv("OPENGWAS_JWT"))  # supply your own OpenGWAS token

library(TwoSampleMR)
library(dplyr)

outdir <- file.path("..", "results")  # repository results directory
dir.create(outdir, showWarnings = FALSE, recursive = TRUE)

# ==================== 1. 从CNSP GWAS提取逆向MR工具变量 ====================
cat("========================================\n")
cat("Step 1: Extract CNSP instruments for reverse MR\n")
cat("========================================\n")

# CNSP = ukb-b-16118 (n=105,396, ncase=72,887)
cnsp_exp <- extract_instruments("ukb-b-16118", p1 = 1e-5, clump = TRUE)
cat("CNSP instruments (p<1e-5):", nrow(cnsp_exp), "\n")

if(nrow(cnsp_exp) == 0) {
  cat("WARNING: No CNSP instruments at p<1e-5, trying p<1e-4...\n")
  cnsp_exp <- extract_instruments("ukb-b-16118", p1 = 1e-4, clump = TRUE)
  cat("CNSP instruments (p<1e-4):", nrow(cnsp_exp), "\n")
}

# Also try strict threshold
cnsp_exp_strict <- extract_instruments("ukb-b-16118", p1 = 5e-8, clump = TRUE)
cat("CNSP instruments (p<5e-8):", nrow(cnsp_exp_strict), "\n")

# Use whichever has more SNPs (prefer strict if >=3)
if(nrow(cnsp_exp_strict) >= 3) {
  cnsp_exp_use <- cnsp_exp_strict
  threshold_used <- "p<5e-8"
} else {
  cnsp_exp_use <- cnsp_exp
  threshold_used <- "p<1e-5"
}
cat("Using threshold:", threshold_used, "with", nrow(cnsp_exp_use), "SNPs\n")

# ==================== 2. 计算每个SNP的R²和F统计量 ====================
cat("\n========================================\n")
cat("Step 2: Compute R-squared and F-statistics\n")
cat("========================================\n")

# R² for binary exposure: approx 2*beta^2*f*(1-f) / (2*beta^2*f*(1-f) + 2*phi*(1-phi))
# Simplified: R² ≈ 2 * beta^2 * eaf * (1-eaf)
cnsp_exp_use$R2 <- 2 * cnsp_exp_use$beta.exposure^2 * cnsp_exp_use$eaf.exposure * (1 - cnsp_exp_use$eaf.exposure)
cnsp_exp_use$F_stat <- (cnsp_exp_use$beta.exposure / cnsp_exp_use$se.exposure)^2

R2_total <- sum(cnsp_exp_use$R2, na.rm = TRUE)
n_snps <- nrow(cnsp_exp_use)
mean_F <- mean(cnsp_exp_use$F_stat, na.rm = TRUE)
min_F <- min(cnsp_exp_use$F_stat, na.rm = TRUE)

cat("Number of SNPs:", n_snps, "\n")
cat("Total R²:", round(R2_total, 6), "\n")
cat("Mean F-statistic:", round(mean_F, 1), "\n")
cat("Min F-statistic:", round(min_F, 1), "\n")

# ==================== 3. 逆向MR实际分析 ====================
cat("\n========================================\n")
cat("Step 3: Actual reverse MR (CNSP -> GP-ANXD)\n")
cat("========================================\n")

# GP-ANXD = ukb-b-6991 (as outcome in reverse MR)
rev_outcome <- extract_outcome_data(snps = cnsp_exp_use$SNP, outcomes = "ukb-b-6991")
cat("Reverse outcome SNPs matched:", nrow(rev_outcome), "\n")

dat_rev <- harmonise_data(cnsp_exp_use, rev_outcome)
cat("Harmonized pairs:", nrow(dat_rev), "\n")

res_rev <- mr(dat_rev, method_list = c("mr_ivw_fe", "mr_weighted_median", "mr_egger_regression_bootstrap"))
res_rev$OR <- exp(res_rev$b)
res_rev$OR_lower <- exp(res_rev$b - 1.96 * res_rev$se)
res_rev$OR_upper <- exp(res_rev$b + 1.96 * res_rev$se)

cat("\nReverse MR Results (CNSP -> GP-ANXD):\n")
print(res_rev[, c("method", "nsnp", "b", "se", "pval", "OR", "OR_lower", "OR_upper")])

# Sensitivity
het_rev <- mr_heterogeneity(dat_rev)
pleio_rev <- mr_pleiotropy_test(dat_rev)
cat("\nHeterogeneity:\n")
print(het_rev)
cat("\nMR-Egger intercept:\n")
print(pleio_rev)

# ==================== 4. 功效计算函数 (Brion et al. 2013) ====================
cat("\n========================================\n")
cat("Step 4: Power calculation\n")
cat("========================================\n")

# Outcome sample size for reverse MR
N_outcome_reverse <- 459560  # GP-ANXD total sample size

# IVW MR power approximation
mr_power_ivw <- function(n_outcome, beta, R2_total, alpha = 0.05) {
  z_alpha <- qnorm(1 - alpha/2)
  n_eff <- n_outcome * R2_total
  ncp <- sqrt(n_eff * beta^2)
  power <- pnorm(ncp - z_alpha) + pnorm(-ncp - z_alpha)
  return(power)
}

# Minimum detectable OR at given power
detectable_or <- function(n_outcome, R2_total, power_target = 0.8, alpha = 0.05) {
  log_or_low <- 0
  log_or_high <- 2
  log_or_mid <- (log_or_low + log_or_high) / 2
  
  while((log_or_high - log_or_low) > 0.001) {
    pwr <- mr_power_ivw(n_outcome, log_or_mid, R2_total, alpha)
    if(pwr < power_target) {
      log_or_low <- log_or_mid
    } else {
      log_or_high <- log_or_mid
    }
    log_or_mid <- (log_or_low + log_or_high) / 2
  }
  return(exp(log_or_mid))
}

# Calculate minimum detectable OR
min_or_80 <- detectable_or(N_outcome_reverse, R2_total, 0.8)
min_or_50 <- detectable_or(N_outcome_reverse, R2_total, 0.5)

cat("Reverse MR Power Analysis\n")
cat("========================================\n")
cat("Instruments:", n_snps, "SNPs\n")
cat("Total R²:", round(R2_total, 6), "\n")
cat("Outcome (GP-ANXD) sample size:", N_outcome_reverse, "\n")
cat("\nMinimum detectable OR (80% power):", round(min_or_80, 3), "\n")
cat("Minimum detectable OR (50% power):", round(min_or_50, 3), "\n")

# Power at different OR values
cat("\nPower at different effect sizes:\n")
cat(sprintf("%-8s %-8s %-8s\n", "OR", "Power", "Significant?"))
for(or_val in seq(1.0, 2.0, by = 0.1)) {
  pwr <- mr_power_ivw(N_outcome_reverse, log(or_val), R2_total)
  cat(sprintf("%-8.1f %-8.1f%% %-8s\n", or_val, pwr*100, ifelse(pwr >= 0.8, "YES", "no")))
}

# ==================== 5. 功效曲线数据 ====================
or_range <- seq(1.0, 2.5, by = 0.01)
power_curve <- sapply(log(or_range), function(b) mr_power_ivw(N_outcome_reverse, b, R2_total))
power_df <- data.frame(OR = or_range, Power = power_curve)

# ==================== 6. 结果解读 ====================
cat("\n========================================\n")
cat("INTERPRETATION\n")
cat("========================================\n")

rev_ivw <- res_rev[res_rev$method == "Inverse variance weighted (fixed effects)", ]
rev_or <- exp(rev_ivw$b)
rev_p <- rev_ivw$pval

cat("Actual reverse MR result: OR =", round(rev_or, 3), "p =", signif(rev_p, 3), "\n")
cat("Minimum detectable OR (80% power):", round(min_or_80, 3), "\n")

if(min_or_80 > 1.2) {
  cat("\nWARNING: Reverse MR had limited power\n")
  cat("Could only detect effects with OR >", round(min_or_80, 2), "at 80% power\n")
  cat("The non-significant reverse finding is INCONCLUSIVE\n")
  cat("This means we CANNOT rule out small-to-moderate reverse effects\n")
  cat("\nFor paper revision:\n")
  cat("Change conclusion from 'no reverse causation' to\n")
  cat("'reverse MR was underpowered to detect effects below OR =", round(min_or_80, 2), "'\n")
} else if(min_or_80 > 1.1) {
  cat("\nModerate power: could detect OR >", round(min_or_80, 2), "at 80%\n")
  cat("Small reverse effects cannot be excluded\n")
} else {
  cat("\nAdequate power: could detect OR >", round(min_or_80, 2), "at 80%\n")
  cat("Null result more likely reflects true null effect\n")
}

# ==================== 7. 论文修改建议文字 ====================
cat("\n========================================\n")
cat("SUGGESTED TEXT FOR DISCUSSION\n")
cat("========================================\n")

cat("\nTo assess the statistical power of the reverse MR analysis, we estimated\n")
cat("the minimum detectable effect size using the framework of Brion et al. (2013).\n")
cat("Based on", n_snps, "instruments with a combined R-squared of", round(R2_total, 4), "\n")
cat("for CNSP, the reverse MR analysis had 80% power to detect an odds ratio of\n")
cat(round(min_or_80, 2), "or greater at a significance level of 0.05. The observed\n")
cat("non-significant reverse MR finding (OR =", round(rev_or, 2), ",", signif(rev_p, 2), ")\n")
cat("therefore does not definitively exclude reverse causal effects smaller than\n")
cat("OR =", round(min_or_80, 2), ". Consequently, we interpret the reverse MR results as\n")
cat("inconclusive rather than as evidence against reverse causation. Future studies\n")
cat("utilizing larger CNSP GWAS datasets are needed to conclusively evaluate the\n")
cat("reverse causal hypothesis.\n")

# ==================== 8. 保存结果 ====================
power_results <- data.frame(
  Analysis = "Reverse MR (CNSP -> GP-ANXD)",
  Threshold = threshold_used,
  N_SNPs = n_snps,
  Total_R2 = round(R2_total, 6),
  Mean_F = round(mean_F, 1),
  Min_F = round(min_F, 1),
  Outcome_N = N_outcome_reverse,
  Actual_reverse_OR = round(rev_or, 3),
  Actual_reverse_P = signif(rev_p, 3),
  Min_detectable_OR_80power = round(min_or_80, 3),
  Min_detectable_OR_50power = round(min_or_50, 3),
  Power_adequate = ifelse(min_or_80 <= 1.1, "YES", "LIMITED")
)

write.csv(power_results, file.path(outdir, "04_reverse_MR_power_analysis.csv"), row.names = FALSE)
write.csv(power_df, file.path(outdir, "04_reverse_MR_power_curve.csv"), row.names = FALSE)
write.csv(res_rev, file.path(outdir, "04_reverse_MR_actual_results.csv"), row.names = FALSE)
write.csv(cnsp_exp_use[, c("SNP", "beta.exposure", "se.exposure", "pval.exposure", "eaf.exposure", "R2", "F_stat")],
          file.path(outdir, "04_CNSP_instruments_R2_Fstat.csv"), row.names = FALSE)

cat("\nResults saved to:", outdir, "\n")
cat("\n*** Analysis 04 Complete ***\n")
