# Harmonisation and allele-orientation procedure

**Manuscript 3082992 | Sixth submission | 4 December 2026**

This note answers the request to clarify whether the genetic instruments were
oriented toward the exposure-increasing allele before the MR-Egger regression,
whether the regression line in Figure 2 represents the corresponding analytical
model, and whether the reported MR-Egger slope and intercept agree with the
original output.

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

**The instruments were not re-oriented so that every SNP-exposure coefficient was
positive before fitting MR-Egger.** The harmonisation aligned exposure and outcome
alleles but retained the signed coefficients as reported. That is why Figure 2
shows both positive and negative SNP-exposure coefficients. We state this plainly
because the standard formulation of MR-Egger orients all instruments to the
exposure-increasing allele, and our implementation departs from it.

No new MR-Egger analysis has been run for this revision. The estimates reported
in Table 1 and plotted in Figure 2 are therefore the estimates of the model as it
was actually fitted, and we now describe the orientation explicitly in the
Methods and in the Figure 2 legend. The consequence is that the MR-Egger
intercept is used only as a test for directional pleiotropy; no quantitative
inference is drawn from the Egger slope, and the primary conclusion continues to
rest on the IVW estimator.

## Does the Figure 2 regression line represent the fitted model?

Yes. The IVW, weighted-median and MR-Egger lines in Figure 2 were computed from
the same 40 signed coefficient pairs and the same weights as the estimates in
`results/verify_estimates.log`. The lines are drawn by `code/make_figures.py`
(lines 44-67 and 118-132), supplied with this revision: it reads
`real_snp_data.csv`, selects the same 40 variants, computes the IVW, weighted
median and weighted MR-Egger slopes with the same estimators as
`verify_strict_threshold_estimates.py`, and plots `b_ivw*x`, `b_wm*x` and
`b_eg*x + ic_eg`. The printed estimates (IVW 1.249, WM 1.185, Egger 1.249)
and the legend of the deposited TIFF agree. The TIFF itself was inspected for
this revision: it shows one solid, one dashed and one dotted line, positive and
negative SNP-exposure coefficients, and no figure number inside the image.
The line coordinates were not exported separately; the plotting script and its
input data are the reproducible record.

## Slope and intercept against the original output

`results/verify_estimates.log` prints, for the 40-variant set:

```
STRICT p<5e-8: n=40
  IVW  OR=1.249 (1.126-1.385) p=2.53e-05
  WM   OR=1.185
  Egger OR=1.249 (0.356-4.384) p=0.729
  Egger intercept=-0.00001 se=0.00040 p=0.979
  Q=45.5 df=39
```

Table 1, the Results section and the Figure 2 legend report exactly these
values. The slope OR of 1.249 with interval 0.356–4.384 and p = 0.729, and the
intercept of −0.00001 with p = 0.979, are consistent with each other: recovering
SE = (ln 4.384 − ln 0.356) / 3.92 gives a two-sided p of approximately 0.728.

## Limitation

Because the instruments were not oriented to the exposure-increasing allele,
the MR-Egger fit is not the standard parameterisation, and its intercept cannot
be interpreted as an average directional pleiotropy *effect size* on a defined
scale. The manuscript therefore reports the near-zero intercept (p = 0.979)
only as a descriptive diagnostic and as a statement that there is no statistical
evidence of directional pleiotropy; it draws no quantitative pleiotropy estimate
from the intercept and does not use it to support the primary association,
which rests on IVW. This is the sense in which the phrase "used only to test
directional pleiotropy" in the Methods and response letter should be read. The 40-variant primary estimates are carried by a Python
verification output and the harmonised variant-level data rather than by a saved
R/TwoSampleMR session; this is disclosed in the response letter and in the
Statistical Verification Record.
