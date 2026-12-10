# Corrections

## 2026-12-10 — runnable reproduction script and slope-specific mechanism account

A verification check found that the statement that the relaxed-threshold MR-Egger
slope is reproducible from the deposited variant-level data had no runnable entry
point in the package, and that one Section 5 sentence attributed three non-standard
slopes to a single cause (instrument orientation and weighting) that does not fit
the 1.193 value. This revision adds `code/82_relaxed_egger.R` and its printed output
`original_outputs/82_relaxed_egger_results.txt`, which reproduce the reported slope
(b = 0.327750624, SE = 0.130235352, OR 1.388, 95% CI 1.075-1.791) and intercept
(p = 0.223) from `real_snp_data.csv` using the same estimator definition as
`egger_wm_recompute.R`. Section 5 now explains the three non-standard slopes
separately, including that the archived block mixing 1.193 uses two standard-error
bases. No OR, CI, p value, instrument set, figure, mediation result or conclusion
changes; the reported p basis remains the Wald z value 0.0118.

## 2026-12-09 — Table 1 method label aligned with the fixed-effect IVW basis

The primary Table 1 row for OR 1.249 (95% CI 1.126–1.385, p = 2.53 x 10^-5)
was labelled `IVW (primary)`. That described the analysis role rather than the
estimator and did not match the Methods statement that the primary IVW is
fixed-effect, the Results wording `fixed-effect IVW OR = 1.249`, Table S1, or
the archived TwoSampleMR method label. The row is now labelled `IVW (fixed
effects)` in Table 1 and in the Statistical Verification Record. The table
caption continues to identify the analysis as primary; no OR, CI, p value,
instrument set, figure, mediation result or conclusion changes.

## 2026-12-09 — v1.0.20 single p basis for the relaxed-threshold MR-Egger row

A second source-to-output review found that the reported relaxed-threshold
MR-Egger slope (OR 1.388, 95% CI 1.075–1.791) carried a p value of 0.0127
computed as a two-sided t probability (df = 180), while its interval used the
normal approximation b ± 1.96 × se. Methods state that effect-estimate p
values are two-sided Wald z tests computed on the same basis as their
confidence intervals. To put the row on one basis, the reported p is now the
two-sided Wald z value 0.0118 from the same b and se; the accompanying
MR-Egger intercept p is 0.223 on the same Wald-z basis. OR and CI are unchanged.
All competing archived slope/SE values and the mis-keyed interval-derived p
(0.285) were removed from the reported tables and the verification narrative;
the archived files themselves are retained unchanged for provenance.
No primary IVW, instrument set, figure, mediation or conclusion value changed.

## 2026-12-09 — v1.0.19 reported relaxed-threshold MR-Egger value and reporting alignment (p basis superseded by v1.0.20)

A source-to-output check of v1.0.18 found that the relaxed-threshold
MR-Egger slope had been presented only as a disclosed archived bootstrap value
(OR 1.109; p = 0.132 archived / 0.283 Wald), while the standard estimator
described in Methods could be reproduced from the deposited variant-level data.
This release adopts that standard re-fit as the reported value and aligns the
accompanying statements; it does not change the primary analysis.

- The 182-instrument relaxed-threshold MR-Egger slope is now the standard
  inverse-variance-weighted least-squares re-fit from `real_snp_data.csv`,
  oriented to the exposure-increasing allele: b = 0.327750624226038,
  SE = 0.130235352398683, OR 1.388 (95% CI 1.075–1.791), p = 0.0127
  (two-sided t, df = 180), reproducing row 3 of `real_mr_results.csv`. From v1.0.20
  the reported p is the Wald-z equivalent 0.0118 on the same b and se.
  The archived bootstrap slope (OR 1.109; p = 0.132 archived / 0.283 Wald)
  and intercept p = 0.225 are retained for provenance only.
