# Corrections

## 2026-11-08 — Reverse-MR minimum detectable OR

The values 3.10 / 2.97 in the manuscript and 3.095 / 2.971 in Table S4 and in `results/04_reverse_MR_power_analysis.csv` did not follow from the archived power calculation. The original run log prints 59.2% power at OR = 1.1 and 98.7% at OR = 1.2, which is incompatible with a minimum detectable OR of 3.095.

Recomputed with the same Brion approximation and the archived parameters (outcome n = 459,560; combined R2 = 0.001152; two-sided alpha = 0.05):

- 80% power: **1.129** (reported as 1.13)
- 50% power: **1.089** (reported as 1.09)

`code/04_reverse_MR_power_calculation.R` now uses those fixed parameters, reproduces the archived power curve exactly, and regenerates both result files without a live API call. The earlier placeholder version (12 SNPs, R2 = 0.008) has been replaced. The manuscript's interpretation of the null reverse result was revised accordingly. A separate correction to the primary-analysis figures was made on 2026-11-18 and is recorded below.

## 2026-11-18 — Primary-analysis figures

During the current revision the primary-analysis figures in the manuscript were checked against the archived analytical output `results/verify_estimates.log`, which reports 40 genome-wide significant (p < 5 × 10⁻⁸), non-ambiguous instruments. The corresponding estimates are:

- IVW OR = 1.249 (95% CI 1.126–1.385), p = 2.53 × 10⁻⁵
- Weighted median OR = 1.185
- MR-Egger OR = 1.249 (95% CI 0.356–4.384), p = 0.729; intercept p = 0.979
- Cochran's Q = 45.5 (df = 39), p = 0.220

The manuscript, Table 1, Table S1 and the legends of Figures 2 and S1 now use this 40-instrument set. Earlier figures based on a 41-instrument set (IVW OR = 1.232) are withdrawn; no archived analysis output supports that set. `results/verify_estimates.log` is included in this deposit as the source of the corrected values. The relaxed-threshold sensitivity analysis (182 instruments, IVW OR = 1.190) is unchanged. The reverse-MR minimum detectable odds ratios (1.129 at 80% power and 1.089 at 50% power) are a separate quantity and are not affected by this correction.

## 2026-12-07 — Mediation proportion recalculated with the primary-analysis denominator

The insomnia mediation proportion was recalculated in response to the editorial request for a methodologically justified denominator and a reproducible interval. The legacy denominator log(1.18) was replaced by the primary-analysis total effect OR 1.249 (95% CI 1.126–1.385; 40 genome-wide significant instruments, `verify_estimates.log`). Using the archived step coefficients (`06_ANXD_to_Insomnia_MR.csv`, `06_Insomnia_to_CNSP_MR.csv`) the point estimate is 28.5%; a parametric bootstrap (200,000 draws, seed 20261207) that resamples both steps and the total effect gives a 95% interval of 14.7–58.5% (16.5–40.9% with the denominator fixed). The script `code/71_mediation_bootstrap.py`, its output `original_outputs/mediation_bootstrap_result.txt` and `MEDIATION_REPRODUCTION.md` are supplied. The fabricated interval 15.2–61.4% and the legacy 1.18-based estimate 38.3% remain withdrawn. No primary-analysis estimate, instrument set, figure or code was changed.

## 2026-12-04 — Statistical verification and reporting corrections (sixth submission)

Every estimate reported in the manuscript, Tables 1-3 and Tables S1-S7 was checked
against the deposited outputs. The full record is `verification/STATISTICAL_VERIFICATION_RECORD.md`;
the arithmetic is reproducible with `verification/statistical_verification_script.py`, and
`verification/p_value_reconciliation.csv` maps each archived p value to the value now reported.

1. **Five MR-Egger rows** were labelled `MR Egger (bootstrap)` in the archived result files.
   Their confidence intervals use a two-sided normal approximation (b +/- 1.96 x se) while
   the archived p values came from the bootstrap procedure. All five were placed on the same
   two-sided Wald basis as their intervals: Table S4(a) reverse MR-Egger 0.292 -> 0.603;
   Table S5 FinnGen 0.440 -> 0.876; Table S5 EBI 0.292 -> 0.575; Table S5 UK Biobank
   0.390 -> 0.808; Table S1 relaxed-threshold MR-Egger 0.132 -> 0.283. The archived result
   files are retained unchanged.
2. The relaxed-threshold **weighted-mode** row of Table S1 (OR 1.193, 95% CI 0.877-1.622,
   p = 0.263) had no supporting output in any deposited file and was withdrawn.
3. Confidence intervals and p values for the **weighted median** are unavailable where the
   archived verification routine returns only a point estimate; they have not been imputed.
   The reason is documented in Section 4 of the Verification Record.
4. The statement that the reverse-MR combined R2 was "effectively unchanged" after removing
   one instrument was withdrawn. On 7 December 2026 the original script was re-run with a
   fresh OpenGWAS token: the 26-variant combined R2 = 0.001152382 reproduces the archived
   0.001152, and the excluded variant rs4973076 contributes 3.9756e-5 (3.45%); removing it
   leaves 0.001112626. The per-variant file
   `verification/original_outputs/04_CNSP_instruments_R2_Fstat.csv` is now supplied. The
   Brion approximation remains described as approximate for a binary outcome. See
   `verification/REVERSE_MR_POWER_NOTES.md`.
5. The **quantitative insomnia mediation result** (38.3%; intervals 15.2-61.4% and
   21.9-54.7%) was withdrawn in full. The bootstrap interval had never been computed, the
   delta-method denominator log(1.18) was a legacy hard-coded parameter, the two mediation
   steps used different instrument sets from the primary analysis, and the interval did not
   propagate total-effect uncertainty or covariance. See `verification/MEDIATION_WITHDRAWAL.md`.
