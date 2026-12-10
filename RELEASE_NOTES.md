# Release notes — alignment with the R3 revised manuscript

## Current package — v1.0.22

This document records the version history through v1.0.22, the sole current release in this record. Earlier versions are historical and superseded.

## 2026-11-08 — v1.0.6 preparation (superseded)

At that time, this directory was prepared for the next archived version (proposed v1.0.6), and the published Zenodo record 10.5281/zenodo.22774511 (v1.0.5) contained the earlier content.

Changes made relative to v1.0.5 in that preparation:

1. Reverse-MR power script and result CSV corrected (see `CORRECTIONS.md`); power curve CSV added.
2. Repository title, description and metadata updated to the revised manuscript title and to the association (not causal) interpretation.
3. Outcome-side FinnGen analyses consistently described as exploratory cross-design analyses, not replication.
4. Author-identifying strings removed from LICENSE; `.zenodo.json` creators set to Anonymous for double-anonymous review.
5. Internal-only files moved out of the public package: the deposit operations guide, the reference-verification QA report and two text-rewriting logs.
6. AI-authoring comments removed from analysis scripts; internal Chinese commentary replaced with neutral English output.

The Zenodo GitHub-integration record includes the repository account name in the code-repository metadata and archive filename; only the creator field is Anonymous. Repository links and DOIs are confined to the separate title page and submission-system fields, not to blinded manuscript files.

## 2026-11-18 — v1.0.7

- Added `results/verify_estimates.log` and documented the correction of the primary-analysis figures to the archived 40-instrument output (IVW OR = 1.249); see `CORRECTIONS.md`.
- `README.md` now identifies the 182-instrument result tables as the relaxed-threshold sensitivity analysis.

No other scripts, result tables, metadata or figure files were changed.

## 2026-12-04 — v1.0.8

- Added `verification/`: the Statistical Verification Record, the recomputation script,
  the p-value reconciliation table, instrument lists, harmonisation and reverse-MR power
  notes, the mediation withdrawal note, the reverse-MR run log, and grouped copies of the
  result files and scripts used in the line-by-line verification (30 files).
- `CORRECTIONS.md` and `README.md` now record the 2026-12-04 statistical verification and
  reporting corrections; `.zenodo.json` notes the availability of the verification package.
- Files under `code/` and `results/` are unchanged. No new analysis was run and no new
  data were collected. Creators remain Anonymous for double-anonymous review.


## 2026-12-04 — v1.0.9

- Expanded `verification/` with the additional source files named in the
  Statistical Verification Record and the response letter, including the
  Figure 2 plotting script, the BMI/CRP step-specific outputs, the three
  historical outputs and `CORRECTIONS.md`.
- The Statistical Verification Record now covers 52 estimate rows (Tables 1-3,
  S1-S7). `REVERSE_MR_POWER_NOTES.md`, `HARMONISATION.md`, Table S4(b) and the
  response letter were corrected as described in `CORRECTIONS.md`.
- Files under `code/` and `results/` are unchanged. No new analysis was run and
  no new data were collected. Creators remain Anonymous for double-anonymous review.


## 2026-12-04 — v1.0.10 (superseded)

- Final reporting corrections: the abstract qualifies the reverse-MR power
  statement; "Recomputed" wording was removed from the Results and Table S4(b);
  the Statistical Verification Record states precisely which quantities are
  enumerated as rows and which are documented in notes and archived outputs.
- `CORRECTIONS.md` and `REVERSE_MR_POWER_NOTES.md` updated accordingly; the
  latter now gives the repository-to-package path mapping.
- `verification/STATISTICAL_VERIFICATION_RECORD.md` is byte-identical to the
  accompanying Statistical Verification Record.
- This was the version cited in the separate title page at that time and is now superseded. v1.0.9 was an
  intermediate evidence-only release and is superseded. Files under `code/`
  and `results/` are unchanged. No new analysis was run and no new data were
  collected. Creators remain Anonymous for double-anonymous review.


