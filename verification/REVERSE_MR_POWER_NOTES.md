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

The derivation was reproduced on 7 December 2026 by re-running the original
analysis script `run_04_reverse_MR_power.R` with a fresh OpenGWAS token. It
returns 26 CNSP instruments, a combined R² of 0.001152382 (rounding to the
archived 0.001152) and mean/minimum F of 21.4/19.5, matching the archived run
log. The previously missing per-variant file
`original_outputs/04_CNSP_instruments_R2_Fstat.csv` is now supplied with this
package; it lists the beta, standard error, allele frequency and R² of each of
the 26 instruments, so the total R² is now independently verifiable. An earlier
version of this note attributed the value to `sum(F_stat / (F_stat + n - 2))`
by analogy with `code/01_strict_threshold_comparison.R`; that script (line 75)
in fact uses `nrow(dat_strict) - 2`, the number of instruments, as its
denominator and cannot yield 0.001152. **That attribution is withdrawn.** The
deposited power script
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

The newly supplied per-variant file
`original_outputs/04_CNSP_instruments_R2_Fstat.csv` gives rs4973076 an R² of
3.9756 × 10⁻⁵, which is 3.45% of the 26-variant total (0.001152382); removing
it leaves 0.001112626. **The assertion in the fifth submission that removing
one variant leaves the combined R² "effectively unchanged" is therefore
withdrawn**: the contribution is small but not zero, and the earlier statement
was unquantified. The 26-variant estimates are conditional on the archived R²;
for this revision power was also recomputed for the 25 harmonised variants
(R² = 0.001112626), giving 1.132 at 80% and 1.091 at 50% (Table S4(b)). All
estimates remain approximate. A saved R/TwoSampleMR session
from the original run does not exist; the reproduction used the archived
script and a fresh data query, not a restored session.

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

Paths in this section refer to the public repository layout. In the accompanying
analytical-output package the same files appear under `original_outputs/`;
Section 6 of `STATISTICAL_VERIFICATION_RECORD.md` gives the full mapping.

| File | Content |
|---|---|
| `run_log_04_05_v2.txt` | original reverse-MR and external-validation run log (not previously in the public deposit) |
| `code/04_reverse_MR_power_calculation.R` | fixed-parameter power calculation |
| `results/04_reverse_MR_power_analysis.csv` | minimum detectable ORs |
| `results/04_reverse_MR_power_curve.csv` | full power curve |
| `results/04_reverse_MR_actual_results.csv` | 25-variant reverse-MR estimates |

## 6. The power paragraph in the archived run log is superseded

`run_log_04_05_v2.txt` (supplied with this revision) is an early run of the
reverse-MR analysis. Lines 65-90 of that log print a minimum detectable OR of
**3.095 at 80% power** and **2.971 at 50% power**, followed by "LIMITED POWER:
Could only detect OR > 3.1 at 80%" and "Null finding is INCONCLUSIVE". Those
lines are **not** used as the power result in the manuscript, for two reasons.

First, they are internally inconsistent with the same log's own power curve
(lines 69-80): it prints 59.2% power at OR = 1.1 and 98.7% at OR = 1.2, which
is incompatible with an 80%-power threshold of 3.095. Second, the power
calculation was corrected on 8 November 2026: `code/04_reverse_MR_power_calculation.R`
now uses the archived fixed parameters (N = 459,560, R² = 0.001152, two-sided
α = 0.05), reproduces the archived power curve exactly, and returns 1.129 at
80% power and 1.089 at 50% power. The correction is recorded in `CORRECTIONS.md`,
which is supplied with this revision and included in the public deposit.

The run log is retained unchanged because its instrument selection, F statistics,
combined R² and harmonisation record are original outputs. Its power paragraph is
a superseded historical computation and is explicitly not a source for the
reported minimum detectable odds ratios. Table S4(b) and Section 3 of the
response letter state the same.

## 7. Independent reproduction of the combined R² (7 December 2026)

The original analysis script `run_04_reverse_MR_power.R` was re-run with a fresh
OpenGWAS token (the token embedded in the archived script had expired). Using
the same extraction (`ukb-b-16118`, p < 1 × 10⁻⁵, clumped) and the same formula
(R² = Σ 2β²·eaf·(1−eaf)), the re-run returned:

| Quantity | Archived | Re-run |
|---|---|---|
| CNSP instruments | 26 | 26 |
| Combined R² | 0.001152 | 0.001152382 |
| Mean / minimum F | 21.4 / 19.5 | 21.4 / 19.5 |
| Reverse IVW OR (p) | 1.025 (0.238) | 1.0252 (0.238) |
| Minimum detectable OR, 80% / 50% | 1.129 / 1.089 | 1.129 / 1.089 |
| Power at OR 1.1 / 1.2 | 59.2% / 98.7% | 59.2% / 98.7% |
| Harmonisation removal | rs4973076 | rs4973076 |

The missing per-variant output, `original_outputs/04_CNSP_instruments_R2_Fstat.csv`
(26 rows: SNP, beta, se, p, eaf, R², F), is now supplied. In that file
rs4973076 has R² = 3.9756 × 10⁻⁵ (3.45% of the total); the 25-variant total is
0.001112626. The re-run reproduces every archived quantity; it does not restore
a saved R session, which was never created. No primary-analysis estimate,
instrument set, figure or code file was changed, and no new MR hypothesis was
tested.


## 8. Observed-standard-error power basis (2026-12-10)

A further review identified that the Brion approximation exp(z/√(N·R²)), derived for a
standardized continuous outcome, was being applied to the binary GP-ANXD outcome as the
reported power basis. Its implied standard error, 1/√(N·R²) = 1/√(459,560 × 0.001112626)
= 0.0442 for the 25 harmonised variants, is about 2.1 times the observed fixed-effect IVW
standard error of 0.02105 taken directly from `original_outputs/04_reverse_MR_actual_results.csv`
(b = 0.024840, se = 0.021049, 25 SNPs). The discrepancy is the outcome-variance factor
omitted by the continuous-outcome approximation: solving √(K(1−K)) = 0.02105 × √(N·R²)
gives K(1−K) = 0.2266, of the order expected for a binary 0/1 outcome (~0.22).

From 7 December 2026 the reported minimum detectable odds ratios are therefore derived
from the observed standard error rather than from R²: MDE = exp(z × SE), with z = 2.8016
for 80% power and z = 1.9600 for 50% power at two-sided α = 0.05. This gives
**1.061 at 80% power and 1.042 at 50% power**. Because the observed standard error is a
property of the fitted estimator, this basis requires no assumption about the outcome
scale. The corresponding conclusion is stated in terms of the 95% CI: the interval
0.984–1.068 excludes reverse odds ratios above approximately 1.07, while smaller
effects remain compatible with the data.

The Brion values (1.129/1.089 for the 26-variant R² = 0.001152; 1.132/1.091 for the
25-variant R² = 0.001112626) remain reproducible from `code/04_reverse_MR_power_calculation.R`
and are retained as **disclosed conservative upper bounds only**. They are not the
reported power basis in any report layer. The combined R², the 3.45% contribution of
rs4973076 and the superseded 3.095 paragraph in the run log remain documented exactly as
before, since they answer the editor's separate questions about R² derivation and
instrument contribution. No primary estimate, instrument set, figure or mediation result
changes.
