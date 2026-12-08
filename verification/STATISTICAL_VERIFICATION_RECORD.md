# Statistical Verification Record

**Manuscript 3082992 | Sixth submission | 4 December 2026**

This record accompanies the point-by-point response. It was produced in response to the
request to verify **all** reported statistical estimates against the original analytical
outputs, not only the four examples identified in the editorial letter. The 52 rows below
list the reported MR estimates in the manuscript, Tables 1-3 and Tables S1-S7, each with
the archived file that carries it where a source exists; three rows are withdrawn or no longer reported (Sections 2.1 and 5). Cochran's Q statistics and the MR-Egger intercepts that carry a reported p value are
enumerated as rows in Section 2.1; the reverse-MR power inputs are documented in the table
notes and in the archived outputs named in Section 6 rather than as rows. The estimation rows in this record were transcribed from deposited outputs or
recomputed arithmetically from their printed values; no new MR analysis was run
for them. The one later addition, the insomnia mediation proportion (28.5%,
95% CI 14.7–58.5%), is a documented recalculation of 7 December 2026 using the
archived step coefficients and the primary total effect; see
`MEDIATION_REPRODUCTION.md`.

## 1. Verification procedure

For any row reporting an odds ratio with a 95% confidence interval, the standard error on
the log-odds scale was recovered as SE = (ln CI_upper - ln CI_lower) / 3.92, the z statistic
as z = ln(OR) / SE, and the two-sided p value as p = erfc(|z| / sqrt(2)). Agreement between
this recomputed p and the reported p was assessed with a tolerance that allows for the
rounding of printed odds ratios and limits. Rows reporting only a statistic (Cochran's Q,
MR-Egger intercept) were checked against the corresponding line of the archived log.

## 2. Result of the full scan

The scan covered 52 reported estimate rows: 41 rows in Section 2.1 (six of them
re-fitted with the standard estimator: four MR-Egger rows and two weighted-median rows), the five MR-Egger rows in Section 3, and the six
step-specific estimates of Table S7 in Section 2.2. Apart from the MR-Egger rows discussed in
Section 3, every reported odds ratio, confidence interval and p value is mutually
consistent with its archived output within rounding. One row (Table S1, relaxed-threshold
weighted mode) had no supporting output in any deposited file and has been withdrawn. The
two Table S6 MR-Egger slope rows were also removed from Table S6: their archived non-standard
implementation gives intervals that are not interpretable, and the FinnGen variant-level data
needed for a standard re-fit are not deposited. They are retained here only to disclose those
archived values; they are not reported as results.

### 2.1 Line-by-line verification (41 rows, including six standard re-fits: four MR-Egger rows and two weighted-median rows)