## 2026-12-04 — v1.0.11 (superseded)

- The relaxed-threshold Cochran's Q p reported in the Results text and Table S1
  was aligned to 0.0703 from `run_log_02_03_06.txt`, the same archived run as
  the relaxed IVW, weighted median and MR-Egger intercept, so those four
  diagnostics are same-source. The alternative archived value 0.066
  (`01_严格阈值对比分析报告.md`, Q = 210.42) is retained unchanged and disclosed.
- `CORRECTIONS.md` and `verification/STATISTICAL_VERIFICATION_RECORD.md` were
  updated accordingly; the verification script was kept byte-consistent with
  the record it produces.
- This was the version cited in the separate title page at that time and is now superseded. At that time, v1.0.10 was the
  final reporting-correction version and was superseded only by this source
  attribution. Files under `code/` and `results/` are unchanged; no new
  analysis was run and no new data were collected. Creators remain Anonymous.


## 2026-12-07 — v1.0.12 (superseded)

- The archived reverse-MR combined R² was reproduced by re-running
  `run_04_reverse_MR_power.R` with a fresh OpenGWAS token: 26 instruments,
  R² = 0.001152382 (rounding to the archived 0.001152), F 21.4/19.5, and all
  archived power quantities unchanged.
- The previously missing per-variant file
  `verification/original_outputs/04_CNSP_instruments_R2_Fstat.csv` is now
  supplied; rs4973076 contributes 3.9756 × 10⁻⁵ (3.45%), and the 25-variant
  total is 0.001112626. The "effectively unchanged" assertion stays withdrawn.
- `CORRECTIONS.md`, `REVERSE_MR_POWER_NOTES.md` (new §7), Table S4(b), the
  response letter, the cover letter and the main manuscript were updated; the
  scope statements now say no new hypothesis was tested and the only added
  computation is the reproduction. The v1.0.8 "cannot be reproduced" note is
  superseded. No saved R session existed.
- This was the version cited in the separate title page at that time and is now superseded. At that time, v1.0.11 was the
  same-source relaxed-threshold version and was superseded only by this
  reproduction. No primary estimate, instrument set, figure, code or result
  table changed; creators remain Anonymous.


## 2026-12-07 — v1.0.13 (superseded)

- The insomnia mediation proportion was recalculated with the primary-analysis
  total effect OR 1.249 (95% CI 1.126–1.385) as denominator: point estimate
  28.5%, parametric-bootstrap 95% CI 14.7–58.5% (16.5–40.9% with the denominator
  fixed), 200,000 draws, seed 20261207.
- New files: `verification/code/71_mediation_bootstrap.py`,
  `verification/original_outputs/mediation_bootstrap_result.txt`, and
  `verification/MEDIATION_REPRODUCTION.md`. The script regenerates the reported
  values from deposited inputs only.
- The abstract, Methods, Results, Discussion, Table S7, the response letter and
  the statistical verification record were updated to the recalculated result.
  The fabricated bootstrap interval and the legacy 1.18-based estimate remain
  withdrawn.
- This was the version cited in the separate title page at that time and is now superseded. At that time, v1.0.12 was the
  reverse-MR R² reproduction version and was superseded only by this mediation
  recalculation. No primary estimate, instrument set, figure or result table
  changed; creators remain Anonymous.


## 2026-12-08 — v1.0.14 (superseded)

- Primary-analysis MR-Egger and weighted median re-fitted with the standard
  TwoSampleMR estimators after orienting instruments to the exposure-increasing
  allele (16 of 40 sign-flipped): MR-Egger slope OR 1.439 (0.775-2.671),
  p = 0.249, intercept -0.00096 (se 0.00211), p = 0.649; weighted median OR
  1.181 (1.014-1.376), p = 0.033 (bootstrap 10,000 draws, seed 20261204). Old
  values remain in verify_estimates.log as historical outputs only.