- The five reported MR-Egger p values are now described as four two-sided
  Wald tests plus one standard WLS re-fit: S1 relaxed = 0.0118 (Wald z on the standard re-fit; 0.0127 as printed in the archived file);
  re-fit); S4 = 0.603, S5 FinnGen = 0.876, S5 EBI = 0.575 and S5 UKB = 0.808
  are unchanged.
- Reporting statements were aligned across the manuscript, supplementary
  tables, response letter and Verification Record: all IVW estimates are
  labelled fixed-effect; the re-fit count is three estimators x two tables =
  six rows from three actual primary fits; the corrected 27-variant MVMR
  instrument-strength summary is reported from the deposited input (median F
  18.9 for GP-ANXD and 33.3 for PGC-MDD; conditional F not computed, stated as
  a limitation); the withdrawn-row wording is "source-verified but not
  retained"; and the reverse-MR R² wording remains limited.
- The abstract, Discussion and Conclusions restrict the inference to the
  fixed-effect IVW direction together with the possible shoulder directional
  pleiotropy; exploratory and approximate qualifications are retained.

No primary IVW estimate, instrument set, figure, mediation result or study
conclusion changes. Version 1.0.18 is superseded. Creators remain Anonymous.

## 2026-12-09 — v1.0.18 final text and public-entry synchronization (superseded by v1.0.19)

Independent read-only review of the published v1.0.17 archive identified
documentation/provenance errors and stale public-code entries. This release
corrects them without changing any statistical result.

- The response letter and `MEDIATION_REPRODUCTION.md` now state that the
  step/total-effect covariance is unknown, may be non-zero and cannot be
  estimated from the deposited summary data alone. They no longer infer that
  shared UK Biobank summary statistics make the covariance certainly non-zero.
  The corresponding historical summary in README is clarified in the same way.
- The Table S2 introduction in the accompanying supplementary materials no
  longer describes the GP-ANXD and PGC-MDD instrument-selection procedures as
  identical: GP-ANXD used 182 instruments retained after relaxed-threshold
  selection (p < 1 × 10⁻⁵), whereas PGC-MDD used 32 instruments retained after
  genome-wide selection (p < 5 × 10⁻⁸). The comparison remains descriptive.
- The earlier claim that the relaxed-threshold weighted-mode row had no archived
  source is withdrawn as factually incorrect. `real_mr_results.csv` contains the
  182-instrument row (b = 0.176082714591095, SE = 0.156923410514946,
  p = 0.263309091712177), corresponding to OR 1.193 (0.877–1.622), p = 0.263.
  It is supplied as historical/provenance and is not restored to the current
  IVW/weighted-median/MR-Egger Table S1 display. The response letter and
  Verification Record now disclose five, not four, archived relaxed-threshold
  outputs, including this file's alternative IVW, weighted-median and standard
  MR-Egger fields and each source's current-use status.
- The public root `code/01_strict_threshold_comparison.R` entry is replaced by
  the corrected current `verification/code/01_strict_threshold_comparison.R`
  copy. The root entry therefore uses the TwoSampleMR `b` field and the current
  182-instrument relaxed-threshold comparison rather than the former
  `$estimate` field and historical 192-instrument placeholder values.
- The root `02_phenotype_comparison_PGC.R` and `05_FinnGen_validation.R` scripts
  are explicitly labelled historical/provenance in both their file headers and
  README. They are no longer presented as current generators of Tables S2 or S5;
  README points instead to the actual archived result CSVs and Verification
  Record. The root legacy `06_mediation_MR_analysis.R` comment now points to the
  actual public path `verification/code/71_mediation_bootstrap.py`.

No numerical result, instrument set, figure, statistical output or study
conclusion changes. Version 1.0.17 is superseded. Creators remain Anonymous.

## 2026-12-09 — v1.0.17 verification alignment, corrected MVMR and standard cross-design re-fit (superseded by v1.0.18)

