# Statistical Verification Record

**Manuscript 3082992 | Sixth submission | 4 December 2026**

This record accompanies the point-by-point response. It was produced in response to the
request to verify **all** reported statistical estimates against the original analytical
outputs, not only the four examples identified in the editorial letter. The 56 rows below
list the reported MR estimates in the manuscript, Tables 1-3 and Tables S1-S7, each with
the archived file that carries it where a source exists; one row is source-verified but not retained in the current table (Sections 2.1 and 5). Cochran's Q statistics and the MR-Egger intercepts that carry a reported p value are
enumerated as rows in Section 2.1; the reverse-MR power inputs are documented in the table
notes and in the archived outputs named in Section 6 rather than as rows. Most estimation rows in this record were transcribed from deposited outputs or
recomputed arithmetically from their printed values. Three estimators were re-fitted
for the primary analysis (MR-Egger slope, MR-Egger intercept and weighted median);
because each is displayed in both Table 1 and Table S1, they appear as six rows in
Section 2.1, but represent three fits. The primary re-fits used the standard TwoSampleMR 0.7.8 estimator formulas,
re-implemented from the harmonised variant-level data by the verification script
(no separate R session was saved for the primary set; see Section 6); the eight
cross-design rows were re-fitted in Python 3.13. The 40-SNP MR-PRESSO result was
generated from the archived variant-level data. The two MVMR rows were regenerated on 9 December 2026
after the earlier summary was found to use UKB anxiety/panic (ukb-b-17243) rather than
GP-ANXD; the intended GP-ANXD/PGC-MDD analysis now uses the standard TwoSampleMR
multivariable workflow. The cross-design random-effects IVW, weighted-median and
MR-Egger rows were regenerated from 40 harmonised variants per outcome using the
standard parameterisations, 10,000 weighted-median bootstrap draws and seed 20261209.
No new MR hypothesis was tested. The insomnia mediation proportion (28.5%,
95% CI 14.7–58.5%), is a documented recalculation of 7 December 2026 using the
archived step coefficients and the primary total effect; see
`MEDIATION_REPRODUCTION.md`.

## 1. Verification procedure

For any row reporting an odds ratio with a 95% confidence interval, the standard error on
the log-odds scale was recovered as SE = (ln CI_upper - ln CI_lower) / 3.92, the z statistic
as z = ln(OR) / SE, and the two-sided p value as p = erfc(|z| / sqrt(2)). Agreement between
this recomputed p and the reported p was assessed with a tolerance that allows for the
rounding of printed odds ratios and limits. Rows reporting only a statistic (Cochran's Q,
MR-Egger intercept) were checked against the corresponding archived output. The primary
Q/df/p set is transcribed from `egger_wm_results.csv`; the two Table S6 Q/df/p
triples are transcribed from the standard cross-design output. All three were
checked using the chi-square survival function.

## 2. Result of the full scan

The scan covered 56 verification rows: 45 rows in Section 2.1 (including six
rows for three primary estimators re-fitted and displayed in both Table 1 and Table
S1, and eight standard cross-design re-fit rows), the five
MR-Egger rows in Section 3, and the six step-specific estimates of Table S7 in
Section 2.2. Every currently reported odds ratio, confidence interval and p
value is mutually consistent with its selected archived output within rounding,
except where Section 3 records an explicit change of basis from the archived
value to the reported value.
The historical Table S1 weighted-mode row is also source-verified against
`real_mr_results.csv`, but is not restored to the current table, which is
limited to the IVW, weighted-median and MR-Egger estimators described in Methods.
The historical source differences are disclosed in Section 5. The former
non-standard Table S6 random-effects IVW, weighted-median and MR-Egger values
were replaced by standard re-fits from 40 harmonised variants per outcome; the
complete variant-level input, output, run log and Python session are deposited.

### 2.1 Line-by-line verification (45 rows, including six rows for three primary estimators re-fitted and shown in both Tables 1 and S1, and eight cross-design standard re-fit rows)