- New files: `verification/code/egger_wm_recompute.R`,
  `verification/original_outputs/egger_wm_results.csv`,
  `verification/original_outputs/egger_wm_recompute_results.txt`,
  `verification/code/mr_presso_40.R`,
  `verification/original_outputs/mr_presso_40_result.txt`,
  `verification/code/run_04_reverse_MR_power.R` (de-identified), and
  `verification/verification_record_template.md`.
- Reporting corrections: relaxed-threshold Cochran's Q reported as one set
  (210.4, df 181, p 0.066); reverse-MR power recomputed for 25 variants
  (1.132/1.091); 40-SNP MR-PRESSO global p = 0.2130 with no outliers.
- The verification script regenerates the delivered record from a frozen
  template; three stopgap disclosure statements were removed after the script
  was made genuinely reproducible. No primary estimate, instrument set,
  mediation result, figure or conclusion changed; creators remain Anonymous.

## 2026-12-08 — v1.0.15 (superseded)

- Documentation-consistency release; no statistical value, instrument set,
  figure or conclusion changed. The current wording was made identical across
  the manuscript, response letter, verification record and this deposit.
- All references to the reproduction script now use `code/egger_wm_recompute.R`
  (here `verification/code/egger_wm_recompute.R`); the former `_work/experiment/`
  path is removed. The reverse-MR power notes now state that power was also
  recomputed for the 25 harmonised variants (MDE 1.132/1.091).
- Instrument-set wording is uniform: step 1 uses 182 relaxed-threshold GP-ANXD
  instruments, step 2 uses 39 insomnia-specific instruments (only step 2 is
  mediator-specific), and the total effect uses 40 strict-threshold instruments;
  the step-1/denominator threshold mismatch is a stated limitation.
- Analysis scripts no longer contain absolute local paths: `make_figures.py`,
  `mr_presso_40.R`, `07_cross_design_FinnGen_outcome.py` and
  `statistical_verification_script.py` resolve inputs relative to the script or
  via an environment variable, and were re-run to confirm byte-identical or
  numerically identical outputs.
- README.md now carries the current reported values and flags the 0.0703
  relaxed-threshold Q alternative as historical (the reported value is 0.066).
  At that time, the Statistical Verification Record stated 52 rows including four
  re-fitted MR-Egger rows in Section 2.1; v1.0.16 corrected this to six standard
  re-fits (four MR-Egger and two weighted-median rows).
- Creators remain Anonymous.

## 2026-12-09 — v1.0.16 (superseded)

- Documentation-only alignment after external review. No statistical value,
  instrument set, figure, mediation result or conclusion changed from v1.0.15.
- The Statistical Verification Record is regenerated from its frozen template;
  Section 2.1 had 41 rows at that release, six of which were standard re-fits
  (four MR-Egger and two weighted-median rows); v1.0.17 expands coverage to 45
  Section 2.1 rows and 56 overall. Q statistics and MR-Egger intercepts carrying a
  reported p value are enumerated as rows; reverse-MR power inputs remain in
  notes and archived outputs.
- Table S6 no longer reports the two non-standard MR-Egger slope rows; they are
  marked withdrawn in the Verification Record. The null MR-Egger intercepts are
  retained. The weighted-median wording states concordance with IVW only.
- The reverse-MR conclusion now says the null result was obtained under an
  approximate power calculation, weighing against larger reverse effects but
  not excluding smaller ones.
- Methods wording now states second-order ratio weights and two-sided Wald z
  tests; Table S2/Table S3 mapping and response-letter scope note were aligned.
- Creators remain Anonymous.

## 2026-12-09 — v1.0.17 (superseded)

- Documentation and reproduction-path corrections after a read-only review of
  v1.0.16, plus correction of the MVMR and standard re-fitting of the
  cross-design secondary estimators after final source-to-output checks.
- Historical entries above now use past tense and superseded labels. The
  Statistical Verification Record disclosed four archived relaxed-threshold
  outputs at that stage and the differing weighted-median and MR-Egger values in
  `01_严格阈值对比分析报告.md`; v1.0.18 adds the fifth historical output
  `real_mr_results.csv` and corrects the weighted-mode provenance.
