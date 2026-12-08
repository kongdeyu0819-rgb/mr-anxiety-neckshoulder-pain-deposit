# Release notes — alignment with the R3 revised manuscript

Prepared 2026-11-08 for the next archived version (proposed v1.0.6). The published Zenodo record 10.5281/zenodo.22774511 (v1.0.5) still contains the earlier content; this directory is the corrected package to be published.

Changed relative to v1.0.5:

1. Reverse-MR power script and result CSV corrected (see `CORRECTIONS.md`); power curve CSV added.
2. Repository title, description and metadata updated to the revised manuscript title and to the association (not causal) interpretation.
3. Outcome-side FinnGen analyses consistently described as exploratory cross-design analyses, not replication.
4. Author-identifying strings removed from LICENSE; `.zenodo.json` creators set to Anonymous for double-anonymous review.
5. Internal-only files moved out of the public package: the deposit operations guide, the reference-verification QA report and two text-rewriting logs.
6. AI-authoring comments removed from analysis scripts; internal Chinese commentary replaced with neutral English output.

Before publishing, note that Zenodo's GitHub integration may still expose the GitHub account name in the record metadata and archive filename. If double-anonymous review must be preserved, publish this package as a manual deposit with anonymous creators, or keep the DOI out of the anonymised manuscript files.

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


## 2026-12-04 — v1.0.10 (final referenced version)

- Final reporting corrections: the abstract qualifies the reverse-MR power
  statement; "Recomputed" wording was removed from the Results and Table S4(b);
  the Statistical Verification Record states precisely which quantities are
  enumerated as rows and which are documented in notes and archived outputs.
- `CORRECTIONS.md` and `REVERSE_MR_POWER_NOTES.md` updated accordingly; the
  latter now gives the repository-to-package path mapping.
- `verification/STATISTICAL_VERIFICATION_RECORD.md` is byte-identical to the
  accompanying Statistical Verification Record.
- This is the version cited in the separate title page. v1.0.9 was an
  intermediate evidence-only release and is superseded. Files under `code/`
  and `results/` are unchanged. No new analysis was run and no new data were
  collected. Creators remain Anonymous for double-anonymous review.


## 2026-12-04 — v1.0.11 (cited version)

- The relaxed-threshold Cochran's Q p reported in the Results text and Table S1
  was aligned to 0.0703 from `run_log_02_03_06.txt`, the same archived run as
  the relaxed IVW, weighted median and MR-Egger intercept, so those four
  diagnostics are same-source. The alternative archived value 0.066
  (`01_严格阈值对比分析报告.md`, Q = 210.42) is retained unchanged and disclosed.
- `CORRECTIONS.md` and `verification/STATISTICAL_VERIFICATION_RECORD.md` were
  updated accordingly; the verification script was kept byte-consistent with
  the record it produces.
- This is the version cited in the separate title page. v1.0.10 remains the
  final reporting-correction version and is superseded only by this source
  attribution. Files under `code/` and `results/` are unchanged; no new
  analysis was run and no new data were collected. Creators remain Anonymous.


## 2026-12-07 — v1.0.12 (cited version)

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
- This is the version cited in the separate title page. v1.0.11 remains the
  same-source relaxed-threshold version and is superseded only by this
  reproduction. No primary estimate, instrument set, figure, code or result
  table changed; creators remain Anonymous.


## 2026-12-07 — v1.0.13 (cited version)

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
- This is the version cited in the separate title page. v1.0.12 remains the
  reverse-MR R² reproduction version and is superseded only by this mediation
  recalculation. No primary estimate, instrument set, figure or result table
  changed; creators remain Anonymous.


## 2026-12-08 — v1.0.14 (cited version)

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

## 2026-12-08 — v1.0.15 (cited version)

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
  The Statistical Verification Record states 52 rows including four re-fitted
  MR-Egger rows in Section 2.1.
- Creators remain Anonymous.

## 2026-12-09 — v1.0.16 (cited version)

- Documentation-only alignment after external review. No statistical value,
  instrument set, figure, mediation result or conclusion changed from v1.0.15.
- The Statistical Verification Record is regenerated from its frozen template;
  Section 2.1 has 41 rows, six of which are standard re-fits (four MR-Egger and
  two weighted-median rows). Q statistics and MR-Egger intercepts carrying a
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