A read-only review of v1.0.16 identified residual historical-version,
archived-output-count, path-description and scope inconsistencies. Final
source-to-output checks also identified an exposure-definition mismatch in the
archived MVMR summary and non-standard cross-design secondary estimators. This
release corrects the documentation, MVMR and cross-design secondary results.

- Historical release notes now use past tense and superseded labels; v1.0.17 was
  the current release at that stage and is superseded by v1.0.18.
- At that stage, the Statistical Verification Record and response letter disclosed
  four archived relaxed-threshold outputs, including the alternative weighted-median
  and MR-Egger values in `01_严格阈值对比分析报告.md`; v1.0.18 adds the fifth
  historical output `real_mr_results.csv` and corrects the weighted-mode provenance.
- The Egger/weighted-median reproduction script writes both outputs to
  `original_outputs/`; the MR-PRESSO script uses the archived filename
  `mr_presso_40_result.txt`; HARMONISATION and the figure-script comment match
  the actual paths.
- The response and cover letters limit the metadata statement to author-identifying
  Word properties and state accurately that the Zenodo creator field is Anonymous
  while the GitHub-integration code-repository field and archive filename contain
  the repository account name.
- Second-order ratio-weight wording and the Table S5/S6 scope were aligned across
  the manuscript materials and verification notes.
- Field-level verification now covers 56 rows: 45 in Section 2.1, five in Section 3
  and six in Section 2.2. The PGC-MDD Egger/intercept and two Table S6 Q rows were
  added; primary Q/df and Table S6 intercept values are transcribed explicitly.
- Cochran's Q provenance is now explicit: the primary Q/df/p triple is transcribed
  from `egger_wm_results.csv`; the two Table S6 Q/df/p triples are transcribed
  from the standard cross-design output. All three are checked with the
  chi-square survival function. The response
  letter distinguishes the editor's approximate 0.606, the unrounded recalculation
  0.6067 and the verification record's three-decimal 0.607.
- The public verification script was run in the repository layout: it reproduced the
  record and reconciliation CSV in root-level `reproduced_outputs/` and did not create
  a root-level `analytical_outputs/` directory. It now also independently reconstructs
  the corrected 27-variant MVMR by weighted least squares.
- Figure 3 axis wording in the delivered TIFF and `make_figures.py` now both describe
  SNP ratio estimates and precision on the log-odds scale. No plotted value changed.
  The abstract labels the mediation interval exploratory and approximate, and the
  Discussion limits the cross-exposure null to weakening a strong, transportable
  causal interpretation rather than making replication a condition for causation.
- Methods now distinguishes Wald effect-estimate tests from chi-square Q tests and
  the empirical MR-PRESSO test. Unsupported candidate-gene annotation, bias-direction
  and full-estimator claims were removed or corrected.
- The legacy mediation script is labelled as provenance rather than a current
  reproduction entry point; portable input paths and exact figure filenames were fixed.
- The earlier MVMR values (34 shared instruments; OR 1.549 and 1.015) were withdrawn
  because the successful archived run used UKB anxiety/panic (`ukb-b-17243`), not
  GP-ANXD. The intended GP-ANXD/PGC-MDD analysis was re-run with TwoSampleMR 0.7.8:
  27 complete shared instruments; GP-ANXD OR 1.293 (0.962–1.737), p = 0.088;
  PGC-MDD OR 0.993 (0.946–1.043), p = 0.778. The   27-variant input, script, successful run log and R session are supplied. The public
  root-level `results/03_MVMR_results_summary.csv` is replaced with the corrected
  result, byte-identical to the verification copy; the old root-level MVMR script is
  retained only as a labelled historical source.