| Location | Estimate | OR | 95% CI | Reported p | p implied by CI | Verdict | Archived source |
|---|---|---|---|---|---|---|---|
| Table 1 | IVW (primary) | 1.249 | 1.126–1.385 | 2.53e-05 | 2.55e-05 | consistent | `verify_estimates.log` |
| Table 1 | Weighted median (standard re-fit) | 1.181 | 1.014–1.376 | 0.033 | 0.033 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table 1 | MR-Egger (standard re-fit) | 1.439 | 0.775–2.671 | 0.249 | 0.249 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table 1 | MR-Egger intercept (standard re-fit) | −0.00096 | — | 0.649 | 0.649 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table 1 | Cochran's Q (IVW) | — | — | 0.22 | — | CI not applicable (Q statistic; p from log) | `verify_estimates.log` |
| Table S1 | Primary IVW | 1.249 | 1.126–1.385 | 2.53e-05 | 2.55e-05 | consistent | `verify_estimates.log` |
| Table S1 | Primary weighted median (standard re-fit) | 1.181 | 1.014–1.376 | 0.033 | 0.033 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table S1 | Primary MR-Egger (standard re-fit) | 1.439 | 0.775–2.671 | 0.249 | 0.249 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table S1 | Primary MR-Egger intercept (standard re-fit) | −0.00096 | — | 0.649 | 0.649 | consistent | `egger_wm_results.csv` (standard TwoSampleMR re-fit) |
| Table S1 | Primary Cochran's Q | — | — | 0.22 | — | CI not applicable (Q statistic; p from log) | `verify_estimates.log` |
| Table S1 | Relaxed IVW | 1.19 | 1.123–1.261 | 4.27e-09 | 4.02e-09 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S1 | Relaxed weighted median | 1.215 | 1.111–1.328 | 1.88e-05 | 1.88e-05 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S1 | Relaxed weighted mode | 1.193 | 0.877–1.622 | 0.263 | 0.261 | withdrawn — no archived source | `NO ARCHIVED OUTPUT` |
| Table S1 | Relaxed MR-Egger intercept | — | — | 0.225 | — | CI not reported for intercept (p from log) | `run_log_02_03_06.txt` |
| Table S1 | Relaxed Cochran's Q | 210.4 (df = 181) | — | 0.066 | — | CI not applicable (Q statistic; p from archived heterogeneity report) | `01_严格阈值对比分析报告.md` (Q/df/p set) |
| Table S2 | GP-ANXD IVW | 1.19 | 1.123–1.261 | 4.27e-09 | 4.02e-09 | consistent | `02_GPANXD_to_CNSP_MR_results.csv` |
| Table S2 | GP-ANXD weighted median | 1.215 | — | 1.88e-05 | — | CI unavailable (p reported) | `02_phenotype_comparison_summary.csv` |
| Table S2 | PGC-MDD IVW | 1.019 | 0.996–1.043 | 0.111 | 0.11 | consistent | `02_MDD_to_CNSP_MR_results.csv` |
| Table S2 | PGC-MDD weighted median | 1.023 | — | 0.188 | — | CI unavailable (p reported) | `02_MDD_to_CNSP_MR_results.csv` |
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
| Table S6 | Cervicalgia weighted median (ratio-scale) | 3.642 | — | — | — | CI and p unavailable (no archived SE/p) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Cervicalgia MR-Egger slope | 6.825 | 0.000365–127692 | 0.702 | 0.702 | withdrawn — not reported in Table S6 | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Cervicalgia MR-Egger intercept | — | — | 0.431 | — | CI not reported for intercept (p from log) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table 3 / S6 | Shoulder lesions IVW fixed | 1.886 | 1.294–2.748 | 0.00096 | 0.000959 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table 3 / S6 | Shoulder lesions IVW random | 1.985 | 1.094–3.602 | 0.024 | 0.0241 | consistent | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Shoulder lesions weighted median (ratio-scale) | 2.97 | — | — | — | CI and p unavailable (no archived SE/p) | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Shoulder lesions MR-Egger slope | 1.629 | 0.015–172.6 | 0.838 | 0.838 | withdrawn — not reported in Table S6 | `07_cross_design_FinnGen_outcome_results.csv` |
| Table S6 | Shoulder lesions MR-Egger intercept | — | — | 0.926 | — | CI not reported for intercept (p from log) | `07_cross_design_FinnGen_outcome_results.csv` |
| Results / S2 | PGC-MDD phenotype comparison | 1.019 | 0.996–1.043 | 0.111 | 0.11 | consistent | `02_MDD_to_CNSP_MR_results.csv` |
| Results / S3 | MVMR anxiety direct effect | 1.549 | 0.171–14.035 | 0.7 | 0.697 | consistent | `03_MVMR_results_summary.csv` |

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

The two Table S6 MR-Egger slope rows are not affected by this p-value correction: their p
values came from `07_cross_design_FinnGen_outcome_results.csv` and are already two-sided and
consistent with their intervals. The Table 1 and S1 (primary) MR-Egger rows were re-fitted
with the standard estimator for this revision; the old non-standard p = 0.729 was internally
consistent, and the re-fitted slope and intercept (p = 0.249 and 0.649) are now the reported
values. The two Table S6 intercepts were checked against the archived log and are unchanged.

## 4. Weighted-median confidence intervals and p values

The editorial letter asked for confidence intervals and p values for the weighted-median
estimates in Tables 1, S1 and S6, or an explanation of why these are unavailable. They are
unavailable for the following archived reason, and no values have been imputed:

