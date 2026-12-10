# Analysis Code and Derived Results: Anxiety-Related Primary-Care Consultation and Chronic Neck-Shoulder Pain

Analysis code and derived results for:

> Is Genetic Liability to Anxiety-Related Primary-Care Consultation Associated with Chronic Neck-Shoulder Pain? A Two-Sample Mendelian Randomization Study with Implications for Physiotherapy Assessment

## Contents

```
code/     Analysis scripts (R and Python)
results/  Derived result tables (CSV) produced by these scripts
```

## Data sources

No individual-level data were used. All input data are publicly available GWAS summary statistics:

| Dataset | ID | Source |
|---|---|---|
| GP-ANXD (exposure, primary) | ukb-b-6991 | IEU OpenGWAS |
| Chronic neck-shoulder pain (outcome) | ukb-b-16118 | IEU OpenGWAS |
| PGC Major Depressive Disorder | ieu-a-1187 | IEU OpenGWAS |
| FinnGen anxiety disorders | finn-b-KRA_PSY_ANXIETY | IEU OpenGWAS |
| EBI anxiety/panic | ebi-a-GCST90038651 | IEU OpenGWAS |
| UKB anxiety/panic (self-reported) | ukb-b-17243 | IEU OpenGWAS |
| Insomnia | ukb-b-3957 | IEU OpenGWAS |
| C-reactive protein | ieu-b-35 | IEU OpenGWAS |
| Body mass index | ieu-a-2 | IEU OpenGWAS |
| FinnGen R12 cervicalgia (M54.2) | M13_CERVICALGIA | FinnGen public release |
| FinnGen R12 shoulder lesions (M75) | M13_SHOULDER | FinnGen public release |