- The former cross-design random-effects IVW used custom ratio reweighting, the
  weighted median did not use the stated second-order ratio weights, and MR-Egger
  lacked exposure-increasing orientation and used non-standard weights. Standard
  re-fits from 40 harmonised variants per FinnGen outcome now give multiplicative
  random-effects ORs 5.762 (1.806–18.389), p = 0.00310 for cervicalgia and
  1.886 (1.083–3.281), p = 0.0248 for shoulder lesions; weighted-median ORs
  3.362 (0.938–12.053), p = 0.0627 and 1.818 (1.010–3.274), p = 0.0462;
  and MR-Egger slope ORs 20.209 (0.021–19,490.355), p = 0.391 and
  0.0698 (0.00315–1.545), p = 0.0921. The cervicalgia intercept is −0.00844
  (p = 0.716); the shoulder intercept is 0.02218 (p = 0.0342), suggesting possible
  directional pleiotropy. Fixed-effect IVW and Q are unchanged. The 80-row
  harmonised input, corrected Python script, full output, run log and Python
  session are supplied; root-level cross-design code and results are replaced
  with the current versions.

The primary IVW estimate, 40-instrument primary set, plotted estimates,
mediation result and study conclusions are unchanged from v1.0.16. The corrected
MVMR and standard cross-design secondary estimates replace their superseded
counterparts in v1.0.17. Figure 2 has a layout-only margin correction. Creators
remain Anonymous.

## 2026-12-09 — v1.0.16 external-review wording alignment

External read-only review of the submitted package found no new statistical
result but identified wording and reporting inconsistencies. This release
corrects them without changing any estimate, instrument set, figure or
conclusion.

- The Statistical Verification Record was regenerated from its frozen template.
  Cochran's Q statistics and MR-Egger intercepts carrying a reported p value are
  enumerated as rows in Section 2.1; reverse-MR power inputs remain documented
  in notes and archived outputs. Section 2.1 has 41 rows, six of which are
  standard re-fits (four MR-Egger and two weighted-median rows) at that release;
  v1.0.17 completes field-level coverage to 45 rows in Section 2.1 and 56 overall.
- The two non-standard MR-Egger slope rows are no longer reported in Table S6
  and are marked withdrawn in the Verification Record; the null intercepts are
  retained. The weighted-median sentence now states concordance with IVW only.
- The reverse-MR conclusion now says the null result was obtained under an
  approximate power calculation and that larger reverse effects are unlikely
  while smaller ones are not excluded. The earlier no-information qualifier was
  removed throughout the current wording.
- Methods now state second-order ratio weights and two-sided Wald z tests. The
  Table S2/Table S3 mapping and the response-letter scope note were corrected.
- README, RELEASE_NOTES, the response letter, the manuscript, the supplementary
  materials and the verification files were updated for that release. A subsequent
  review identified residual historical-version, archived-output-count and
  path-description inconsistencies; these are corrected in v1.0.17.

No primary estimate, instrument set, figure, mediation result or conclusion
changed from v1.0.15. Creators remain Anonymous.

## 2026-12-08 — Standard re-fit of MR-Egger and weighted median; documentation alignment

External review of the submitted package identified that the archived MR-Egger
and weighted-median values for the 40-instrument primary analysis came from a
verification script using a non-standard implementation: weights |bx|/SE(outcome)²
instead of 1/SE(outcome)², a slope standard error without residual-variance
scaling, and no orientation of instruments to the exposure-increasing allele.
The primary analysis was therefore re-fitted with the standard TwoSampleMR
estimators after orienting all coefficients to the exposure-increasing allele
(16 of 40 sign-flipped). Script: `code/egger_wm_recompute.R`; output:
`egger_wm_results.csv`, reproducible with TwoSampleMR 0.7.8.

- MR-Egger slope OR **1.439 (95% CI 0.775–2.671), p = 0.249** (was 1.249, 0.356–4.384, 0.729)
- MR-Egger intercept **−0.00096 (se 0.00211), p = 0.649** (was −0.00001, 0.979)
- Weighted median OR **1.181 (95% CI 1.014–1.376), p = 0.033** (was 1.185, no interval/p)