- **Table 1 and the primary-analysis rows of Table S1.** The archived `verify_estimates.log`
  weighted-median routine returned only the point estimate (OR 1.185) and no standard error.
  For this revision the primary weighted median was re-fitted with the standard TwoSampleMR
  estimator (ratio weights, bootstrap SE over 10,000 resamples, seed 20261204), giving OR 1.181
  (95% CI 1.014–1.376, p = 0.033), now reported in Table 1 and Table S1. The archived
  point-only value remains in the log as a historical output and is not reported as a result.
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
- **Relaxed-threshold heterogeneity and intercept.** Cochran's Q is now reported as
  one consistent set, Q = 210.4 on 181 degrees of freedom with p = 0.066, from the
  archived heterogeneity report `01_严格阈值对比分析报告.md` (Q = 210.42). The run log
  `run_log_02_03_06.txt` prints only Q_pval = 0.0703 for this analysis, without the Q
  statistic or degrees of freedom, so it cannot form a checkable Q/df/p triple; `verify_estimates.log`
  prints Q = 210.4 with an MR-Egger intercept p of 0.78. These alternative values are
  disclosed here so that the source of each printed value is unambiguous; no archived
  output was altered. The MR-Egger intercept p = 0.225 reported in Table S1 is taken
  from the same run log as the other relaxed-threshold rows.
- **Primary 40-instrument set.** IVW and Cochran's Q are carried by `verify_estimates.log`;
  the standard re-fitted MR-Egger and weighted-median estimates are carried by
  `egger_wm_results.csv`; the harmonised variant-level data are in `real_snp_data.csv`.
  There is no saved R/TwoSampleMR session for this set; the verification script recomputed
  the estimators from the harmonised variant-level data. This limitation is stated in the
  response letter.

## 6. Files supplied with this revision for editorial verification

| File | Content |
|---|---|
| `p_value_reconciliation.csv` | b, se, archived p and corrected two-sided p for all five MR-Egger rows |
| `statistical_verification_script.py` | the script that recomputes the archived p values and regenerates this record from the frozen template |
| `HARMONISATION.md` | allele orientation and harmonisation procedure, including the MR-Egger orientation question |
| `REVERSE_MR_POWER_NOTES.md` | how the combined R-squared was obtained and the limits of the power approximation |
| `MEDIATION_WITHDRAWAL.md` | provenance of the withdrawn bootstrap interval (15.2–61.4%) and the legacy 1.18-based estimate (38.3%) |
| `MEDIATION_REPRODUCTION.md` | recalculation of the reported insomnia proportion (28.5%) with the primary-analysis denominator and its bootstrap interval |
| `code/71_mediation_bootstrap.py` | fixed-seed script that regenerates the mediated proportion and interval from archived files |
| `original_outputs/mediation_bootstrap_result.txt` | fixed-seed output of that reproduction script |
| `INSTRUMENT_LISTS.md` | instrument sets and counts used in each analysis |
| `CORRECTIONS.md` | dated record of corrections, including the 2026-11-08 power correction that supersedes the 3.095 paragraph in the run log |
| `code/make_figures.py` | script that draws the three regression lines in Figure 2 from `original_outputs/real_snp_data.csv` |
| `original_outputs/run_log_02_03_06.txt` | archived source of MR-Egger intercept p = 0.225; prints an alternative Cochran's Q p = 0.0703 without the Q statistic |
| `original_outputs/01_严格阈值对比分析报告.md` | archived source of the reported Cochran's Q: Q = 210.42, df = 181, p = 0.066 |
| `original_outputs/submitted_version_full_text.txt` | line 62, the original wording of the withdrawn bootstrap interval |
| `original_outputs/06_ANXD_to_BMI_MR.csv`, `06_BMI_to_CNSP_MR.csv`, `06_ANXD_to_CRP_MR.csv`, `06_CRP_to_CNSP_MR.csv` | step-specific mediation outputs for the BMI and CRP rows of Table S7 |

Paths in this record correspond to the accompanying package as follows:
`results/...` in the prose refers to `original_outputs/...`, and `code/...`
refers to `code/...` in the same package. Every file named in this record is
present in the package and in the public deposit.