- Egger/weighted-median outputs now write to `original_outputs/`; the MR-PRESSO
  output filename, HARMONISATION paths and figure-script output comment now match
  the archived files.
- Response/cover-letter metadata wording was limited to author-identifying Word
  properties. The deposit creator field remains Anonymous; the GitHub-integration
  code-repository field and archive filename contain the repository account name.
- Field-level verification now covers 56 rows (45 + 5 + 6), with the PGC-MDD
  Egger/intercept and Table S6 Q rows added and all Q/df and intercept fields
  transcribed. Methods and scope statements distinguish Wald, chi-square and
  empirical tests and enumerate the actual computations.
- Cochran's Q sources are explicit: primary Q/df/p comes from
  `egger_wm_results.csv`; both Table S6 Q/df/p triples come from the standard
  cross-design output and are checked with the chi-square survival function. The response letter preserves the
  editor's approximate 0.606, the unrounded 0.6067 and the record's rounded 0.607 as
  distinct quantities rather than forcing them to one string.
- The public verification script was run in the repository layout and reproduced its
  record and reconciliation CSV in root-level `reproduced_outputs/`, without creating
  a root-level `analytical_outputs/` directory. It also independently reconstructs the
  corrected 27-variant MVMR by weighted least squares.
- Figure 3 axis labels now agree between the delivered TIFF and `make_figures.py`:
  SNP ratio estimates and precision on the log-odds scale; no plotted value changed.
  The abstract identifies the mediation result and interval as exploratory and
  approximate, and the Discussion now limits the cross-exposure null to weakening a
  strong, transportable causal interpretation.
- The legacy mediation script is labelled as provenance; the strict-threshold input
  path is portable, and figure outputs use the exact submission filenames.
- The earlier MVMR summary used UKB anxiety/panic (`ukb-b-17243`), not GP-ANXD;
  its 34-instrument count and ORs 1.549/1.015 are withdrawn. The intended
  GP-ANXD/PGC-MDD MVMR was re-run with TwoSampleMR 0.7.8 and 27 shared instruments:
  GP-ANXD OR 1.293 (0.962–1.737), p = 0.088; PGC-MDD OR 0.993 (0.946–1.043),
  p = 0.778. New verification files carry the variant-level input, standard script,
  successful run log and R session. The root-level
  `results/03_MVMR_results_summary.csv` is replaced by the corrected result and is
  byte-identical to the verification copy; the historical root-level MVMR script is
  retained only as a labelled historical source.
- The former cross-design random-effects IVW used custom ratio reweighting, the
  weighted median did not use the stated second-order ratio weights, and MR-Egger
  lacked exposure-increasing orientation and used non-standard weights. Standard
  re-fits from 40 harmonised variants per outcome now report multiplicative
  random-effects ORs 5.762 (1.806–18.389), p = 0.00310 and 1.886 (1.083–3.281),
  p = 0.0248; weighted-median ORs 3.362 (0.938–12.053), p = 0.0627 and
  1.818 (1.010–3.274), p = 0.0462; and MR-Egger slope ORs 20.209
  (0.021–19,490.355), p = 0.391 and 0.0698 (0.00315–1.545), p = 0.0921.
  The shoulder intercept is 0.02218 (p = 0.0342), suggesting possible directional
  pleiotropy; the cervicalgia intercept is −0.00844 (p = 0.716). Fixed-effect IVW
  and Q are unchanged. The 80-row input, corrected Python script, complete output,
  fixed-seed run log and Python session are added, and root-level cross-design code
  and results are replaced by their current versions.
- The primary IVW, 40-instrument set, plotted estimates, mediation result and study
  conclusions are unchanged. Figure 2 has a layout-only margin correction.

## 2026-12-09 — v1.0.18 (superseded by v1.0.19)