The older values remain in `verify_estimates.log` as historical outputs and are
not reported as results. IVW (OR 1.249, 95% CI 1.126–1.385, p = 2.53 × 10⁻⁵),
Cochran's Q (45.5, df = 39, p = 0.220), the instrument set and the direction of
all conclusions are unchanged; the two-sided Wald basis is used for effect-estimate
p values and intervals, while Q and MR-PRESSO retain their chi-square and empirical
tests, respectively.
Figure 2 was redrawn from the oriented coefficients so its lines match the
re-fitted estimators. Table 1, Table S1, the abstract, Results, Figure 2/3
legends, HARMONISATION.md and the Verification Record were updated in step.
The MR-Egger slope p values in Tables S4 and S5 were placed on the two-sided Wald
basis from archived b/se without re-fitting those estimators. Table S2 reports
MR-Egger point estimates and intercept p values but no slope CI/p pair requiring the
five-row reconciliation; Table S3 contains no MR-Egger rows.

Documentation alignment: three files (`MEDIATION_WITHDRAWAL.md`,
`INSTRUMENT_LISTS.md` and the covering letter) carried the earlier statement
that the quantitative mediation finding had been removed, while the manuscript
reports the recalculated proportion (28.5%, 95% CI 14.7–58.5%) using the primary
denominator. These statements were reconciled in the 2026-12-07 recalculation
but the three files were not updated at that time; they now consistently describe
the recalculation and the withdrawal of only the unsupported earlier values.

Other checks in this revision: the relaxed-threshold Cochran's Q is now reported
as one consistent set (Q = 210.4, df = 181, p = 0.066) from the archived
heterogeneity report; the reverse-MR power was recomputed with the 25 harmonised
instruments (minimum detectable OR 1.132 at 80% and 1.091 at 50%, essentially
unchanged); a 40-instrument MR-PRESSO result (global test p = 0.2130, no outliers
detected) was generated from the archived SNP-level data and added to the
deposit; and the original reverse-MR script was added to `code/` with its stored
credential removed. No new hypothesis was tested and no primary-analysis estimate, instrument set
or conclusion was changed.

## 2026-11-08 — Reverse-MR minimum detectable OR

The values 3.10 / 2.97 in the manuscript and 3.095 / 2.971 in Table S4 and in `results/04_reverse_MR_power_analysis.csv` did not follow from the archived power calculation. The original run log prints 59.2% power at OR = 1.1 and 98.7% at OR = 1.2, which is incompatible with a minimum detectable OR of 3.095.

Recomputed with the same Brion approximation and the archived parameters (outcome n = 459,560; combined R2 = 0.001152; two-sided alpha = 0.05):

- 80% power: **1.129** (reported as 1.13)
- 50% power: **1.089** (reported as 1.09)

`code/04_reverse_MR_power_calculation.R` now uses those fixed parameters, reproduces the archived power curve exactly, and regenerates both result files without a live API call. The earlier placeholder version (12 SNPs, R2 = 0.008) has been replaced. The manuscript's interpretation of the null reverse result was revised accordingly. A separate correction to the primary-analysis figures was made on 2026-11-18 and is recorded below.

## 2026-11-18 — Primary-analysis figures

During the current revision the primary-analysis figures in the manuscript were checked against the archived analytical output `results/verify_estimates.log`, which reports 40 genome-wide significant (p < 5 × 10⁻⁸), non-ambiguous instruments. The corresponding archived verification-log values at that stage were (the
MR-Egger and weighted-median values were superseded by the 2026-12-08 standard
re-fit; IVW and Q are unchanged):

- IVW OR = 1.249 (95% CI 1.126–1.385), p = 2.53 × 10⁻⁵
- Weighted median OR = 1.185
- MR-Egger OR = 1.249 (95% CI 0.356–4.384), p = 0.729; intercept p = 0.979
- Cochran's Q = 45.5 (df = 39), p = 0.220

