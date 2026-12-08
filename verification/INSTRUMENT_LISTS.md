# Instrument lists and counts

**Manuscript 3082992 | Sixth submission | 4 December 2026**

This note identifies the instrument set used in each analysis, its size and the
archived file that carries it. Counts are transcribed from the deposited outputs;
none has been reconstructed.

| Analysis | Instruments | Count | Archived source |
|---|---|---|---|
| Primary forward MR (GP-ANXD → CNSP), p < 5 × 10⁻⁸ | Non-ambiguous, harmonised, genome-wide significant GP-ANXD variants | **40** | `results/verify_estimates.log`; variant-level data in `results/real_snp_data.csv` |
| Relaxed-threshold sensitivity analysis, p < 1 × 10⁻⁵ | GP-ANXD variants | **182** | `results/02_GPANXD_to_CNSP_MR_results.csv` |
| Outcome-side cross-design analysis (FinnGen R12 cervicalgia and shoulder lesions) | The same 40 non-ambiguous GP-ANXD variants | **40** | `results/07_cross_design_FinnGen_outcome_results.csv` |
| Exposure-side replication: FinnGen anxiety disorders | finn-b-KRA_PSY_ANXIETY | **41** | `results/05_FinnGen_anxiety_to_CNSP.csv` |
| Exposure-side replication: EBI anxiety | ebi-a-GCST90038651 | **27** | `results/05_EBI_anxiety_to_CNSP.csv` |
| Exposure-side replication: UKB anxiety/panic | ukb-b-17243 | **12** | `results/05_UKB_anxiety_to_CNSP.csv` |
| Reverse MR (CNSP → GP-ANXD) | CNSP variants at p < 1 × 10⁻⁵: 26 selected, one (rs4973076) removed as an ambiguous palindromic variant during harmonisation, leaving **25** in every reported estimate | **26 / 25** | `results/04_reverse_MR_actual_results.csv`; `run_log_04_05_v2.txt` (supplied with this revision) |
| Reverse-MR power calculation | Pre-harmonisation set used for the archived combined R² | **26** | `code/04_reverse_MR_power_calculation.R`; `results/04_reverse_MR_power_analysis.csv` |
| Mediation, step 1 (GP-ANXD → insomnia) | GP-ANXD variants at p < 1 × 10⁻⁵ | **182** | `results/06_ANXD_to_Insomnia_MR.csv` |
| Mediation, step 2 (insomnia → CNSP) | Insomnia variants | **39** | `results/06_Insomnia_to_CNSP_MR.csv` |
| Multivariable MR | Complete harmonised GP-ANXD / PGC-MDD instruments; 9 and 25 respectively remained genome-wide significant within the shared set | **27** | `results/03_MVMR_results_summary.csv`; variant-level `results/03_MVMR_input_data.csv` |
| Phenotype comparison (PGC-MDD → CNSP) | PGC-MDD instruments | **32** | `results/02_MDD_to_CNSP_MR_results.csv` |

The MVMR count was corrected after a source check showed that the earlier 34-instrument summary used UKB anxiety/panic (ukb-b-17243), not GP-ANXD. The intended GP-ANXD/PGC-MDD analysis was re-run with TwoSampleMR 0.7.8; its 27 variant-level records and run log are deposited. The earlier 34 count and its estimates are withdrawn.

Two clarifications follow from this list. The FinnGen anxiety-exposure analysis used
**41** instruments whereas the primary analysis used **40**; the fifth submission
described them as the same number, and that statement has been corrected in the
Results and Discussion. The exposure-side and outcome-side cross-design analyses
are not symmetric: the former replaces the exposure, the latter keeps the
UK Biobank-derived exposure instruments and replaces only the outcome. The
fifth submission said that "neither side of the analysis touches UK Biobank
participants", which has also been corrected.

Mediation step 1 (GP-ANXD → insomnia) used 182 instruments at the relaxed
threshold p < 1 × 10⁻⁵ and step 2 (insomnia → CNSP) used 39 insomnia-specific
instruments. Only step 2 is mediator-specific: step 1 and the primary total
effect are both exposure-end analyses of GP-ANXD, but the archived step-1 output
uses the relaxed threshold (182) while the denominator uses the genome-wide
threshold (40, OR 1.249). The sets are not identical and the difference is not
by design; it is disclosed as a limitation. The three quantities share UK
Biobank summary statistics, so covariance is not estimable and the proportion
mediated is reported as an exploratory approximation (28.5%, bootstrap 95% CI
14.7–58.5%).
The unsupported earlier values were withdrawn and the proportion was recalculated
with the primary denominator; see `MEDIATION_WITHDRAWAL.md` and
`MEDIATION_REPRODUCTION.md`.
