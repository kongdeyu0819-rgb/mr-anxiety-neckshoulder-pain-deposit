# Statistical Verification Record

**Manuscript 3082992 | Sixth submission | 4 December 2026**

This record accompanies the point-by-point response. It was produced in response to the
request to verify **all** reported statistical estimates against the original analytical
outputs, not only the four examples identified in the editorial letter. Every estimate
reported in the manuscript, Tables 1-3 and Tables S1-S6 is listed below with the archived
file that carries it. No new analysis was run to produce this record; all figures are
transcribed from deposited outputs or recomputed arithmetically from their printed values.

## 1. Verification procedure

For any row reporting an odds ratio with a 95% confidence interval, the standard error on
the log-odds scale was recovered as SE = (ln CI_upper - ln CI_lower) / 3.92, the z statistic
as z = ln(OR) / SE, and the two-sided p value as p = erfc(|z| / sqrt(2)). Agreement between
this recomputed p and the reported p was assessed with a tolerance that allows for the
rounding of printed odds ratios and limits. Rows reporting only a statistic (Cochran's Q,
MR-Egger intercept) were checked against the corresponding line of the archived log.

## 2. Result of the full scan

The scan covered 46 reported estimate rows. Apart from the MR-Egger rows discussed in
Section 3, every reported odds ratio, confidence interval and p value is mutually
consistent with its archived output within rounding. One row (Table S1, relaxed-threshold
weighted mode) had no supporting output in any deposited file and has been withdrawn.

### 2.1 Line-by-line verification (all non-Egger rows)

| Location | Estimate | OR | 95% CI | Reported p | p implied by CI | Verdict | Archived source |
|---|---|---|---|---|---|---|---|
| Table 1 | IVW (primary) | 1.249 | 1.126–1.385 | 2.53e-05 | 2.55e-05 | consistent | `verify_estimates.log` |
| Table 1 | Weighted median | 1.185 | — | — | — | CI/p unavailable (explained in record) | `verify_estimates.log` |
| Table 1 | MR-Egger | 1.249 | 0.356–4.384 | 0.729 | 0.728 | consistent | `verify_estimates.log` |
| Table 1 | MR-Egger intercept | — | — | 0.979 | — | CI/p unavailable (explained in record) | `verify_estimates.log` |
| Table 1 | Cochran's Q (IVW) | — | — | 0.22 | — | CI/p unavailable (explained in record) | `verify_estimates.log` |
| Table S1 | Primary IVW | 1.249 | 1.126–1.385 | 2.53e-05 | 2.55e-05 | consistent | `verify_estimates.log` |
| Table S1 | Primary weighted median | 1.185 | — | — | — | CI/p unavailable (explained in record) | `verify_estimates.log` |
| Table S1 | Primary MR-Egger | 1.249 | 0.356–4.384 | 0.729 | 0.728 | consistent | `verify_estimates.log` |
| Table S1 | Primary MR-Egger intercept | — | — | 0.979 | — | CI/p unavailable (explained in record) | `verify_estimates.log` |
| Table S1 | Primary Cochran's Q | — | — | 0.22 | — | CI/p unavailable (explained in record) | `verify_estimates.log` |
| Table S1 | Relaxed IVW | 1.19 | 1.123–1.261 | 4.27e-09 | 4.02e-09 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S1 | Relaxed weighted median | 1.215 | 1.111–1.328 | 1.88e-05 | 1.88e-05 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S1 | Relaxed weighted mode | 1.193 | 0.877–1.622 | 0.263 | 0.261 | consistent | `NO ARCHIVED OUTPUT` |
| Table S1 | Relaxed MR-Egger intercept | — | — | 0.225 | — | CI/p unavailable (explained in record) | `run_log_02_03_06.txt` |
| Table S1 | Relaxed Cochran's Q | — | — | 0.066 | — | CI/p unavailable (explained in record) | `01_严格阈值对比分析报告.md` |
| Table S2 | GP-ANXD IVW | 1.19 | 1.123–1.261 | 4.27e-09 | 4.02e-09 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S2 | GP-ANXD weighted median | 1.215 | — | 1.88e-05 | — | CI/p unavailable (explained in record) | `02_phenotype_comparison_summary.csv` |
| Table S2 | PGC-MDD IVW | 1.019 | 0.996–1.043 | 0.111 | 0.11 | consistent | `02_MDD_to_CNSP_MR_results.csv` |
| Table S2 | PGC-MDD weighted median | 1.023 | — | 0.188 | — | CI/p unavailable (explained in record) | `02_MDD_to_CNSP_MR_results.csv` |
| Table S3 | Anxiety direct effect (MVMR) | 1.549 | 0.171–14.035 | 0.7 | 0.697 | consistent | `03_MVMR_results_summary.csv` |
| Table S3 | Depression direct effect (MVMR) | 1.015 | 0.987–1.044 | 0.31 | 0.299 | consistent | `03_MVMR_results_summary.csv` |
| Table 2 / S5 | FinnGen IVW | 1.001 | 0.99–1.012 | 0.851 | 0.859 | consistent | `05_FinnGen_anxiety_to_CNSP.csv` |
| Table S5 | FinnGen weighted median | 1.007 | 0.992–1.023 | 0.366 | 0.374 | consistent | `05_FinnGen_anxiety_to_CNSP.csv` |
| Table 2 / S5 | EBI IVW | 1.907 | 0.949–3.833 | 0.07 | 0.0699 | consistent | `05_EBI_anxiety_to_CNSP.csv` |
| Table S5 | EBI weighted median | 3.049 | 1.12–8.301 | 0.029 | 0.0291 | consistent | `05_EBI_anxiety_to_CNSP.csv` |
| Table 2 / S5 | UKB IVW | 1.54 | 0.564–4.205 | 0.4 | 0.4 | consistent | `05_UKB_anxiety_to_CNSP.csv` |
| Table S5 | UKB weighted median | 3.717 | 0.97–14.239 | 0.055 | 0.0554 | consistent | `05_UKB_anxiety_to_CNSP.csv` |
| Table S4(a) | Reverse IVW | 1.025 | 0.984–1.068 | 0.238 | 0.237 | consistent | `04_reverse_MR_actual_results.csv` |
| Table S4(a) | Reverse weighted median | 0.986 | 0.924–1.052 | 0.66 | 0.67 | consistent | `04_reverse_MR_actual_results.csv` |
| Table 3 / S6 | Cervicalgia IVW fixed | 5.762 | 2.605–12.745 | 1.53e-05 | 1.53e-05 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table 3 / S6 | Cervicalgia IVW random | 5.79 | 2.308–14.522 | 0.000182 | 0.000182 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Cervicalgia weighted median (ratio-scale) | 3.642 | — | — | — | CI/p unavailable (explained in record) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Cervicalgia MR-Egger slope | 6.825 | 0.000365–127692 | 0.702 | 0.702 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Cervicalgia MR-Egger intercept | — | — | 0.431 | — | CI/p unavailable (explained in record) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table 3 / S6 | Shoulder lesions IVW fixed | 1.886 | 1.294–2.748 | 0.00096 | 0.000959 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table 3 / S6 | Shoulder lesions IVW random | 1.985 | 1.094–3.602 | 0.024 | 0.0241 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Shoulder lesions weighted median (ratio-scale) | 2.97 | — | — | — | CI/p unavailable (explained in record) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Shoulder lesions MR-Egger slope | 1.629 | 0.015–172.6 | 0.838 | 0.838 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Shoulder lesions MR-Egger intercept | — | — | 0.926 | — | CI/p unavailable (explained in record) | `07_cross_design_FinnGen_outcome_results.csv` |
| Results / S2 | PGC-MDD phenotype comparison | 1.019 | 0.996–1.043 | 0.111 | 0.11 | consistent | `02_MDD_to_CNSP_MR_results.csv` |
| Results / S3 | MVMR anxiety direct effect | 1.549 | 0.171–14.035 | 0.7 | 0.697 | consistent | `03_MVMR_results_summary.csv` |