| Location | Estimate | OR | 95% CI | Reported p | p implied by CI | Verdict | Archived source |
|---|---|---|---|---|---|---|---|
| Table 1 | IVW (fixed effects) | 1.249 | 1.126–1.385 | 2.53e-05 | 2.55e-05 | consistent | `verify_estimates.log` |
| Table 1 | Weighted median (standard re-fit) | 1.181 | 1.014–1.376 | 0.033 | 0.033 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table 1 | MR-Egger (standard re-fit) | 1.439 | 0.775–2.671 | 0.249 | 0.249 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table 1 | MR-Egger intercept (standard re-fit) | −0.00096 | — | 0.649 | 0.649 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table 1 | Cochran's Q (IVW) | 45.5 (df = 39) | — | 0.22 | — | CI not applicable (Q/df/p archived; chi-square checked) | `egger_wm_results.csv` |
| Table S1 | Primary IVW | 1.249 | 1.126–1.385 | 2.53e-05 | 2.55e-05 | consistent | `verify_estimates.log` |
| Table S1 | Primary weighted median (standard re-fit) | 1.181 | 1.014–1.376 | 0.033 | 0.033 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table S1 | Primary MR-Egger (standard re-fit) | 1.439 | 0.775–2.671 | 0.249 | 0.249 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table S1 | Primary MR-Egger intercept (standard re-fit) | −0.00096 | — | 0.649 | 0.649 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table S1 | Primary Cochran's Q | 45.5 (df = 39) | — | 0.22 | — | CI not applicable (Q/df/p archived; chi-square checked) | `egger_wm_results.csv` |
| Table S1 | Relaxed IVW | 1.19 | 1.123–1.261 | 4.27e-09 | 4.02e-09 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S1 | Relaxed weighted median | 1.215 | 1.111–1.328 | 1.88e-05 | 1.88e-05 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S1 | Relaxed weighted mode (historical) | 1.193 | 0.877–1.622 | 0.263 | 0.261 | source verified; not in current Table S1 | `real_mr_results.csv` (182 instruments; b = 0.176082714591095, SE = 0.156923410514946, archived p = 0.263309091712177) |
| Table S1 | Relaxed MR-Egger intercept | — | — | 0.223 | — | CI not reported for intercept (two-sided Wald z from the standard fit); slope verified in §3 | `real_snp_data.csv` |
| Table S1 | Relaxed Cochran's Q | 210.4 (df = 181) | — | 0.066 | — | CI not applicable (Q statistic; p from archived heterogeneity report) | `01_严格阈值对比分析报告.md` (Q/df/p set) |
| Table S2 | GP-ANXD IVW | 1.19 | 1.123–1.261 | 4.27e-09 | 4.02e-09 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S2 | GP-ANXD weighted median | 1.215 | — | 1.88e-05 | — | CI unavailable (p reported) | `02_phenotype_comparison_summary.csv` |
| Table S2 | PGC-MDD IVW | 1.019 | 0.996–1.043 | 0.111 | 0.11 | consistent | `02_MDD_to_CNSP_MR_results.csv` |
| Table S2 | PGC-MDD weighted median | 1.023 | — | 0.188 | — | CI unavailable (p reported) | `02_MDD_to_CNSP_MR_results.csv` |
| Table S2 | PGC-MDD MR-Egger | 0.988 | — | — | — | OR only in Table S2; no slope CI/p reported | `02_MDD_to_CNSP_MR_results.csv` |
| Table S2 | PGC-MDD MR-Egger intercept | — | — | 0.484 | — | CI not reported for intercept (p from log) | `run_log_02_03_06.txt` |
| Table S3 | GP-ANXD direct effect (corrected MVMR) | 1.293 | 0.962–1.737 | 0.088 | 0.088 | consistent | `03_MVMR_results_summary.csv`; 27-variant input checked |
| Table S3 | PGC-MDD direct effect (corrected MVMR) | 0.993 | 0.946–1.043 | 0.778 | 0.778 | consistent | `03_MVMR_results_summary.csv`; 27-variant input checked |
| Table 2 / S5 | FinnGen IVW | 1.001 | 0.99–1.012 | 0.851 | 0.859 | consistent | `05_FinnGen_anxiety_to_CNSP.csv` |
| Table S5 | FinnGen weighted median | 1.007 | 0.992–1.023 | 0.366 | 0.374 | consistent | `05_FinnGen_anxiety_to_CNSP.csv` |
| Table 2 / S5 | EBI IVW | 1.907 | 0.949–3.833 | 0.07 | 0.0699 | consistent | `05_EBI_anxiety_to_CNSP.csv` |
| Table S5 | EBI weighted median | 3.049 | 1.12–8.301 | 0.029 | 0.0291 | consistent | `05_EBI_anxiety_to_CNSP.csv` |
| Table 2 / S5 | UKB IVW | 1.54 | 0.564–4.205 | 0.4 | 0.4 | consistent | `05_UKB_anxiety_to_CNSP.csv` |
| Table S5 | UKB weighted median | 3.717 | 0.97–14.239 | 0.055 | 0.0554 | consistent | `05_UKB_anxiety_to_CNSP.csv` |
| Table S4(a) | Reverse IVW | 1.025 | 0.984–1.068 | 0.238 | 0.237 | consistent | `04_reverse_MR_actual_results.csv` |
| Table S4(a) | Reverse weighted median | 0.986 | 0.924–1.052 | 0.66 | 0.67 | consistent | `04_reverse_MR_actual_results.csv` |
| Table 3 / S6 | Cervicalgia IVW fixed | 5.762 | 2.605–12.745 | 1.53e-05 | 1.53e-05 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table 3 / S6 | Cervicalgia IVW multiplicative random | 5.762 | 1.806–18.389 | 0.00310 | 0.00310 | consistent | `07_cross_design_FinnGen_outcome_results.csv` (standard re-fit) |
| Table S6 | Cervicalgia weighted median (standard) | 3.362 | 0.938–12.053 | 0.0627 | 0.0627 | consistent | `07_cross_design_FinnGen_outcome_results.csv` (standard re-fit) |
| Table S6 | Cervicalgia MR-Egger slope (standard) | 20.209 | 0.021–19490.355 | 0.391 | 0.391 | consistent | `07_cross_design_FinnGen_outcome_results.csv` (standard re-fit) |
| Table S6 | Cervicalgia MR-Egger intercept (standard) | −0.00844 | — | 0.716 | — | CI not reported for intercept (p from archived CSV) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Cervicalgia Cochran's Q (IVW) | 83.34 (df = 39) | — | < 0.001 | — | CI not applicable (Q/df/p archived; chi-square checked) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table 3 / S6 | Shoulder lesions IVW fixed | 1.886 | 1.294–2.748 | 0.00096 | 0.000959 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table 3 / S6 | Shoulder lesions IVW multiplicative random | 1.886 | 1.083–3.281 | 0.0248 | 0.0248 | consistent | `07_cross_design_FinnGen_outcome_results.csv` (standard re-fit) |
| Table S6 | Shoulder lesions weighted median (standard) | 1.818 | 1.010–3.274 | 0.0462 | 0.0462 | consistent | `07_cross_design_FinnGen_outcome_results.csv` (standard re-fit) |
| Table S6 | Shoulder lesions MR-Egger slope (standard) | 0.0698 | 0.00315–1.545 | 0.0921 | 0.0921 | consistent | `07_cross_design_FinnGen_outcome_results.csv` (standard re-fit) |
| Table S6 | Shoulder lesions MR-Egger intercept (standard) | 0.02218 | — | 0.0342 | — | CI not reported for intercept; possible directional pleiotropy (p from archived CSV) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Shoulder lesions Cochran's Q (IVW) | 84.43 (df = 39) | — | < 0.001 | — | CI not applicable (Q/df/p archived; chi-square checked) | `07_cross_design_FinnGen_outcome_results.csv` |
| Results / S2 | PGC-MDD phenotype comparison | 1.019 | 0.996–1.043 | 0.111 | 0.11 | consistent | `02_MDD_to_CNSP_MR_results.csv` |
| Results / S3 | GP-ANXD direct effect (corrected MVMR) | 1.293 | 0.962–1.737 | 0.088 | 0.088 | consistent | `03_MVMR_results_summary.csv`; 27-variant input checked |

