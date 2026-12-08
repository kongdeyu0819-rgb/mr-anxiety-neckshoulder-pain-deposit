# Harmonisation and allele-orientation procedure

**Manuscript 3082992 | Sixth submission | 8 December 2026**

This note answers the request to clarify whether the genetic instruments were
oriented toward the exposure-increasing allele before the MR-Egger regression,
whether the regression line in Figure 2 represents the corresponding analytical
model, and whether the reported MR-Egger slope and intercept agree with the
reported outputs.

## What the archived procedure did

Instrument lists were taken from the harmonised variant-level file
`results/real_snp_data.csv`. For each variant the exposure effect allele and the
other allele were those reported by the exposure GWAS; outcome alleles were
matched by rsID and flipped where necessary so that exposure and outcome
coefficients referred to the same allele. Palindromic variants with intermediate
allele frequencies were excluded; the primary 40-variant set consists of the
non-ambiguous variants that remained. The FinnGen outcome-side script
(`code/07_cross_design_FinnGen_outcome.py`) applies the same matching rule and
additionally uses effect-allele frequency to resolve strand ambiguity.

## Orientation to the exposure-increasing allele

In earlier versions the alleles were harmonised to the exposure effect allele
but the signed SNP-exposure coefficients were retained, so Figure 2 showed both
positive and negative coefficients. That was a departure from the standard
MR-Egger parameterisation, and it was disclosed explicitly in the previous
submission.

**For this revision the instruments were re-oriented to the exposure-increasing
allele before fitting MR-Egger and the weighted median.** Sixteen of the 40
SNP-exposure coefficients were negative and were sign-flipped, with the
corresponding outcome coefficients flipped in the same step; this leaves the
IVW estimate unchanged (the IVW numerator and denominator are both invariant to
a simultaneous sign flip) but changes the MR-Egger slope and intercept, which
are not anchored at the origin. MR-Egger was fitted by weighted least squares
with weights 1/SE(outcome)² and residual-variance scaling (Bowden et al., 2015),
and the weighted median with the standard ratio weights and a bootstrap standard
error (10,000 resamples, seed 20261204; Bowden et al., 2016). The reproduction
script is `_work/experiment/egger_wm_recompute.R`, run with TwoSampleMR 0.7.8;
its output is `egger_wm_results.csv` in the same directory. The MR-Egger slope
OR is 1.439 (95% CI 0.775–2.671, p = 0.249) and the intercept is −0.00096
(se 0.00211, p = 0.649), both p values on the two-sided Wald basis used for the
intervals.

The change is confined to the presentation of the secondary estimators. The
primary IVW estimate (OR 1.249), Cochran's Q (45.5, df = 39, p = 0.220), the
instrument set, the design and the direction of the conclusions are unchanged.
The earlier non-standard values (slope OR 1.249, 95% CI 0.356–4.384, p = 0.729;
intercept p = 0.979) remain in the archived `verify_estimates.log` as historical
outputs and are no longer reported as results.

## Does the Figure 2 regression line represent the fitted model?

Yes. Figure 2 was redrawn from the 40 re-oriented coefficient pairs. The IVW and
MR-Egger lines are computed by `code/make_figures.py` from `real_snp_data.csv`
with the standard estimators, and the weighted-median line uses the standard
re-fit slope transcribed from `egger_wm_results.csv`; each plotted line is
the fit of its estimator to the plotted, oriented data: IVW 1.249, weighted
median 1.181 and MR-Egger 1.439. All plotted SNP-exposure coefficients are positive.
The script and its input data are the reproducible record.

## Slope and intercept against the reported output

The reported values are those of the standard re-fit recorded in
`egger_wm_results.csv`:

| Quantity | Value |
|---|---|
| MR-Egger slope OR (95% CI) | 1.439 (0.775–2.671) |
| MR-Egger slope p (two-sided Wald) | 0.249 |
| MR-Egger intercept (se) | −0.00096 (0.00211) |
| MR-Egger intercept p (two-sided Wald) | 0.649 |
| Weighted median OR (95% CI) | 1.181 (1.014–1.376) |
| Weighted median p | 0.033 |
| IVW OR (95% CI) | 1.249 (1.126–1.385) |
| Cochran's Q (IVW) | 45.5 (df = 39), p = 0.220 |

The slope p value 0.249 is consistent with its interval: recovering the SE as
(ln 2.671 − ln 0.775) / 3.92 gives a two-sided Wald p of approximately 0.249.
The TwoSampleMR native t-test p values (df = 38) are 0.256 for the slope and
0.651 for the intercept; the Wald values are reported throughout to match the
two-sided Wald basis already used for all intervals in the manuscript.

## Limitation

The MR-Egger intercept is reported as a test for directional pleiotropy, not as
a quantitative pleiotropy effect size. A non-significant intercept is a lack of
statistical evidence for directional pleiotropy and is not evidence that
directional pleiotropy is absent; the primary inference continues to rest on
IVW. The two-step mediation, cross-design and FinnGen analyses were not
re-fitted: the Table S3/S6 MR-Egger rows use the archived non-standard
implementation and cannot be re-fitted here because the FinnGen variant-level
data are not deposited, so their very wide slope intervals are not used as
quantitative evidence and their null intercepts are the interpretable
diagnostics. This is disclosed in the Supplementary Materials and the
Statistical Verification Record.