The full FinnGen R12 summary-statistic files (approx. 800 MB each) are not redistributed here; download them from the FinnGen public release page (https://www.finngen.fi/en/researchers/clinical-endpoints) and place them in a local directory before running `code/07_cross_design_FinnGen_outcome.py`.

## Software

- R 4.6.0 with TwoSampleMR 0.7.8, MendelianRandomization, MRPRESSO, ieugwasr (see `code/install_packages_R460.R`)
- Python 3.13 (standard library only for the cross-design script)

## Analysis pipeline

| Script | Analysis |
|---|---|
| `code/01_strict_threshold_comparison.R` | Primary genome-wide (p < 5e-8) vs relaxed-threshold (p < 1e-5) comparison |
| `code/02_phenotype_comparison_PGC.R` | Historical/provenance phenotype-comparison source, not the current Table S2 generator; current Table S2 values are traced to `verification/original_outputs/02_GPANXD_to_CNSP_MR_results.csv`, `02_MDD_to_CNSP_MR_results.csv` and `02_phenotype_comparison_summary.csv` |
| `code/03_MVMR_anxiety_depression.R` | Historical multivariable MR source |
| `verification/code/03_MVMR_GPANXD_MDD_recompute.R` | Corrected GP-ANXD/PGC-MDD multivariable MR with 27 shared instruments |
| `code/04_reverse_MR_power_calculation.R` | Reverse MR and formal power calculation |
| `code/05_FinnGen_validation.R` | Historical/provenance FinnGen anxiety/depression source, not the current three-exposure Table S5 generator; current exposure-side values are traced to `verification/original_outputs/05_FinnGen_anxiety_to_CNSP.csv`, `05_EBI_anxiety_to_CNSP.csv` and `05_UKB_anxiety_to_CNSP.csv` |
| `code/06_mediation_MR_analysis.R` | Legacy two-step mediation script retained for provenance; not the generator of the deposited `06_*` outputs |
| `code/07_cross_design_FinnGen_outcome.py` | Exploratory outcome-side cross-design analysis into FinnGen R12 cervicalgia and shoulder lesions; standard fixed- and multiplicative-random-effects IVW, second-order weighted median, exposure-oriented MR-Egger and Q |

## Results files

`results/` contains the derived tables corresponding to the manuscript and its supplementary materials (Tables S1-S7 and the cross-design results). Column definitions follow the TwoSampleMR output conventions; `07_cross_design_FinnGen_outcome_results.csv` is produced by the Python script.

## Citation

If you use this code or the derived results, please cite the associated manuscript. The repository is archived on Zenodo under concept DOI 10.5281/zenodo.22764938, which resolves to the latest version; the manuscript cites the version DOI current at submission. See CORRECTIONS.md and RELEASE_NOTES.md for the changes included in this alignment.

## License

This repository is released under the MIT License (see `LICENSE`).


## Correspondence with the revised manuscript

This deposit matches the minor-revision manuscript (Manuscript ID 3082992). The
revised manuscript reports an association, not a causal relationship; the
FinnGen outcome-side analyses are labelled exploratory outcome-side evidence
and are not described as replication (see `RELEASE_NOTES.md`). The shoulder
analysis additionally suggests possible directional pleiotropy.

The reverse-MR power calculation was corrected on 2026-11-08. Running
`Rscript code/04_reverse_MR_power_calculation.R` reproduces
`results/04_reverse_MR_power_analysis.csv` (minimum detectable OR 1.129 at 80%
power and 1.089 at 50% power) and `results/04_reverse_MR_power_curve.csv`
without any network access or credentials.

The primary analysis uses 40 genome-wide significant, non-ambiguous instruments;
`results/verify_estimates.log` records IVW OR = 1.249 (95% CI 1.126–1.385,
p = 2.53 × 10⁻⁵) and Cochran's Q = 45.5 (df = 39, p = 0.220); these are unchanged.
The current weighted median (OR 1.181, 1.014–1.376, p 0.033) and MR-Egger
(slope OR 1.439, 0.775–2.671, p 0.249; intercept −0.00096, p 0.649) are the
standard re-fit of 2026-12-08 in `verification/original_outputs/egger_wm_results.csv`;
the earlier point estimates (weighted median 1.185; slope 1.249, p 0.729;
intercept p 0.979) remain in `verify_estimates.log` as historical outputs only.
The CSV result
tables for the 182-instrument analysis correspond to the relaxed-threshold
sensitivity analysis (IVW OR = 1.190). See `CORRECTIONS.md` for the 2026-11-18
correction of the primary-analysis figures.

## Verification materials (added 2026-12-04, v1.0.8)

`verification/` holds the analytical-output package supplied for editorial
verification with the sixth submission. It contains:

- `STATISTICAL_VERIFICATION_RECORD.md` — line-by-line verification of 56 verification
  rows against their archived source;
- `statistical_verification_script.py` and `p_value_reconciliation.csv` — the arithmetic
  used for the verification and the archived-to-reported p-value mapping;
- `INSTRUMENT_LISTS.md`, `HARMONISATION.md`, `REVERSE_MR_POWER_NOTES.md` and
  `MEDIATION_WITHDRAWAL.md` — instrument counts, allele-harmonisation procedure,
  reverse-MR power derivation and the provenance of the withdrawn mediation quantities;
- `original_outputs/` — the original result files, the reverse-MR run log, the
  verification log and the strict-threshold verification script used in the checks;
  `real_mr_results.csv` is explicitly retained as a fifth historical/provenance
  relaxed-threshold output, not as the selected current Table S1 source;
- `code/` — copies of the analysis scripts referred to in those notes.

Most files under `verification/original_outputs/` and `verification/code/` are copies of
the corresponding files under `results/` and `code/`, grouped so that the verification
chain can be followed in one directory. The corrected MVMR script, its 27-variant input,
harmonised exposure data, successful run log and R session are additional current files
specific to `verification/`; the historical root-level MVMR script is not their generator.
The current cross-design evidence chain additionally includes the 80-row harmonised
variant-level input, complete standard output, fixed-seed run log and Python session.
See `CORRECTIONS.md` for the 2026-12-04 reporting corrections and subsequent dated changes.


## v1.0.9 — additional source files (added 2026-12-04)

`verification/` was expanded after a further read-only audit before upload. It
now also contains `CORRECTIONS.md`, `code/make_figures.py` (the script that draws
the three Figure 2 regression lines), the BMI and CRP step-specific mediation
outputs, and the three historical outputs cited as sources in the Statistical
Verification Record (`run_log_02_03_06.txt`, `01_严格阈值对比分析报告.md` and
`submitted_version_full_text.txt`). At that stage the verification record listed 52
rows including the six Table S7 step-specific estimates; v1.0.17 expands field-level
coverage to 56 rows.

`REVERSE_MR_POWER_NOTES.md` records two corrections: the derivation of the
combined R-squared cannot be reproduced from the deposited code and an earlier
attribution is withdrawn, and the 3.095 power paragraph in the archived run log
is a superseded early computation, not the source of the reported 1.129/1.089.
No file under `code/` or `results/` was changed; no new analysis was run.


## v1.0.10 — reporting corrections (added 2026-12-04; superseded)

A read-only audit before the v1.0.10 upload identified three reporting issues,
which were corrected in that release throughout the manuscript, the supplementary
materials, the response letter, the cover letter and the Statistical Verification Record:

- The abstract now qualifies the reverse-MR power statement (the null reverse
  result is described under an approximate power calculation) rather than
  reporting the 80% threshold without qualification.
- "Recomputed from/with the archived parameters" was replaced in the Results
  and in Table S4(b) with wording that did not state at that time that power had
  been recalculated for the final 25-variant instrument set. v1.0.14 later reported
  that recalculation explicitly (MDE 1.132/1.091).
- The Verification Record no longer claims that every reported estimate is
  enumerated as a row: Cochran's Q statistics and MR-Egger intercepts that carry
  a reported p value are listed as rows in Section 2.1, while reverse-MR power
  inputs are documented in the table notes and in the archived outputs named in
  Section 6.

`CORRECTIONS.md` documents these corrections, and
`REVERSE_MR_POWER_NOTES.md` now states the repository-to-package path mapping.
No numerical result, instrument set, figure, or file under `code/` or
`results/` was changed; no new analysis was run and no new data were collected.


## v1.0.11 — same-source relaxed-threshold diagnostic (added 2026-12-04)

(Superseded by v1.0.14: the reported value is now Q = 210.4, df = 181, p = 0.066;
0.0703 is retained below only as a historical run-log alternative.)
The Cochran's Q p reported in the Results text and Table S1 for the
182-instrument relaxed-threshold sensitivity analysis was changed from 0.066
to 0.0703. Both values are archived outputs for the same statistic; 0.0703 is
printed in `verification/original_outputs/run_log_02_03_06.txt`, the same
archived run that supplies the relaxed-threshold IVW, weighted median and
MR-Egger intercept. The four relaxed-threshold diagnostics reported in the
Results text and Table S1 are therefore taken from one run. The alternative
value 0.066 in `verification/original_outputs/01_严格阈值对比分析报告.md`
(Q = 210.42) is retained unchanged as an original output and is disclosed in
the Statistical Verification Record; it was not the reported value in v1.0.11. No
numerical estimate, instrument set, figure, code file or result table changed,
and no new analysis was run; only the source attribution of one already-reported
heterogeneity diagnostic was aligned to the same run as the other rows.


## v1.0.12 — reproduction of the archived reverse-MR R² (added 2026-12-07)

The combined R² of the 26 CNSP instruments used in the reverse-MR power
calculation was reproduced by re-running the archived script
`run_04_reverse_MR_power.R` with a fresh OpenGWAS token (the token embedded in
the archived script had expired). The re-run returned 26 instruments and a
combined R² of 0.001152382, rounding to the archived 0.001152, with mean/minimum
F of 21.4/19.5; all archived power quantities (1.129 at 80% power, 1.089 at 50%,
59.2% at OR 1.1, 98.7% at OR 1.2) were reproduced. The per-variant output that
was missing from the original run,
`verification/original_outputs/04_CNSP_instruments_R2_Fstat.csv` (26 rows: SNP,
beta, se, p, eaf, R², F), is now supplied. It gives the harmonisation-failed
variant rs4973076 an R² of 3.9756 × 10⁻⁵ (3.45% of the total); the 25-variant
total is 0.001112626. The statement in the fifth version that R² was
"effectively unchanged" remains withdrawn: the contribution is small but not
zero. The scope statements in the response and cover letters were tightened to
say that no new Mendelian randomisation hypothesis was tested and that the only
additional computation is this reproduction of an archived diagnostic.

The v1.0.8 note stating that the derivation "cannot be reproduced from the
deposited code" is therefore superseded by this reproduction. No saved R/TwoSampleMR
session from the original run existed or was restored. No primary-analysis
estimate, instrument set, figure, code file or result table changed; the four
relaxed-threshold diagnostics were same-source at Q p = 0.0703 at that time;
v1.0.14 reports Q = 210.4 (df 181), p = 0.066. Creators remain
Anonymous.


## v1.0.13 — insomnia mediation proportion recalculated with the primary denominator (added 2026-12-07)

In response to the editorial request for a methodologically justified denominator
and reproducible supporting output, the insomnia mediation proportion was
recalculated. The legacy denominator log(1.18) was replaced by the primary-analysis
total effect OR 1.249 (95% CI 1.126–1.385; 40 genome-wide significant instruments,
`verify_estimates.log`). Using the archived step coefficients
(`06_ANXD_to_Insomnia_MR.csv`, b = 0.416641; `06_Insomnia_to_CNSP_MR.csv`,
b = 0.152094), the point estimate is 28.5%. A parametric bootstrap (200,000 draws,
seed 20261207) resamples both step coefficients and the total-effect log odds
ratio: the 95% interval is 14.7–58.5% with total-effect uncertainty propagated
and 16.5–40.9% with the denominator fixed. The reproduction script
`verification/code/71_mediation_bootstrap.py`, its fixed-seed output
`verification/original_outputs/mediation_bootstrap_result.txt` and the note
`verification/MEDIATION_REPRODUCTION.md` are supplied; the script uses only
deposited files and needs no network access or individual-level data.

The fabricated interval 15.2–61.4% and the legacy 1.18-based estimate 38.3%
remain withdrawn and documented in `MEDIATION_WITHDRAWAL.md`; neither is
re-reported as a result. Step 1 uses 182 relaxed-threshold GP-ANXD instruments,
step 2 uses 39 insomnia-specific instruments (only step 2 is mediator-specific)
and the total effect uses 40 strict-threshold primary instruments; the steps
share UK Biobank summary statistics with the total effect, so covariance is
unknown, may be non-zero and cannot be estimated from the deposited summary
data alone; the interval is reported as an exploratory approximation. No primary-analysis estimate, instrument set,
figure, code file or result table changed; the reverse-MR R² reproduction from
v1.0.12 and the relaxed-threshold Q p = 0.066 reported in v1.0.14 are unchanged.
Creators remain
Anonymous.


## v1.0.14 — standard re-fit of MR-Egger and weighted median (added 2026-12-08)

External review identified that the archived primary-analysis MR-Egger and
weighted-median values came from a verification script with a non-standard
implementation (weights |bx|/SE(outcome)^2 instead of 1/SE(outcome)^2, a slope
standard error without residual-variance scaling, and no orientation of the
instruments to the exposure-increasing allele). The two estimators were
re-fitted with the standard TwoSampleMR estimators after orienting all
coefficients to the exposure-increasing allele (16 of 40 sign-flipped), using
TwoSampleMR 0.7.8 with a fixed seed (20261204). The reproducible script
`verification/code/egger_wm_recompute.R` and its output
`verification/original_outputs/egger_wm_results.csv` are supplied.

- MR-Egger slope OR 1.439 (95% CI 0.775-2.671), p = 0.249; intercept -0.00096
  (se 0.00211), p = 0.649 (previously 1.249, 0.356-4.384, p = 0.729; intercept
  p = 0.979, retained in verify_estimates.log only as historical output).
- Weighted median OR 1.181 (95% CI 1.014-1.376), p = 0.033, bootstrap 10,000
  draws, seed 20261204 (previously the point estimate 1.185 with no interval/p).
- Figure 2 was redrawn from the re-oriented coefficient pairs so its three
  lines correspond to the fitted models. The relaxed-threshold Cochran's Q is
  now reported as one consistent set, Q = 210.4 (df 181), p = 0.066; the
  reverse-MR power was recomputed for the 25 harmonised variants (minimum
  detectable OR 1.132 at 80% and 1.091 at 50%); a 40-instrument MR-PRESSO
  result (global p = 0.2130, no outliers) was generated from the archived
  SNP-level data. The de-identified reverse-MR power script was added to
  `verification/code/`.

The `statistical_verification_script.py` recomputes Wald p values from the
transcribed coefficients and printed intervals, checks the three df=39 Q rows,
and regenerates the Statistical Verification Record verbatim from its frozen
authoritative template (`verification_record_template.md`). It does not
independently re-read every field of every archived CSV; the manual field-level
source comparison and the script's arithmetic checks are distinct. In the public
`verification/` layout, re-running it writes the record, reconciliation CSV and
numeric log to `reproduced_outputs/` beside `verification/`, reproducing the
record byte-for-byte without creating a root-level `analytical_outputs/` directory.
 The abstract, Methods, Results, figure legends,
Table 1, Table S1, the response letter and the statistical verification record
were updated in step. The primary IVW estimate (OR 1.249, 95% CI 1.126-1.385,
p = 2.53 x 10^-5), Cochran's Q (45.5, df 39, p = 0.220), the instrument sets,
the insomnia mediation proportion (28.5%) and the direction of all conclusions
are unchanged. No new hypothesis was tested. Creators remain Anonymous.

## v1.0.16 — external-review wording alignment (added 2026-12-09; superseded by v1.0.17)

A further read-only external review of the submitted package found no new
statistical result but identified wording and reporting inconsistencies. This
release corrects them without changing any estimate, instrument set, figure or
conclusion.

- The Statistical Verification Record is regenerated from its authoritative
  template. Cochran's Q statistics and MR-Egger intercepts with a reported p
  value are enumerated as Section 2.1 rows; reverse-MR power inputs remain in
  the table notes and archived outputs. Section 2.1 contains 41 rows, six of
  which were standard re-fits (four MR-Egger and two weighted-median rows) at that
  release; v1.0.17 expands this to 45 Section 2.1 rows and 56 rows overall.
- Table S6 no longer reports the two non-standard MR-Egger slope rows. They are
  retained in the Verification Record only as withdrawn rows; the null MR-Egger
  intercepts remain reported. The weighted-median statement is limited to
  concordance with the IVW direction.
- The reverse-MR conclusion is "null under an approximate power calculation";
  the earlier qualifier implying no information is no longer used.
- Methods now state second-order ratio weights and two-sided Wald z tests; the
  Table S2/Table S3 mapping is corrected.
- README, CORRECTIONS and RELEASE_NOTES were updated for that release, and the
  response letter no longer promises a bias-direction disclosure that was not
  part of the analysis. Residual historical-version, archived-output-count and
  path-description issues are corrected in v1.0.17.

No statistical value, instrument set, figure, mediation result or conclusion
changed from v1.0.15. Creators remain Anonymous.

## v1.0.17 — verification alignment, corrected MVMR and standard cross-design re-fit (added 2026-12-09; superseded by v1.0.18)

A read-only review of v1.0.16 identified residual historical-version,
archived-output-count, path-description and scope inconsistencies. A final
source-to-output checks also identified an MVMR exposure-definition mismatch and
non-standard cross-design secondary estimators; the documentation and both sets
of results are corrected in this release.

- RELEASE_NOTES now marks earlier versions as superseded and uses past tense for
  their historical title-page citations.
- At that stage, the Verification Record and response letter disclosed four
  archived relaxed-threshold outputs, including the alternative weighted-median
  and MR-Egger values in `01_严格阈值对比分析报告.md`; v1.0.18 adds the fifth
  historical output `real_mr_results.csv` and corrects the weighted-mode provenance.
- Reproduction-script output paths and filenames now match the archived outputs;
  second-order ratio-weight wording and the Table S5/S6 scope are aligned.
- The Verification Record now covers 56 rows (45 + 5 + 6), including the previously
  omitted PGC-MDD Egger/intercept and Table S6 Q rows with complete statistic fields.
- Cochran's Q sources are explicit: primary Q/df/p is transcribed from
  `verification/original_outputs/egger_wm_results.csv`; both Table S6 Q/df/p
  triples are transcribed from the standard cross-design output and checked with
  the chi-square survival function. The response letter distinguishes the editor's approximate 0.606,
  the unrounded recalculation 0.6067 and the record's three-decimal 0.607.
- `verification/statistical_verification_script.py` now independently reconstructs
  the corrected 27-variant MVMR by weighted least squares in addition to its Wald,
  interval and Q checks. It was run in the public repository layout: the record and
  reconciliation CSV reproduced byte-for-byte in root-level `reproduced_outputs/`,
  without creating a root-level `analytical_outputs/` directory.
- Figure 3 axis labels agree between the delivered TIFF and
  `verification/code/make_figures.py`: SNP ratio estimates and precision on the
  log-odds scale. No plotted value changed. The abstract labels the mediation interval
  exploratory and approximate; the Discussion limits the cross-exposure null to
  weakening a strong, transportable causal interpretation rather than treating
  cross-exposure replication as a requirement for causation.
- The legacy mediation script is labelled as provenance; the strict-threshold input
  path is portable, and figure outputs use the exact submission filenames.
- Word-metadata wording is limited to author-identifying properties. The Zenodo
  creator field is Anonymous; the GitHub-integration code-repository field and
  archive filename contain the repository account name.

The earlier MVMR output used `ukb-b-17243`, not GP-ANXD, and is withdrawn. The
corrected GP-ANXD/PGC-MDD analysis uses 27 shared instruments: GP-ANXD OR 1.293
(0.962–1.737), p = 0.088; PGC-MDD OR 0.993 (0.946–1.043), p = 0.778. Its input,
standard script, successful run log and R session are in `verification/`.
`results/03_MVMR_results_summary.csv` is now the corrected result and is
byte-identical to `verification/original_outputs/03_MVMR_results_summary.csv`;
the historical root-level MVMR script is not its generator.

The former cross-design random-effects IVW, weighted-median and MR-Egger
implementations were non-standard. Standard re-fits from 40 harmonised variants
per outcome now report multiplicative random-effects ORs 5.762 (1.806–18.389),
p = 0.00310 for cervicalgia and 1.886 (1.083–3.281), p = 0.0248 for shoulder
lesions; weighted-median ORs 3.362 (0.938–12.053), p = 0.0627 and
1.818 (1.010–3.274), p = 0.0462; and exposure-oriented MR-Egger slope ORs
20.209 (0.021–19,490.355), p = 0.391 and 0.0698 (0.00315–1.545), p = 0.0921.
The shoulder intercept is 0.02218 (p = 0.0342), suggesting possible directional
pleiotropy; the cervicalgia intercept is −0.00844 (p = 0.716). Fixed-effect IVW
and Q are unchanged. The variant-level input, corrected script, output, run log
and Python session are supplied, and the root-level cross-design code and result
CSV are current.

The primary IVW estimate, primary instrument set, plotted estimates, mediation
result and study conclusions are unchanged from v1.0.16. Figure 2 has a
layout-only margin correction. Creators remain Anonymous.

## v1.0.18 — final provenance and public-entry synchronization (added 2026-12-09; superseded by v1.0.19)

This documentation and public-entry release supersedes v1.0.17. It corrects the
weighted-mode provenance and aligns the public code entrances without changing
any statistical result.

- `verification/original_outputs/real_mr_results.csv` is now included as the
  fifth historical/provenance output for the 182-instrument relaxed-threshold
  analysis. Its weighted-mode row (b = 0.176082714591095,
  SE = 0.156923410514946, p = 0.263309091712177) yields OR 1.193
  (95% CI 0.877–1.622), p = 0.263 after rounding. The earlier statement that no
  deposited source contained this estimate is withdrawn. The row is not restored
  to the current Table S1, which retains its selected IVW/weighted-median/
  MR-Egger display from `02_GPANXD_to_CNSP_MR_results.csv`. Section 5 of the
  Verification Record tabulates all five sources, their differing fields and
  their current-use status.
- Root `code/01_strict_threshold_comparison.R` is synchronized with the current
  verification copy, using the TwoSampleMR `b` field and the 182-instrument
  relaxed comparison. Root `02_phenotype_comparison_PGC.R` and
  `05_FinnGen_validation.R` are marked in their headers and in the pipeline table
  as historical/provenance, not current generators of Tables S2 or S5; the actual
  archived result CSVs are named instead. The root legacy mediation script now
  points to `verification/code/71_mediation_bootstrap.py`.
- The mediation covariance wording is clarified as unknown and potentially
  non-zero, not certainly non-zero. The accompanying supplementary Table S2
  introduction separately states the GP-ANXD relaxed-threshold 182-instrument
  set and the PGC-MDD genome-wide 32-instrument set.

No numerical result, instrument set, figure, statistical output or study
conclusion changes. Creators remain Anonymous.


## v1.0.19 — reported relaxed-threshold MR-Egger value and reporting alignment (superseded by v1.0.20)

This release synchronizes the public archive with the submitted manuscript.
The 182-instrument relaxed-threshold MR-Egger slope is now reported as the
standard WLS re-fit OR 1.388 (1.075–1.791), p = 0.0127, reproducible from
`verification/original_outputs/real_snp_data.csv` and matching row 3 of
`verification/original_outputs/real_mr_results.csv`; the archived bootstrap
value (OR 1.109, p = 0.132 / 0.283) is retained only for provenance. The five
reported MR-Egger p values are four two-sided Wald tests plus one standard
re-fit (S1 = 0.0127). Wording on IVW fixed-effect, re-fit counts, corrected MVMR
instrument strength, withdrawn rows and the reverse-MR R² was aligned across
the package. No primary estimate, instrument set, figure, mediation result or
conclusion changes. Creators remain Anonymous.

## v1.0.20 — single p basis and restored disclosure of archived differences (current)

This release puts the relaxed-threshold MR-Egger p on one declared basis. The
reported p is the two-sided Wald z 0.0118 (same b/se basis as its interval); the
p printed in `verification/original_outputs/real_mr_results.csv` (0.0127, two-sided
t, df = 180) is recorded as the archived value, with the change of basis stated in
the Verification Record and both values in `p_value_reconciliation.csv`. Section 5
again lists the differing archived values and why they differ. The outcome-side
sentence subject and the same-day correction labels were corrected. The primary
Table 1 IVW row is labelled fixed effects, matching Methods, Results, Table S1
and the archived estimator name; the caption still identifies the analysis as
primary. A runnable `verification/code/82_relaxed_egger.R` with printed output
now regenerates the 1.388 slope from deposited variant-level data; Section 5
states that the archived non-standard outputs differ for separately documented
reasons. No OR, CI, instrument set, figure, mediation result or conclusion
changes. Creators remain Anonymous.

## v1.0.21 — reverse-MR power on observed standard error (superseded by v1.0.22)

The reported reverse-MR minimum detectable odds ratios now use the observed fixed-effect
IVW standard error (SE = 0.021): 1.061 at 80% power and 1.042 at 50%. The earlier Brion
values (1.129/1.089 and 1.132/1.091) are disclosed conservative upper bounds only,
because that approximation implies SE = 0.044, about twice the observed SE, having
omitted the binary-outcome variance K(1-K) = 0.22. The interpretation uses the 95% CI
(0.984-1.068), which excludes reverse ORs above about 1.07. The Table S2 PGC-MDD
MR-Egger row is labelled bootstrap and the abstract qualifier approximate is restored.
No OR, CI, instrument set, figure, mediation result or conclusion changes. Creators
remain Anonymous.

## v1.0.22 — presentation-only archive correction (current)

The 2026-12-10 CORRECTIONS.md entry is moved to the top so the record reads
newest-first, and the archived Statistical Verification Record and its template use
`abs(bx)/se.outcome^2` instead of the pipe form, matching the revised word copy.
No estimate, confidence interval, p value, instrument set, figure, mediation result,
power basis or conclusion changes. Creators remain Anonymous.