Rows in which a confidence interval or p value is absent are addressed in Section 4.

### 2.2 Table S7 step-specific estimates (no intervals reported)

| Location | Estimate | OR | Reported p | Verdict | Archived source |
|---|---|---|---|---|---|
| Table S7 | Insomnia, step 1 | 1.517 | 1.45e-80 | value matches archived output; no CI | `original_outputs/06_ANXD_to_Insomnia_MR.csv` |
| Table S7 | Insomnia, step 2 | 1.164 | 2.36e-06 | value matches archived output; no CI | `original_outputs/06_Insomnia_to_CNSP_MR.csv` |
| Table S7 | BMI, step 1 | 1.209 | 0.002 | value matches archived output; no CI | `original_outputs/06_ANXD_to_BMI_MR.csv` |
| Table S7 | BMI, step 2 | 1.017 | 0.084 | value matches archived output; no CI | `original_outputs/06_BMI_to_CNSP_MR.csv` |
| Table S7 | CRP, step 1 | 1.066 | 0.304 | value matches archived output; no CI | `original_outputs/06_ANXD_to_CRP_MR.csv` |
| Table S7 | CRP, step 2 | 0.999 | 0.826 | value matches archived output; no CI | `original_outputs/06_CRP_to_CNSP_MR.csv` |