- Corrects the weighted-mode provenance: `real_mr_results.csv` contains the
  historical 182-instrument row corresponding to OR 1.193 (0.877–1.622),
  p = 0.263. The earlier no-archived-source statement is withdrawn. The CSV is
  added under `verification/original_outputs/` as historical/provenance; it is
  not restored to the current Table S1 estimator display.
- The Response Letter and Statistical Verification Record now disclose five
  archived relaxed-threshold outputs and tabulate their differing IVW,
  weighted-median, MR-Egger and weighted-mode fields and current-use status.
  Current Table S1 continues to use `02_GPANXD_to_CNSP_MR_results.csv` for its
  selected effect estimates.
- Synchronizes root `code/01_strict_threshold_comparison.R` with the corrected
  verification copy. Marks root `02_phenotype_comparison_PGC.R` and
  `05_FinnGen_validation.R` as historical/provenance in both file headers and
  README, with direct pointers to the actual archived result CSVs. Corrects the
  root legacy mediation script's pointer to
  `verification/code/71_mediation_bootstrap.py`.
- Clarifies that the mediation covariance is unknown and may be non-zero, rather
  than certainly non-zero. The accompanying Table S2 text separately identifies
  the GP-ANXD relaxed-threshold 182 and PGC-MDD genome-wide 32 instrument sets.
- No numerical result, instrument set, figure, statistical output or study
  conclusion changes. Creators remain Anonymous.


## 2026-12-09 — v1.0.19 — reported relaxed-threshold MR-Egger value and reporting alignment (superseded by v1.0.20)

A source-to-output check of v1.0.18 found that the relaxed-threshold MR-Egger
slope had been presented only as a disclosed archived bootstrap value (OR 1.109;
p = 0.132 archived / 0.283 Wald), while the standard estimator described in
Methods could be reproduced from the deposited variant-level data. This release
adopts that standard re-fit as the reported value and aligns the accompanying
statements; the primary analysis is unchanged.

- The 182-instrument relaxed-threshold MR-Egger slope is now the standard
  inverse-variance-weighted least-squares re-fit from `real_snp_data.csv`,
  oriented to the exposure-increasing allele: b = 0.327750624226038,
  SE = 0.130235352398683, OR 1.388 (95% CI 1.075–1.791), p = 0.0127
  (two-sided t, df = 180), reproducing row 3 of `real_mr_results.csv`. The
  archived bootstrap slope (OR 1.109; p = 0.132 / 0.283) and intercept p = 0.225
  are retained for provenance only.
- The five reported MR-Egger p values are described as four two-sided Wald
  tests plus one standard WLS re-fit: S1 relaxed = 0.0127 (standard re-fit);
  S4 = 0.603, S5 FinnGen = 0.876, S5 EBI = 0.575, S5 UKB = 0.808 unchanged.
- Reporting statements were aligned across the manuscript, supplementary tables,
  response letter and Verification Record: all IVW estimates labelled
  fixed-effect; re-fit count as three estimators x two tables = six rows from
  three actual primary fits; corrected 27-variant MVMR instrument strength
  reported from the deposited input (median F 18.9 GP-ANXD, 33.3 PGC-MDD;
  conditional F not computed, stated as a limitation); withdrawn-row wording
  "source-verified but not retained"; reverse-MR R² wording remains limited.
- Abstract, Discussion and Conclusions restrict inference to the fixed-effect
  IVW direction plus possible shoulder directional pleiotropy; exploratory and
  approximate qualifications retained.

No primary IVW estimate, instrument set, figure, mediation result or study
conclusion changes. Creators remain Anonymous.

## 2026-12-09 — v1.0.20 — single p basis and restored disclosure of archived differences (current)

A further source-to-output check of v1.0.19 found that the archived p column in the
statistical verification record had been overwritten with the reported p, so the
record no longer distinguished the t-based value printed in `real_mr_results.csv`
(0.0127) from the Wald-z value reported in the manuscript (0.0118). This release
restores that distinction and states the change of basis; it changes no OR, CI or
primary estimate.