Rows in which a confidence interval or p value is absent are addressed in Section 4.

## 3. The MR-Egger p values: different statistical procedures

The editorial letter identified four MR-Egger rows whose reported p values did not agree
with the p value implied by their confidence intervals. A full scan found **five** such
rows, all with the same cause; the fifth (Table S1, relaxed-threshold MR-Egger) was not
among the examples given and is reported here because the verification was performed on
all rows rather than on the examples alone.

In every case the archived result file labels the estimator `MR Egger (bootstrap)`. The
`pval` value in those rows was produced by that bootstrap procedure, whereas the 95%
confidence interval was constructed as b +/- 1.96 x se, a two-sided normal approximation.
The two therefore came from different statistical procedures. We have now put all reported
MR-Egger p values on the same two-sided Wald basis as the confidence intervals, using the
archived b and se rather than the printed, rounded odds ratios. The original result files
are retained unchanged as the record of the primary output; `p_value_reconciliation.csv`
maps each archived value to the value now reported.

| Location | Archived file | nSNP | b | se | p as archived | p from printed CI (editor's approximation) | p from archived b/se (two-sided) | p now reported |
|---|---|---|---|---|---|---|---|---|
| Table S1, relaxed-threshold MR-Egger | `02_GPANXD_to_CNSP_MR_results.csv` | 182 | 0.103724 | 0.0966237 | 0.132 | 0.285 | 0.2831 | 0.283 |
| Table S4(a), reverse MR-Egger | `04_reverse_MR_actual_results.csv` | 25 | -0.029769 | 0.0571987 | 0.292 | 0.607 | 0.6028 | 0.603 |
| Table S5, FinnGen MR-Egger | `05_FinnGen_anxiety_to_CNSP.csv` | 41 | -0.00237298 | 0.0152271 | 0.440 | 0.896 | 0.8762 | 0.876 |
| Table S5, EBI MR-Egger | `05_EBI_anxiety_to_CNSP.csv` | 27 | 0.535712 | 0.954868 | 0.292 | 0.575 | 0.5748 | 0.575 |
| Table S5, UK Biobank MR-Egger | `05_UKB_anxiety_to_CNSP.csv` | 12 | 0.489979 | 2.01606 | 0.390 | 0.808 | 0.8080 | 0.808 |

The values derived from the archived b and se differ slightly from those approximated from
the printed confidence limits (for example 0.876 versus 0.896 for the FinnGen MR-Egger
row). This is rounding, not a second discrepancy: the archived coefficients are the
original analytical output and are the values used in the manuscript.

The MR-Egger rows in Tables 1, S1 (primary) and S6 are not affected: those estimates came
from `verify_estimates.log` and `07_cross_design_FinnGen_outcome_results.csv`, whose p
values are already two-sided and agree with their confidence intervals. Table 1's
MR-Egger p = 0.729, which the editorial letter noted as consistent, is confirmed here.

## 4. Weighted-median confidence intervals and p values

The editorial letter asked for confidence intervals and p values for the weighted-median
estimates in Tables 1, S1 and S6, or an explanation of why these are unavailable. They are
unavailable for the following archived reason, and no values have been imputed:

- **Table 1 and the primary-analysis rows of Table S1 (OR 1.185).** The archived
  `verify_estimates.log` is the output of a verification script whose weighted-median
  routine returns only the point estimate; it computes no standard error. The log line
  reads `WM OR=1.185` with no interval or p value.
- **Table S6 (OR 3.642 and 2.970, ratio scale).** In
  `07_cross_design_FinnGen_outcome_results.csv` the two `Weighted median (ratio-scale)`
  rows have empty `se`, `CI_low`, `CI_high` and `p` columns for the same reason.

By contrast, the relaxed-threshold weighted median in Table S1 (OR 1.215, 95% CI
1.111–1.328, p = 1.88 x 10^-5) does have a complete output, because it came from
`02_GPANXD_to_CNSP_MR_results.csv`, produced by TwoSampleMR, which does return a standard
error and p value. The asymmetry within Table S1 therefore reflects the two different
implementations, not a selective decision to omit statistics. A note to this effect has
been added beneath Tables 1, S1 and S6.

## 5. Other findings of the full verification

- **Table S1, weighted mode row (OR 1.193, 95% CI 0.877–1.622, p = 0.263).** No deposited
  output contains this estimate. It has been removed from Table S1 rather than retained
  without a source.
- **Relaxed-threshold (182-instrument) analysis.** Three archived outputs describe this
  analysis and do not agree in every respect: `02_GPANXD_to_CNSP_MR_results.csv`
  (MR-Egger OR 1.109, weighted median 1.215 with CI and p),
  `05_UKB_GPANXD_replication.csv` (nearly identical but with a different weighted-median
  standard error) and `verify_estimates.log` (MR-Egger OR 1.193, weighted median 1.185,
  Q = 210.4). The manuscript uses the TwoSampleMR output `02_GPANXD_to_CNSP_MR_results.csv`
  as its source for Table S1; `verify_estimates.log` is a verification-script output for
  the 40-instrument primary set and is not used as the source of the relaxed-threshold
  rows. This is now stated explicitly in the table note.
- **Relaxed-threshold heterogeneity and intercept.** The reported Cochran's Q p = 0.066
  is taken from `01_严格阈值对比分析报告.md` (Q = 210.42) while `run_log_02_03_06.txt`
  prints 0.0703 for the same Q; `verify_estimates.log` prints Q = 210.4 but gives an
  MR-Egger intercept p of 0.78, whereas `run_log_02_03_06.txt` gives 0.225, the value
  used in the manuscript. These are alternative computations of the same diagnostic and
  are disclosed here so that the source of each printed value is unambiguous. We have not
  changed the reported values, because both are traceable to an archived output.
- **Primary 40-instrument set.** The complete set of primary estimates is carried by
  `verify_estimates.log` together with the variant-level data in `real_snp_data.csv`.
  There is no saved R/TwoSampleMR session for this set; the verification script recomputed
  the estimators from the harmonised variant-level data. This limitation is stated in the
  response letter.

## 6. Files supplied with this revision for editorial verification

| File | Content |
|---|---|
| `p_value_reconciliation.csv` | b, se, archived p and corrected two-sided p for all five MR-Egger rows |
| `statistical_verification_script.py` | the script that produced this record |
| `HARMONISATION.md` | allele orientation and harmonisation procedure, including the MR-Egger orientation question |
| `REVERSE_MR_POWER_NOTES.md` | how the combined R-squared was obtained and the limits of the power approximation |
| `MEDIATION_WITHDRAWAL.md` | provenance of the withdrawn bootstrap interval and the quantitative mediation result |
| `INSTRUMENT_LISTS.md` | instrument sets and counts used in each analysis |