These six rows report the primary IVW estimator and carry no confidence
interval, so the interval-based p-value check of Section 1 does not apply.
The archived `06_ANXD_to_CRP_MR.csv` also contains a secondary step-1
weighted-median p value of 0.0063; Table S7 states that its interpretation
column refers to the primary IVW estimator throughout.

## 3. The MR-Egger p values: different statistical procedures

The editorial letter identified four MR-Egger rows whose reported p values did not agree
with the p value implied by their confidence intervals. A full scan found **five** such
rows; four were handled by the p-value reconciliation below, while the fifth
(Table S1, relaxed-threshold MR-Egger, not among the examples given) was instead re-fitted
with the standard estimator, because the archived variant-level data allowed it. The fifth
row is reported here because the verification was performed on all rows rather than on the
examples alone.

For the four reconciled rows, the archived result file labels the estimator
`MR Egger (bootstrap)`. The `pval` value in those rows was produced by that bootstrap
procedure, whereas the 95% confidence interval was constructed as b +/- 1.96 x se, a
two-sided normal approximation. The two therefore came from different statistical
procedures. We have now put these four reported MR-Egger p values on the same two-sided
Wald basis as the confidence intervals, using the archived b and se rather than the
printed, rounded odds ratios. The original result files are retained unchanged as the
record of the primary output; `p_value_reconciliation.csv` maps each archived value to the
value now reported. These four rows retain the archived bootstrap estimator (they were not
re-fitted); they are the MR-Egger rows of Tables S4(a) and S5, and are labelled
`MR Egger (bootstrap)` in those tables. The standard weighted-least-squares estimator
described in Methods applies to the primary Table 1 / Table S1 rows, the relaxed-threshold
MR-Egger row of Tables S1 and S2, and the Table S6 cross-design rows, all of which were
re-fitted. For the relaxed-threshold row, orienting the 182 archived variants in
`real_snp_data.csv` to the exposure-increasing allele and fitting standard MR-Egger gives
b = 0.327751, se = 0.130235, OR 1.388, 95% CI 1.075-1.791, p = 0.0118 (two-sided Wald z,
on the same basis as the interval), reproducing the slope and standard error of the standard
fit archived in `real_mr_results.csv`. The p value printed in that file (0.0127) is the
two-sided t test on df = 180; 0.0118 is the same b and se evaluated on the Wald basis
declared in Methods.