- The relaxed-threshold MR-Egger row now records p as archived = 0.0127 (two-sided
  t, df = 180, the value printed in `real_mr_results.csv`) and p now reported =
  0.0118 (two-sided Wald z on the same b/se basis as the interval). Both values
  appear in `p_value_reconciliation.csv`; Methods declares the Wald basis.
- Section 5 of the Verification Record again lists the differing values in the
  five archived outputs and why they differ, so each claim that the differences
  are disclosed is matched by the disclosure itself.
- The outcome-side Discussion sentence was corrected so its subject is the
  primary positive association, which was not quantitatively replicated in the
  null exposure-side data; the outcome-side results remain exploratory only.
- The MR-Egger intercept is consistently 0.223 (two-sided Wald z from the
  standard fit); the archived 0.225 bootstrap value and the mis-keyed 0.285 are
  no longer presented as reported values. The same-day correction entries are
  labelled by version so only one current reported value is stated.
- The primary Table 1 IVW row is labelled `IVW (fixed effects)` in Table 1 and
  the Verification Record. The caption still identifies the analysis as
  primary; the row label now matches Methods, Results, Table S1 and the
  archived estimator name. No numerical result changes.
- A runnable `verification/code/82_relaxed_egger.R` and its printed output
  (`verification/original_outputs/82_relaxed_egger_results.txt`) now regenerate
  the archived 1.388 slope (b = 0.327750624226038, SE = 0.130235352398683) and
  intercept p = 0.223 from `real_snp_data.csv`, giving the reproducibility claim
  made since v1.0.19 a runnable entry point. Section 5 now states that the
  archived non-standard outputs do not share a single cause: 1.109/1.105 are two
  bootstrap runs and 1.193 is an unoriented, unscaled fit whose intercept uses a
  different standard-error basis; none is reported.

No primary IVW estimate (OR 1.249, 95% CI 1.126-1.385, p = 2.53 x 10^-5),
40-instrument set, figure, mediation result or study conclusion changes.
Creators remain Anonymous.

## 2026-12-10 — v1.0.21 — reverse-MR power on observed standard error (superseded by v1.0.22)

The reported minimum detectable odds ratios for the reverse analysis are now derived
from the observed fixed-effect IVW standard error (SE = 0.021): 1.061 at 80% power and
1.042 at 50%, using MDE = exp(z x SE). The Brion continuous-outcome approximation had
implied SE = 0.044, about 2.1 times the observed SE, because it omits the variance of
the binary outcome (K(1-K) = 0.22); its values (1.129/1.089 for 26 variants and
1.132/1.091 for 25 variants) are retained as disclosed conservative upper bounds and
are no longer the reported power basis. The interpretive sentence uses the 95% CI
(0.984-1.068), which excludes reverse ORs above about 1.07. `REVERSE_MR_POWER_NOTES.md`
section 8 and `CORRECTIONS.md` record the derivation; the power script and archived CSV
carry the observed-SE columns. The Table S2 PGC-MDD MR-Egger row is labelled bootstrap
and the abstract qualifier approximate is restored. The combined R2, the 3.45%
contribution of rs4973076 and the superseded run-log paragraph are unchanged. No
primary IVW estimate (OR 1.249, 95% CI 1.126-1.385, p = 2.53 x 10^-5), 40-instrument
set, figure, mediation result or study conclusion changes. Creators remain Anonymous.

## 2026-12-10 — v1.0.22 — presentation-only archive correction (current)

The 2026-12-10 entry describing the reverse-MR power-basis change in `CORRECTIONS.md`
was appended at the end of the file even though the record is ordered newest-first;
it is now placed at the top. The standard-error notation in the archived
`STATISTICAL_VERIFICATION_RECORD.md` and its generation template was changed from
`|bx|/se.outcome^2` to `abs(bx)/se.outcome^2` to match the revised word copy, removing
a pipe character that could be read as a markdown table delimiter. These are
presentation changes only: no OR, CI, p value, instrument set, figure, mediation
result, reverse-MR power basis or study conclusion changes. Creators remain Anonymous.
