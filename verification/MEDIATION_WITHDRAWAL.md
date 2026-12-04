# Mediation analysis: provenance and withdrawal of the quantitative result

**Manuscript 3082992 | Sixth submission | 4 December 2026**

This note answers the editorial request to explain how the bootstrap procedure
and its confidence interval came to be reported in an earlier version, and
sets out the four further questions about the replacement delta-method analysis.
It also records the decision taken on the editorial recommendation.

## 1. How the bootstrap interval entered the manuscript

The initially submitted manuscript contained the sentence (preserved in
`submitted_version_full_text.txt`, line 62): "it accounted for 38.3% of the
total causal effect (bootstrapped 95% CI: 15.2%–61.4%, based on 1,000 bootstrap
iterations using the delta method for product-of-coefficients estimates)". That
sentence was written as prose during manuscript preparation. **No bootstrap was
ever run.** The archived analysis script `code/06_mediation_MR_analysis.R`
contains no resampling code, and no bootstrap output exists among the deposited
results. The sentence also conflates two different procedures (a percentile
bootstrap and the delta method), which is itself evidence that it was not
transcribed from an analysis. The interval and its procedural description were
then carried forward into later versions; one subsequent version added a more
detailed description of 1,000 percentile resamples of the two-step SNP-level
effects, also without any corresponding computation. We apologise for having
reported a procedure that had not been performed.

In the fifth submission the bootstrap interval was withdrawn and replaced by a
delta-method interval (21.9–54.7%). That replacement is now also withdrawn, for
the reasons below.

## 2. The denominator of the proportion

The proportion was computed as (βX→M × βM→Y) / βX→Y with the denominator fixed
at `log(1.18)` in `code/06_mediation_MR_analysis.R` (lines 126 and 139:
`beta_xy <- log(1.18)` and `or_xy <- 1.18`). The value 1.18 came from an early
total-effect estimate used when the script was written. The current manuscript
reports a primary IVW OR of **1.249** and a relaxed-threshold OR of **1.190**;
neither is 1.18. **There is no methodological justification for retaining 1.18
as the denominator.** It is a hard-coded legacy parameter, and the editorial
point that the choice materially changes the proportion (approximately 38%,
36% and 29% for denominators of 1.18, 1.190 and 1.249) is correct.

## 3. Compatibility of the two steps with the total effect

They are not compatible. Step 1 (GP-ANXD → insomnia) used **182** instruments
(`results/06_ANXD_to_Insomnia_MR.csv`); step 2 (insomnia → CNSP) used **39**
(`results/06_Insomnia_to_CNSP_MR.csv`); the primary total effect used **40**
(`results/verify_estimates.log`). The three quantities are on the log-odds
scale, but they were estimated from different instrument sets, different GWAS
and different samples. A ratio of these coefficients is not a mediation
proportion for the primary analysis.

## 4. Uncertainty in the total effect and covariance

The delta-method interval reported in the fifth submission propagated only the
standard errors of the two step coefficients. The denominator was treated as a
**fixed constant**, so the uncertainty in the total-effect estimate was not
propagated, and no covariance between the numerator and the denominator (or
between the two steps) was estimated or incorporated. Because the steps and the
total effect share UK Biobank summary statistics, that covariance is unlikely
to be zero. The interval therefore understates the uncertainty and cannot be
described as a valid confidence interval for the proportion.

## 5. Supporting outputs and reproducibility

The two step-specific estimates and their standard errors are archived in
`results/06_ANXD_to_Insomnia_MR.csv`, `results/06_Insomnia_to_CNSP_MR.csv` and
`results/06_mediation_MR_summary.csv`, and are reproducible. The derived
proportion and its interval are not: the fifth-submission response letter stated
that a short re-derivation script had been added to the public repository, but
that script was in fact never deposited. **That statement is withdrawn.** No
script was added at that time and none has been retro-fitted now.

## 6. Decision

The editorial letter recommends that, if the mediation estimates cannot be
adequately justified and reproduced, the quantitative mediation findings be
removed and insomnia retained as a potential pathway for future investigation.
On the four questions above — an unjustifiable denominator, incompatible
instrument sets and models, unpropagated total-effect uncertainty and
covariance, and no deposited derivation for the reported interval — they cannot.
**We have therefore removed the quantitative mediation finding in full**: the
proportion mediated, both confidence intervals, and the denominator-sensitivity
statement no longer appear in the abstract, Methods, Results, Discussion,
Table S7 or the figure legends. Two-step estimates remain in Table S7 as the
evidence that insomnia was the only candidate mediator supported at both steps,
and insomnia is described only as a candidate pathway for prospective
investigation, not as a quantified mediator or a therapeutic target. The
research question, design, primary analysis and conclusions are unchanged.

The withdrawn interval (15.2–61.4%) was not supported by any computation; the
later delta-method interval (21.9–54.7%) was arithmetically reproducible from
the archived step estimates but methodologically inadequate. Neither is
retained or re-reported as a result.