| Location | Archived file | nSNP | b | se | p as archived | p from printed CI (editor's approximation) | p from archived b/se (two-sided) | p now reported |
|---|---|---|---|---|---|---|---|---|
| Table S1, relaxed-threshold MR-Egger (standard WLS re-fit) | `real_mr_results.csv` / `real_snp_data.csv` | 182 | 0.327751 | 0.130235 | 0.0127 (t, df = 180) | 0.0118 | 0.0118 | 0.0118 |
| Table S4(a), reverse MR-Egger | `04_reverse_MR_actual_results.csv` | 25 | -0.029769 | 0.0571987 | 0.292 | 0.607 | 0.6028 | 0.603 |
| Table S5, FinnGen MR-Egger | `05_FinnGen_anxiety_to_CNSP.csv` | 41 | -0.00237298 | 0.0152271 | 0.440 | 0.896 | 0.8762 | 0.876 |
| Table S5, EBI MR-Egger | `05_EBI_anxiety_to_CNSP.csv` | 27 | 0.535712 | 0.954868 | 0.292 | 0.575 | 0.5748 | 0.575 |
| Table S5, UK Biobank MR-Egger | `05_UKB_anxiety_to_CNSP.csv` | 12 | 0.489979 | 2.01606 | 0.390 | 0.808 | 0.8080 | 0.808 |

The values derived from the archived b and se differ slightly from those approximated from
the printed confidence limits (for example 0.876 versus 0.896 for the FinnGen MR-Egger
row). This is rounding, not a second discrepancy: the archived coefficients are the
original analytical output and are the values used in the manuscript.

The Table S6 MR-Egger rows are not part of this five-row archived-bootstrap
correction. Their former custom implementation was replaced by a standard
exposure-oriented weighted least-squares re-fit using the 40 harmonised variants
for each outcome. The current cervicalgia slope and intercept p values are 0.391
and 0.716; the shoulder values are 0.0921 and 0.0342. The shoulder intercept
therefore suggests possible directional pleiotropy and is not described as null.
The Table 1 and S1 (primary) MR-Egger rows were likewise re-fitted with the
standard estimator for this revision; the re-fitted slope and intercept
(p = 0.249 and 0.649) are now the reported values.

## 4. Weighted-median confidence intervals and p values

The editorial letter asked for confidence intervals and p values for the
weighted-median estimates in Tables 1, S1 and S6, or an explanation of why these
were unavailable. No values were imputed. All currently reported weighted-median
rows in those tables now have a standard error, confidence interval and p value
generated by a standard re-fit:

- **Table 1 and the primary-analysis rows of Table S1.** The archived
  `verify_estimates.log` weighted-median routine returned only the point estimate
  (OR 1.185) and no standard error. For this revision the primary weighted median
  was re-fitted with the standard TwoSampleMR estimator (second-order ratio
  weights, bootstrap SE over 10,000 resamples, seed 20261204), giving OR 1.181
  (95% CI 1.014–1.376, p = 0.033). The archived point-only value remains in the
  log as a historical output and is not reported as a result.
- **Table S6.** The two weighted medians were re-fitted from the 40 harmonised
  variants for each FinnGen outcome using second-order ratio weights,
  centred-cumulative-weight interpolation and 10,000 Gaussian-perturbation
  bootstrap draws (seed 20261209). Cervicalgia gave OR 3.362 (95% CI
  0.938–12.053, p = 0.0627); shoulder lesions gave OR 1.818 (95% CI
  1.010–3.274, p = 0.0462). The variant-level input, complete output, run log
  and Python session are deposited.

The relaxed-threshold weighted median in Table S1 (OR 1.215, 95% CI
1.111–1.328, p = 1.88 × 10⁻⁵) was already present with a complete output in
`02_GPANXD_to_CNSP_MR_results.csv`. Notes beneath Tables 1, S1 and S6 identify
the applicable estimator and reproduction details.

## 5. Other findings of the full verification

- **Table S1, historical weighted-mode row.** The earlier statement that no
  deposited output contained this estimate was incorrect: `real_mr_results.csv`
  contains a 182-instrument weighted-mode row whose b, SE and p reproduce the
  previously printed estimate after rounding. The row is not restored because
  the current Table S1 display is limited to the IVW, weighted-median and
  MR-Egger estimators described in Methods. The CSV is retained and explicitly
  labelled historical/provenance.
- **Relaxed-threshold (182-instrument) analysis.** Five archived outputs describe
  this analysis and do not agree in every field. Their differing values and current
  status are listed below so that each difference can be checked against the archived
  file:

  | Archived source | Values as archived | Current status |
  |---|---|---|
  | `02_GPANXD_to_CNSP_MR_results.csv` | IVW 1.190; weighted median 1.215 (1.111–1.328), p = 1.88 × 10⁻⁵; MR-Egger 1.109 (0.918–1.341), bootstrap p = 0.132 / Wald 0.283 | Source of the reported relaxed IVW and weighted-median rows |
  | `05_UKB_GPANXD_replication.csv` | Same point estimates to three decimals; different weighted-median standard error | Historical alternative; not used for the current Table S1 |
  | `verify_estimates.log` | MR-Egger 1.193; weighted median 1.185; Cochran's Q = 210.4; MR-Egger intercept p = 0.78 | Verification-script output; not used as a source of the reported relaxed-threshold effect rows |
  | `01_严格阈值对比分析报告.md` | Weighted median 1.215 (1.114–1.325), p = 1.04 × 10⁻⁵; MR-Egger 1.105 (0.910–1.341), p = 0.153; Q = 210.42, df = 181, p = 0.066 | Source of the reported Q/df/p set only |
  | `real_mr_results.csv` | IVW 1.190, SE 0.031920, p = 5.11 × 10⁻⁸; weighted median 1.215, SE 0.043537, p = 7.84 × 10⁻⁶; MR-Egger 1.388 (1.075–1.791), p = 0.0127 (t); weighted mode 1.193 (0.877–1.622), p = 0.263 | Source of the reported relaxed-threshold MR-Egger slope |

  The three non-standard MR-Egger slopes do not share a single cause, so each is
  accounted for separately. The 1.109 and 1.105 values are two runs of a bootstrap
  implementation: their p values come from the bootstrap and their intervals use a
  normal approximation; they are retained only in the archived files. The 1.193
  value in `verify_estimates.log` is reproduced by an unoriented fit with weights
  abs(bx)/se.outcome^2 and no residual-variance scaling (b = 0.17612, SE = 0.36493,
  OR 1.193, 95% CI 0.583-2.439, p = 0.629). The intercept printed in that same log
  (b = 0.00006, SE = 0.00021, p = 0.78) is reproduced only when the residual-variance
  scaling is applied, so that archived block mixes two standard-error bases. None of
  the three slopes is reported, and all archived files are retained unchanged in the
  deposit.

  `02_GPANXD_to_CNSP_MR_results.csv` remains the source of the relaxed IVW and
weighted-median rows, while the relaxed MR-Egger slope uses the standard re-fit
reproducible from `real_snp_data.csv` and archived in `real_mr_results.csv`.
The Q/df/p set and intercept p retain their separately identified sources below.
No archived output was altered; the archived files are retained in the
deposit, and each reported value is traceable to its stated source.
- **Relaxed-threshold heterogeneity and intercept.** Cochran's Q is now reported as
  one consistent set, Q = 210.4 on 181 degrees of freedom with p = 0.066, from the
  archived heterogeneity report `01_严格阈值对比分析报告.md` (Q = 210.42). The
  reported MR-Egger intercept p = 0.223 in Table S1 is taken from the same standard
  fit as the slope (two-sided Wald z, reproducible from `real_snp_data.csv`). No
  archived output was altered; the archived files are retained in the deposit for
  provenance.
- **Primary 40-instrument set.** IVW is carried by `verify_estimates.log`; the Q/df/p set
  and the standard re-fitted MR-Egger and weighted-median estimates are carried by
  `egger_wm_results.csv`; the harmonised variant-level data are in `real_snp_data.csv`.
  There is no saved R/TwoSampleMR session for this set; the verification script recomputed
  the estimators from the harmonised variant-level data. This limitation is stated in the
  response letter.

- **Multivariable MR source mismatch.** The earlier Table S3 values (34 shared instruments; GP-ANXD OR 1.549, 95% CI 0.171–14.035; PGC-MDD OR 1.015, 95% CI 0.987–1.044) were withdrawn after the generating log showed that the anxiety exposure was UKB anxiety/panic (`ukb-b-17243`), not GP-ANXD (`ukb-b-6991`). The intended analysis was re-run with GP-ANXD and PGC-MDD (`ieu-a-1187`) against CNSP using TwoSampleMR 0.7.8 multivariable extraction, harmonisation and no-intercept IVW. The corrected model has 27 complete shared instruments (9 and 25 genome-wide significant for GP-ANXD and PGC-MDD respectively): GP-ANXD OR 1.293 (95% CI 0.962–1.737), p = 0.088; PGC-MDD OR 0.993 (95% CI 0.946–1.043), p = 0.778. The verification script independently reconstructs both coefficients and residual-scaled standard errors from `03_MVMR_input_data.csv`. This correction does not change the primary IVW analysis or its interpretation.
- **Cross-design secondary-estimator correction.** The former Table S6 random-effects IVW used custom ratio reweighting, the weighted median did not use the stated second-order ratio weights, and MR-Egger lacked exposure-increasing orientation and used non-standard weights. Those outputs were superseded by standard re-fits from `07_cross_design_FinnGen_harmonised.csv` (40 variants per outcome). Multiplicative random-effects IVW retains the fixed-effect point estimate and inflates its standard error by max(1, √(Q/df)); the weighted median and MR-Egger parameterisations are given in Section 4 and Table S6. Fixed-effect IVW and Q are unchanged. The new shoulder MR-Egger intercept is 0.02218 (p = 0.0342), so the former claim that both intercepts were null is withdrawn. The cervicalgia intercept is −0.00844 (p = 0.716). The current output, run log and Python session are deposited with the variant-level input.

## 6. Files supplied with this revision for editorial verification

| File | Content |
|---|---|
| `p_value_reconciliation.csv` | b, se, archived p and corrected two-sided p for all five MR-Egger rows |
| `statistical_verification_script.py` | regenerates this record from the frozen template; checks transcribed estimates, archived p values, intervals and Q statistics, and independently reconstructs the corrected MVMR |
| `code/07_cross_design_FinnGen_outcome.py` | standard cross-design harmonisation, fixed- and multiplicative-random-effects IVW, weighted median, MR-Egger and Q calculations |
| `original_outputs/07_cross_design_FinnGen_harmonised.csv` | 40 harmonised variants for each FinnGen outcome used in the standard cross-design re-fits |
| `original_outputs/07_cross_design_FinnGen_outcome_results.csv` | complete current cross-design estimates, intervals, p values and Q/df/p triples |
| `original_outputs/07_cross_design_standard_refit_log.txt`, `07_cross_design_standard_refit_session.txt` | successful cross-design run record and Python session, including seed 20261209 and 10,000 bootstrap draws |
| `HARMONISATION.md` | allele orientation and harmonisation procedure, including the MR-Egger orientation question |
| `REVERSE_MR_POWER_NOTES.md` | how the combined R-squared was obtained and the limits of the power approximation |
| `MEDIATION_WITHDRAWAL.md` | provenance of the withdrawn bootstrap interval (15.2–61.4%) and the legacy 1.18-based estimate (38.3%) |
| `MEDIATION_REPRODUCTION.md` | recalculation of the reported insomnia proportion (28.5%) with the primary-analysis denominator and its bootstrap interval |
| `code/71_mediation_bootstrap.py` | fixed-seed script that regenerates the mediated proportion and interval from archived files |
| `original_outputs/mediation_bootstrap_result.txt` | fixed-seed output of that reproduction script |
| `INSTRUMENT_LISTS.md` | instrument sets and counts used in each analysis |
| `code/03_MVMR_GPANXD_MDD_recompute.R` | corrected GP-ANXD/PGC-MDD multivariable extraction, harmonisation and IVW analysis |
| `original_outputs/03_MVMR_input_data.csv` | 27 complete harmonised variants used in the corrected MVMR |
| `original_outputs/03_MVMR_results_summary.csv`, `03_MVMR_run_log.txt`, `03_MVMR_session_info.txt` | corrected MVMR estimates, successful run record and software session |
| `CORRECTIONS.md` | dated record of corrections, including the 2026-11-08 power correction that supersedes the 3.095 paragraph in the run log |
| `code/make_figures.py` | script that draws the three regression lines in Figure 2 from `original_outputs/real_snp_data.csv` |
| `original_outputs/run_log_02_03_06.txt` | archived run log for the relaxed-threshold analysis; retained unchanged for provenance |
| `code/82_relaxed_egger.R` | runnable 182-instrument reproduction of the reported relaxed-threshold MR-Egger slope and intercept from `real_snp_data.csv`, using the same estimator definition as `egger_wm_recompute.R` |
| `original_outputs/82_relaxed_egger_results.txt` | printed output of that script: b = 0.327750624, SE = 0.130235352, OR 1.388, 95% CI 1.075-1.791, reported p = 0.0118 (Wald z), archived p = 0.0127 (t, df = 180), intercept p = 0.223 |
| `original_outputs/01_严格阈值对比分析报告.md` | archived source of the reported Cochran's Q set (Q = 210.4, df = 181, p = 0.066) |
| `original_outputs/real_mr_results.csv` | fifth archived 182-instrument output; source of the reported relaxed-threshold MR-Egger slope; other rows are historical/provenance |
| `original_outputs/submitted_version_full_text.txt` | line 62, the original wording of the withdrawn bootstrap interval |
| `original_outputs/06_ANXD_to_BMI_MR.csv`, `06_BMI_to_CNSP_MR.csv`, `06_ANXD_to_CRP_MR.csv`, `06_CRP_to_CNSP_MR.csv` | step-specific mediation outputs for the BMI and CRP rows of Table S7 |

Paths in this record correspond to the accompanying package as follows:
`results/...` in the prose refers to `original_outputs/...`, and `code/...`
refers to `code/...` in the same package. Every file named in this record is
present in the package and in the public deposit.

