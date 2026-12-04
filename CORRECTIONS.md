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

## 2026-12-04 — Statistical verification and reporting corrections (sixth submission)

Every estimate reported in the manuscript, Tables 1-3 and Tables S1-S6 was checked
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
   one instrument was withdrawn: the per-variant contributions were not archived and cannot
   be reconstructed. The Brion approximation is described as approximate for a binary
   outcome. See `verification/REVERSE_MR_POWER_NOTES.md`.
5. The **quantitative insomnia mediation result** (38.3%; intervals 15.2-61.4% and
   21.9-54.7%) was withdrawn in full. The bootstrap interval had never been computed, the
   delta-method denominator log(1.18) was a legacy hard-coded parameter, the two mediation
   steps used different instrument sets from the primary analysis, and the interval did not
   propagate total-effect uncertainty or covariance. See `verification/MEDIATION_WITHDRAWAL.md`.
6. Instrument counts, dataset-independence wording and the qualification of the
   replication statement were corrected; see `verification/INSTRUMENT_LISTS.md` and
   `verification/HARMONISATION.md`.

No new data were collected and no new Mendelian randomisation analysis was run. The primary
analysis, the instrument sets, the direction of the findings and all files under `code/` and
`results/` are unchanged.