The manuscript, Table 1, Table S1 and the legends of Figures 2 and S1 now use this 40-instrument set. Earlier figures based on a 41-instrument set (IVW OR = 1.232) are withdrawn. That earlier analysis is archived in `original_outputs/01_严格阈值对比分析报告.md` and reported in `submitted_version_full_text.txt`; the instrument set included an ambiguous palindromic variant subsequently excluded during harmonisation. The current 40-instrument output is `results/verify_estimates.log`. The relaxed-threshold sensitivity analysis (182 instruments, IVW OR = 1.190) is unchanged. The reverse-MR minimum detectable odds ratios (1.129 at 80% power and 1.089 at 50% power) are a separate quantity and are not affected by this correction.

## 2026-12-07 — Mediation proportion recalculated with the primary-analysis denominator

The insomnia mediation proportion was recalculated in response to the editorial request for a methodologically justified denominator and a reproducible interval. The legacy denominator log(1.18) was replaced by the primary-analysis total effect OR 1.249 (95% CI 1.126–1.385; 40 genome-wide significant instruments, `verify_estimates.log`). Using the archived step coefficients (`06_ANXD_to_Insomnia_MR.csv`, `06_Insomnia_to_CNSP_MR.csv`) the point estimate is 28.5%; a parametric bootstrap (200,000 draws, seed 20261207) that resamples both steps and the total effect gives a 95% interval of 14.7–58.5% (16.5–40.9% with the denominator fixed). The script `code/71_mediation_bootstrap.py`, its output `original_outputs/mediation_bootstrap_result.txt` and `MEDIATION_REPRODUCTION.md` are supplied. The fabricated interval 15.2–61.4% and the legacy 1.18-based estimate 38.3% remain withdrawn. No primary-analysis estimate, instrument set, figure or code was changed.

## 2026-12-04 — Statistical verification and reporting corrections (sixth submission)

Every estimate reported in the manuscript, Tables 1-3 and Tables S1-S7 was checked
against the deposited outputs. The full record is `verification/STATISTICAL_VERIFICATION_RECORD.md`;
the arithmetic is reproducible with `verification/statistical_verification_script.py`, and
`verification/p_value_reconciliation.csv` maps each archived p value to the value now reported.

1. **Five MR-Egger rows** were labelled `MR Egger (bootstrap)` in the archived result files.
   Their confidence intervals use a two-sided normal approximation (b +/- 1.96 x se) while
   the archived p values came from the bootstrap procedure. Four were placed on the same
   two-sided Wald basis as their intervals: Table S4(a) reverse MR-Egger 0.292 -> 0.603;
   Table S5 FinnGen 0.440 -> 0.876; Table S5 EBI 0.292 -> 0.575; Table S5 UK Biobank
   0.390 -> 0.808. The archived result files are retained unchanged. The fifth row
   (Table S1 relaxed-threshold MR-Egger) was handled differently: rather than only
   reconciling its p, it was re-fitted with the standard WLS estimator from the 182
   archived variants (real_snp_data.csv), reproducing the standard fit in
   real_mr_results.csv. The reported value is OR 1.388 (1.075-1.791), p = 0.0127 (two-sided t, df = 180; v1.0.20 reports 0.0118 on the Wald basis)
   (two-sided t, df = 180), replacing the archived bootstrap slope OR 1.109
   (p = 0.132 as archived / 0.283 Wald); the latter is retained for provenance only.
2. The relaxed-threshold **weighted-mode** row of Table S1 (OR 1.193, 95% CI 0.877-1.622,
   p = 0.263) was removed from the current estimator display. At that stage it was
   incorrectly described as having no supporting output; v1.0.18 identifies its
   historical source as `real_mr_results.csv` and corrects that provenance statement.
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

