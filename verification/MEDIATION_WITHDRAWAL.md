# Mediation analysis: provenance, withdrawal of unsupported values, and recalculation with the primary denominator

**Manuscript 3082992 | Sixth submission | 4 December 2026**

This note answers the editorial request to explain how the bootstrap procedure
and its confidence interval came to be reported in an earlier version, and
sets out the four further questions about the replacement delta-method analysis.
It records the withdrawal of those unsupported values and the recalculation of
the proportion mediated using the primary-analysis total effect as denominator;
that recalculated estimate is reported in the manuscript and described in
`MEDIATION_REPRODUCTION.md`.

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

## 3. Instrument sets for the two steps and the total effect

Step 1 (GP-ANXD → insomnia) used **182** instruments at the relaxed threshold
p < 1 × 10⁻⁵ (`results/06_ANXD_to_Insomnia_MR.csv`); step 2 (insomnia → CNSP)
used **39** insomnia-specific instruments (`results/06_Insomnia_to_CNSP_MR.csv`);
the primary total effect used **40** instruments at p < 5 × 10⁻⁸
(`results/verify_estimates.log`). All three quantities are on the log-odds
scale. Only step 2 is mediator-specific. Step 1 and the total effect are both
exposure-end analyses of GP-ANXD but use different thresholds (182 relaxed
versus 40 strict); the sets are therefore not identical, and this difference is
a consequence of the archived step-1 output rather than a design choice.
Re-running step 1 on the 40 strict instruments is not possible from the
archived step-1 output without re-deriving instrument–outcome associations, and
replacing the denominator with the relaxed-threshold OR 1.190 would abandon the
single active primary analysis; we therefore retain the archived step-1
coefficients and the primary total effect (OR 1.249). The three quantities share
UK Biobank summary statistics, so the covariance cannot be estimated from
summary data; the proportion is reported as an exploratory approximation with
the threshold mismatch disclosed as a limitation; no direction of bias is
asserted without a quantitative basis.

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
`results/06_mediation_MR_summary.csv`, and are directly checkable against those archived outputs. When those
unsupported values were withdrawn, no derivation for the reported interval
existed in the deposit: the fifth-submission response letter stated that a
re-derivation script had been added to the public repository, but that script
had not in fact been deposited. **That statement was withdrawn.** A reproduction
script has now been deposited (`code/71_mediation_bootstrap.py`) together with
its fixed-seed output and an explanatory note; it regenerates the recalculated
proportion and interval exactly from the archived step estimates and the primary
total effect.

## 6. Decision and recalculation

The editorial letter recommends that, if the mediation estimates cannot be
adequately justified and reproduced, the quantitative mediation findings be
removed and insomnia retained as a potential pathway for future investigation.
The specific values that gave rise to that recommendation — the fabricated
bootstrap interval, the delta-method replacement, and the proportion based on
an unjustified fixed denominator — were withdrawn. Rather than remove the
quantitative finding entirely, the denominator was replaced with the
primary-analysis total effect (OR 1.249, 95% CI 1.126–1.385; the single active
40-instrument IVW estimate in `verify_estimates.log`), and the proportion was
recalculated from the archived two-step coefficients with a parametric
bootstrap that propagates uncertainty in both steps and in the total effect.

This gives a proportion mediated of **28.5%** with a bootstrap 95% CI of
**14.7–58.5%** (16.5–40.9% with the denominator fixed). It is reported in the
abstract, Methods, Results, Discussion and Table S7 as an **exploratory,
approximate** estimate: step 1 uses 182 relaxed-threshold instruments, step 2
uses 39 insomnia-specific instruments (only step 2 is mediator-specific), and
the total effect uses 40 strict-threshold primary instruments; the steps and
the total effect share UK Biobank summary statistics, so
the covariance is not estimable from summary data and the interval is an
approximation. It is a hypothesis about a possible pathway, not a quantified
causal mediation effect or a therapeutic target. Full details are in
`MEDIATION_REPRODUCTION.md`; the research question, design, primary IVW estimate,
primary Q, instrument sets and conclusions are unchanged. The mediation result and
the secondary Egger/weighted-median estimates were updated as documented above and
in the dated correction record.

The withdrawn interval (15.2–61.4%) had no computational basis and the
legacy 1.18-based point estimate (38.3%) had no methodological justification;
the later delta-method interval (21.9–54.7%) was arithmetically reproducible
from the archived step estimates but methodologically inadequate. These three
values remain withdrawn and are not re-reported as results; their provenance
is recorded here for transparency.