6. Instrument counts, dataset-independence wording and the qualification of the
   replication statement were corrected; see `verification/INSTRUMENT_LISTS.md` and
   `verification/HARMONISATION.md`.

Apart from the reproduction of an archived diagnostic recorded in the 7 December 2026 section below, no new data were collected and no new Mendelian randomisation analysis was run for this submission. The primary
analysis, the instrument sets, the direction of the findings and all files under `code/` and
`results/` are unchanged.


## 2026-12-04 — Additional source files and two clarifications (same sixth submission)

Following a further read-only audit before upload, the following were added to the
accompanying package and to this public version. All are pre-existing files; none
was created for this revision.

- `verification/code/make_figures.py` — draws the three Figure 2 regression lines
  from the harmonised variant-level data.
- `verification/original_outputs/06_ANXD_to_BMI_MR.csv`,
  `06_BMI_to_CNSP_MR.csv`, `06_ANXD_to_CRP_MR.csv`, `06_CRP_to_CNSP_MR.csv` —
  step-specific mediation outputs for the BMI and CRP rows of Table S7.
- `verification/original_outputs/run_log_02_03_06.txt`,
  `01_严格阈值对比分析报告.md`, `submitted_version_full_text.txt` — the sources
  cited for the two Cochran's Q p values, the MR-Egger intercept p value and the
  original wording of the withdrawn bootstrap interval.
- `verification/CORRECTIONS.md` — this record, so that the 2026-11-08 power
  correction can be read from the uploaded package.

One statement was withdrawn from the explanatory notes. An earlier note attributed
the combined R-squared (0.001152) to `sum(F_stat/(F_stat+n-2))`, but
`code/01_strict_threshold_comparison.R` line 75 uses `nrow(dat_strict)-2` and
cannot yield that value; that attribution was withdrawn. On 7 December 2026 the
original script was re-run with a fresh token and reproduced R2 = 0.001152382 from
26 CNSP instruments; the per-variant file
`verification/original_outputs/04_CNSP_instruments_R2_Fstat.csv` was regenerated
and is now supplied. The power estimates remain conditional on the archived
26-variant R2 and are described as approximate. In addition, the power paragraph of
`run_log_04_05_v2.txt`
(3.095 at 80% power, "Null finding is INCONCLUSIVE") is a superseded early
computation that contradicts the same log's power curve; it is not a source for
the reported 1.129 and 1.089. See `verification/REVERSE_MR_POWER_NOTES.md`.

`code/` and `results/` in the deposit are unchanged. Apart from the 7 December 2026 reproduction recorded below, no new analysis was run.


## 2026-12-04 — Final reporting corrections (final public version)

A further read-only audit before upload identified three reporting issues, all
corrected before the final release:

1. The abstract now qualifies the reverse-MR power statement ("uninformative
   under an approximate power calculation") instead of reporting the 80% threshold
   without qualification.
2. "Recomputed from/with the archived parameters" in the Results and in Table S4(b)
   was replaced by wording that does not imply the power calculation was repeated
   for the final 25-variant instrument set.
3. The Statistical Verification Record no longer claims that every reported
   estimate is enumerated as a row; it states that heterogeneity statistics,
   MR-Egger intercepts and reverse-MR power inputs are documented in the table
   notes and in the archived outputs named in Section 6.

No numerical result, instrument set, figure, or any file under `code/` or
`results/` changed. Apart from the 7 December 2026 reproduction recorded below, no new data were collected and no new MR analysis was run.


## 2026-12-04 — Same-source relaxed-threshold diagnostic (v1.0.11)

The relaxed-threshold Cochran's Q p reported in the Results text and Table S1
was changed from 0.066 to 0.0703. The value 0.0703 is printed in
`verification/original_outputs/run_log_02_03_06.txt`, the same archived run that
supplies the relaxed-threshold IVW (OR 1.190), weighted median (OR 1.215) and
MR-Egger intercept (p 0.225). The four relaxed-threshold diagnostics in the
Results text and Table S1 are therefore taken from one run. The alternative
value 0.066 remains in `verification/original_outputs/01_严格阈值对比分析报告.md`
(Q = 210.42) and is retained unchanged as an original output; it is disclosed in
the Statistical Verification Record and is not the reported value. No numerical
estimate, instrument set, figure, code file or result table changed, and no new
Mendelian randomisation analysis was run beyond the 7 December 2026 reproduction recorded below; only the source attribution of one
already-reported heterogeneity diagnostic was aligned to the same run as the
other rows.


## 2026-12-07 — Reproduction of the archived reverse-MR R² (v1.0.12)

On 7 December 2026 the archived script `run_04_reverse_MR_power.R` was re-run
with a fresh OpenGWAS token (the token embedded in the archived script had
expired). Using the same extraction (`ukb-b-16118`, p < 1 × 10⁻⁵, clumped) and
the same variance formula, the re-run returned 26 CNSP instruments and a
combined R² of 0.001152382, matching the archived 0.001152; mean/minimum F were
21.4/19.5 and the Brion minimum detectable odds ratios were unchanged (1.129
at 80% power, 1.089 at 50%). The per-variant output missing from the original
run, `verification/original_outputs/04_CNSP_instruments_R2_Fstat.csv`, was
regenerated and is now supplied; it gives rs4973076 R² = 3.9756 × 10⁻⁵ (3.45%
of the total) and a 25-variant total of 0.001112626. The statement in the fifth
version that R² was "effectively unchanged" remains withdrawn. This is a
reproduction of an archived diagnostic, not a new Mendelian randomisation
hypothesis or a change to the primary analysis: no estimate, instrument set,
figure or file under `code/` or `results/` was altered, and no saved R session
from the original run existed or was restored. Creators remain Anonymous.
