# Reverse-MR power calculation: derivation and limitations

**Manuscript 3082992 | Sixth submission | 4 December 2026**

This note answers four points in the editorial letter: how the original combined
R² was calculated, what is known about the contribution of the excluded variant,
whether the Brion approximation applies to a binary outcome, and how the power
estimates should be qualified.

## 1. How the combined R² was obtained

The original reverse-MR run used 26 CNSP variants selected at p < 1 × 10⁻⁵.
The archived run log (`run_log_04_05_v2.txt`, supplied with this revision as an
original statistical output) prints:

```
CNSP instruments (p<1e-5): 26
Total R-squared: 0.001152
Mean F: 21.4 Min F: 19.5
```

The combined R² was computed in that R analysis by summing the per-variant
variance explained from the instrument F statistics, using the same approach as
`code/01_strict_threshold_comparison.R`, which contains the expression
`total_r2 <- sum(F_stat / (F_stat + n - 2))`. The power script
`code/04_reverse_MR_power_calculation.R` then takes R² = 0.001152 as a fixed
archived input, together with N = 459,560 and two-sided α = 0.05, and solves the
Brion IVW power approximation for the minimum detectable odds ratio. It returns
1.129 at 80% power and 1.089 at 50% power, reproducing the archived power curve
(59.2% at OR 1.1; 98.7% at OR 1.2).

## 2. Contribution of the excluded variant

One variant, **rs4973076**, was removed during harmonisation as a palindromic
variant with intermediate allele frequency, leaving 25 variants in every
reported reverse-MR estimate. The run log records the removal but prints
`Harmonized: 26` immediately afterwards, while the result table has 25
variants; the log is internally inconsistent on this point.

The per-variant contributions to R² were not exported. The variant-level file
`results/real_snp_data.csv` contains the GP-ANXD forward instrument set and does
not contain rs4973076, so the contribution of the excluded variant cannot be
reconstructed from the deposited data. **We therefore withdraw the assertion in
the fifth submission that removing one variant leaves the combined R²
"effectively unchanged".** It was an unquantified assertion, and the present
revision does not replace it with a reconstructed number. The power estimates
are conditional on the archived 26-variant R² and are reported as approximate.

## 3. Applicability to a binary outcome

The Brion–Shakhbazov–Visscher approximation was derived for a continuous
outcome under a linear instrumental-variable model, with power determined by
the product of sample size and the variance explained by the instruments. Here
the reverse outcome is binary (GP consultation for anxiety-related symptoms).
Applying the approximation to a binary outcome ignores the link function and the
case–control or case–total composition of the GWAS, so it provides an
approximate scaling rather than an exact power calculation. The minimum
detectable odds ratios should be read as order-of-magnitude guidance. We have
added this qualification to the Methods, the Results and Table S4.

## 4. Wording of the power statement

Table S4(b) previously contained a row labelled "Reverse effects excluded at
80% power". That row has been replaced with an interpretive statement, and the
closing sentence now says that the null result weighs against larger reverse
effects under these assumptions but that statistical power alone does not
establish that effects of a given magnitude have been excluded. The same wording
has been aligned in the Results and Discussion of the main manuscript. The
numeric values 1.129 and 1.089 are unchanged.

## 5. Files supplied

| File | Content |
|---|---|
| `run_log_04_05_v2.txt` | original reverse-MR and external-validation run log (not previously in the public deposit) |
| `code/04_reverse_MR_power_calculation.R` | fixed-parameter power calculation |
| `results/04_reverse_MR_power_analysis.csv` | minimum detectable ORs |
| `results/04_reverse_MR_power_curve.csv` | full power curve |
| `results/04_reverse_MR_actual_results.csv` | 25-variant reverse-MR estimates |