No new data were collected and no new Mendelian randomisation hypothesis was tested.
The archived-diagnostic reproduction and subsequent standard re-fits, power, MR-PRESSO
and mediation calculations are documented in the dated entries above and below. The primary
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
and is now supplied. The 26-variant estimates are conditional on the archived R2;
for this revision power was also recomputed for the 25 harmonised variants
(R2 = 0.001112626, MDE 1.132/1.091; see the 2026-12-08 entry and Table S4(b)).
All estimates remain approximate. In addition, the power paragraph of
`run_log_04_05_v2.txt`
(3.095 at 80% power, "Null finding is INCONCLUSIVE") is a superseded early
computation that contradicts the same log's power curve; it is not a source for
the reported 1.129 and 1.089. See `verification/REVERSE_MR_POWER_NOTES.md`.

`code/` and `results/` in the deposit are unchanged. Apart from the 7 December 2026 reproduction recorded below, no new analysis was run.


## 2026-12-04 — Reporting corrections (v1.0.10, superseded)

A further read-only audit before the v1.0.10 upload identified three reporting issues,
all corrected for that release:

1. The abstract now qualifies the reverse-MR power statement (the null reverse
   result is described under an approximate power calculation) instead of
   reporting the 80% threshold without qualification.
2. "Recomputed from/with the archived parameters" in the Results and in Table S4(b)
   was replaced by wording that did not state at that time that power had been
   recalculated for the final 25-variant instrument set; v1.0.14 later reported
   that recalculation explicitly (MDE 1.132/1.091).
3. The Statistical Verification Record no longer claims that every reported
   estimate is enumerated as a row: Cochran's Q statistics and the MR-Egger
   intercepts that carry a reported p value are listed as rows in Section 2.1,
   while reverse-MR power inputs are documented in the table notes and in the
   archived outputs named in Section 6.

No numerical result, instrument set, figure, or any file under `code/` or
`results/` changed. At that stage, no new data were collected and no new MR hypothesis was tested; subsequent computations are documented in the dated entries above and below.


## 2026-12-04 — Same-source relaxed-threshold diagnostic (v1.0.11)

(Superseded by v1.0.14: the reported value is now Q = 210.4, df = 181,
p = 0.066; 0.0703 is retained below only as a historical run-log
alternative. See the 2026-12-08 entry and v1.0.14 of the README.)
At the time of v1.0.11 the relaxed-threshold Cochran's Q p reported in the
Results text and Table S1 was changed from 0.066 to 0.0703. The value 0.0703 is printed in
`verification/original_outputs/run_log_02_03_06.txt`, the same archived run that
supplies the relaxed-threshold IVW (OR 1.190), weighted median (OR 1.215) and
MR-Egger intercept (p 0.225). The four relaxed-threshold diagnostics in the
Results text and Table S1 are therefore taken from one run. The alternative
value 0.066 remains in `verification/original_outputs/01_严格阈值对比分析报告.md`
(Q = 210.42) and is retained unchanged as an original output; it is disclosed in
the Statistical Verification Record; that 0.0703 attribution was later
superseded by v1.0.14, which restored 0.066 as the reported value. No numerical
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


## 2026-12-10 — Reverse-MR power basis changed to observed standard error

The reported minimum detectable odds ratios for the reverse analysis were previously
computed with the Brion continuous-outcome approximation exp(z/√(N·R²)), giving 1.129/1.089
(26 variants) and 1.132/1.091 (25 variants). That approximation implies a standard error
of 0.044, about 2.1 times the observed fixed-effect IVW standard error of 0.02105 in
`original_outputs/04_reverse_MR_actual_results.csv`, because it omits the variance of the
binary outcome (K(1−K) ≈ 0.22). The reported basis was therefore changed to the observed
standard error: MDE = exp(z × SE), giving **1.061 at 80% power and 1.042 at 50% power**.
The interpretive sentence now uses the 95% CI (0.984–1.068), which excludes reverse ORs
above about 1.07. The Brion values remain reproducible and are disclosed as conservative
upper bounds in Table S4(b) and `REVERSE_MR_POWER_NOTES.md` §8; they are not reported as
the study's minimum detectable effects. No OR, CI, instrument set, figure or primary
conclusion changes.
