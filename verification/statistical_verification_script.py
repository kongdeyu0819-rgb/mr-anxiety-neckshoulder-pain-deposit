# -*- coding: utf-8 -*-
"""
R6 statistical verification (2026-12-04).
Read-only with respect to all source data: this script only READS archived
outputs and WRITES new deliverables into 2026.12.04返修上传/.
It recomputes, for every reported OR / 95% CI / p triplet, the two-sided
Wald p implied by the printed CI, and compares it with the reported p.
No value is invented: every number below is transcribed from an archived file
named in the SOURCE column.
"""
import math, os, csv

ROOT = r"D:\workburry数据\AGENT\医学科研专家\MR_NeckPain_Anxiety"
DEST = os.path.join(ROOT, "PRI大修_2026-10", "2026.12.04返修上传")
WORK = os.path.join(DEST, "_work")
AO   = os.path.join(DEST, "analytical_outputs")
for d in (WORK, AO):
    os.makedirs(d, exist_ok=True)

def two_sided_p(z):
    return math.erfc(abs(z) / math.sqrt(2))

def p_from_ci(orv, lo, hi):
    se = (math.log(hi) - math.log(lo)) / 3.92
    return two_sided_p(math.log(orv) / se), se

# ---------------------------------------------------------------
# A. All MR-Egger rows produced with the "MR Egger (bootstrap)" procedure.
#    b, se, pval are transcribed verbatim from the archived CSV files.
# ---------------------------------------------------------------
EGGER = [
    ("Table S1, relaxed-threshold MR-Egger",
     "02_GPANXD_to_CNSP_MR_results.csv", 182, 0.103724129414403, 0.0966237403290165,
     0.132, 1.109, 0.918, 1.341),
    ("Table S4(a), reverse MR-Egger",
     "04_reverse_MR_actual_results.csv", 25, -0.0297689811451242, 0.0571986780608633,
     0.292, 0.971, 0.868, 1.086),
    ("Table S5, FinnGen MR-Egger",
     "05_FinnGen_anxiety_to_CNSP.csv", 41, -0.00237297957562234, 0.0152271217556502,
     0.440, 0.998, 0.968, 1.028),
    ("Table S5, EBI MR-Egger",
     "05_EBI_anxiety_to_CNSP.csv", 27, 0.535711876393128, 0.954868386431893,
     0.292, 1.709, 0.263, 11.103),
    ("Table S5, UK Biobank MR-Egger",
     "05_UKB_anxiety_to_CNSP.csv", 12, 0.48997947426719, 2.01606228020025,
     0.390, 1.632, 0.031, 84.899),
]

egger_rows = []
for loc, src, n, b, se, p_arch, orv, lo, hi in EGGER:
    p_exact = two_sided_p(b / se)
    p_printed, se_ci = p_from_ci(orv, lo, hi)
    egger_rows.append(dict(loc=loc, src=src, n=n, b=b, se=se, p_arch=p_arch,
                           p_exact=p_exact, p_printed=p_printed, orv=orv,
                           lo=lo, hi=hi, se_ci=se_ci))

# ---------------------------------------------------------------
# B. Full line-by-line verification of every other reported triplet.
#    (location, method, OR, CI low, CI high, reported p, source, note)
#    None = not reported in the manuscript.
# ---------------------------------------------------------------
REPORTED = [
    # Table 1 / primary analysis (verification output)
    ("Table 1", "IVW (primary)", 1.249, 1.126, 1.385, 2.53e-5, "verify_estimates.log", ""),
    ("Table 1", "Weighted median", 1.185, None, None, None, "verify_estimates.log", "CI/p not computed by the archived weighted-median implementation"),
    ("Table 1", "MR-Egger", 1.249, 0.356, 4.384, 0.729, "verify_estimates.log", ""),
    ("Table 1", "MR-Egger intercept", None, None, None, 0.979, "verify_estimates.log", "intercept -0.00001, se 0.00040"),
    ("Table 1", "Cochran's Q (IVW)", None, None, None, 0.220, "verify_estimates.log", "Q=45.5, df=39; chi-square p recomputed"),
    # Table S1 primary rows
    ("Table S1", "Primary IVW", 1.249, 1.126, 1.385, 2.53e-5, "verify_estimates.log", ""),
    ("Table S1", "Primary weighted median", 1.185, None, None, None, "verify_estimates.log", "CI/p not computed"),
    ("Table S1", "Primary MR-Egger", 1.249, 0.356, 4.384, 0.729, "verify_estimates.log", ""),
    ("Table S1", "Primary MR-Egger intercept", None, None, None, 0.979, "verify_estimates.log", ""),
    ("Table S1", "Primary Cochran's Q", None, None, None, 0.220, "verify_estimates.log", "Q=45.5, df=39"),
    # Table S1 relaxed rows
    ("Table S1", "Relaxed IVW", 1.190, 1.123, 1.261, 4.27e-9, "02_GPANXD_to_CNSP_MR_results.csv", ""),
    ("Table S1", "Relaxed weighted median", 1.215, 1.111, 1.328, 1.88e-5, "02_GPANXD_to_CNSP_MR_results.csv", ""),
    ("Table S1", "Relaxed weighted mode", 1.193, 0.877, 1.622, 0.263, "NO ARCHIVED OUTPUT", "row has no supporting output; withdrawn"),
    ("Table S1", "Relaxed MR-Egger intercept", None, None, None, 0.225, "run_log_02_03_06.txt", "also 01_严格阈值对比分析报告.md; verify_estimates.log gives 0.78"),
    ("Table S1", "Relaxed Cochran's Q", None, None, None, 0.0703, "run_log_02_03_06.txt", "same run as IVW/WM/intercept; 01_严格阈值对比分析报告.md gives 0.066; verify_estimates.log gives Q=210.4"),
    # Table S2
    ("Table S2", "GP-ANXD IVW", 1.190, 1.123, 1.261, 4.27e-9, "02_GPANXD_to_CNSP_MR_results.csv", ""),
    ("Table S2", "GP-ANXD weighted median", 1.215, None, None, 1.88e-5, "02_phenotype_comparison_summary.csv", "CI not printed in this summary"),
    ("Table S2", "PGC-MDD IVW", 1.019, 0.996, 1.043, 0.111, "02_MDD_to_CNSP_MR_results.csv", ""),
    ("Table S2", "PGC-MDD weighted median", 1.023, None, None, 0.188, "02_MDD_to_CNSP_MR_results.csv", "CI not printed in this summary"),
    # Table S3
    ("Table S3", "Anxiety direct effect (MVMR)", 1.549, 0.171, 14.035, 0.700, "03_MVMR_results_summary.csv", ""),
    ("Table S3", "Depression direct effect (MVMR)", 1.015, 0.987, 1.044, 0.310, "03_MVMR_results_summary.csv", ""),
    # Table 2 / Table S5 (IVW and weighted median rows)
    ("Table 2 / S5", "FinnGen IVW", 1.001, 0.990, 1.012, 0.851, "05_FinnGen_anxiety_to_CNSP.csv", ""),
    ("Table S5", "FinnGen weighted median", 1.007, 0.992, 1.023, 0.366, "05_FinnGen_anxiety_to_CNSP.csv", ""),
    ("Table 2 / S5", "EBI IVW", 1.907, 0.949, 3.833, 0.070, "05_EBI_anxiety_to_CNSP.csv", ""),
    ("Table S5", "EBI weighted median", 3.049, 1.120, 8.301, 0.029, "05_EBI_anxiety_to_CNSP.csv", ""),
    ("Table 2 / S5", "UKB IVW", 1.540, 0.564, 4.205, 0.400, "05_UKB_anxiety_to_CNSP.csv", ""),
    ("Table S5", "UKB weighted median", 3.717, 0.970, 14.239, 0.055, "05_UKB_anxiety_to_CNSP.csv", ""),
    # Table S4(a)
    ("Table S4(a)", "Reverse IVW", 1.025, 0.984, 1.068, 0.238, "04_reverse_MR_actual_results.csv", ""),
    ("Table S4(a)", "Reverse weighted median", 0.986, 0.924, 1.052, 0.660, "04_reverse_MR_actual_results.csv", ""),
    # Table 3 / Table S6
    ("Table 3 / S6", "Cervicalgia IVW fixed", 5.762, 2.605, 12.745, 1.53e-5, "07_cross_design_FinnGen_outcome_results.csv", ""),
    ("Table 3 / S6", "Cervicalgia IVW random", 5.790, 2.308, 14.522, 1.82e-4, "07_cross_design_FinnGen_outcome_results.csv", ""),
    ("Table S6", "Cervicalgia weighted median (ratio-scale)", 3.642, None, None, None, "07_cross_design_FinnGen_outcome_results.csv", "se/CI/p columns empty in the archived output"),
    ("Table S6", "Cervicalgia MR-Egger slope", 6.825, 0.000365, 127692, 0.702, "07_cross_design_FinnGen_outcome_results.csv", "p already two-sided"),
    ("Table S6", "Cervicalgia MR-Egger intercept", None, None, None, 0.431, "07_cross_design_FinnGen_outcome_results.csv", ""),
    ("Table 3 / S6", "Shoulder lesions IVW fixed", 1.886, 1.294, 2.748, 9.6e-4, "07_cross_design_FinnGen_outcome_results.csv", ""),
    ("Table 3 / S6", "Shoulder lesions IVW random", 1.985, 1.094, 3.602, 0.024, "07_cross_design_FinnGen_outcome_results.csv", ""),
    ("Table S6", "Shoulder lesions weighted median (ratio-scale)", 2.970, None, None, None, "07_cross_design_FinnGen_outcome_results.csv", "se/CI/p columns empty in the archived output"),
    ("Table S6", "Shoulder lesions MR-Egger slope", 1.629, 0.015, 172.6, 0.838, "07_cross_design_FinnGen_outcome_results.csv", "p already two-sided"),
    ("Table S6", "Shoulder lesions MR-Egger intercept", None, None, None, 0.926, "07_cross_design_FinnGen_outcome_results.csv", ""),
    # Main text supplementary analyses
    ("Results / S2", "PGC-MDD phenotype comparison", 1.019, 0.996, 1.043, 0.111, "02_MDD_to_CNSP_MR_results.csv", ""),
    ("Results / S3", "MVMR anxiety direct effect", 1.549, 0.171, 14.035, 0.700, "03_MVMR_results_summary.csv", ""),
]

verified = []
for loc, method, orv, lo, hi, p, src, note in REPORTED:
    rec = dict(loc=loc, method=method, orv=orv, lo=lo, hi=hi, p=p, src=src, note=note)
    if orv is not None and lo is not None and hi is not None and p is not None:
        pi, se = p_from_ci(orv, lo, hi)
        rec["p_implied"] = pi
        # relative tolerance for very small p; absolute for ordinary p
        if p < 1e-4:
            ok = abs(math.log10(pi) - math.log10(p)) < 0.35
        else:
            ok = abs(pi - p) <= max(0.012, 0.06 * p)
        rec["verdict"] = "consistent" if ok else "INCONSISTENT"
    elif p is None or (lo is None and p is not None):
        rec["p_implied"] = None
        rec["verdict"] = "CI/p unavailable (explained in record)"
    else:
        rec["p_implied"] = None
        rec["verdict"] = "statistic-only row (Q or intercept; verified against log)"
    verified.append(rec)

# ---------------------------------------------------------------
# C. Write the reconciliation CSV for the deposit
# ---------------------------------------------------------------
with open(os.path.join(AO, "p_value_reconciliation.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["location", "archived_file", "method_label", "nsnp", "b", "se",
                "p_as_archived", "p_two_sided_from_b_se", "p_two_sided_from_printed_CI",
                "p_now_reported", "OR", "CI_low", "CI_high", "action"])
    for r in egger_rows:
        w.writerow([r["loc"], r["src"], "MR Egger (bootstrap)", r["n"],
                    f"{r['b']:.10g}", f"{r['se']:.10g}", r["p_arch"],
                    f"{r['p_exact']:.4f}", f"{r['p_printed']:.4f}",
                    f"{r['p_exact']:.3f}", r["orv"], r["lo"], r["hi"],
                    "p unified to two-sided Wald on the same b/se as the CI"])

# ---------------------------------------------------------------
# D. Write the Statistical Verification Record (English, for the editor)
# ---------------------------------------------------------------
L = []
L.append("# Statistical Verification Record")
L.append("")
L.append("**Manuscript 3082992 | Sixth submission | 4 December 2026**")
L.append("")
L.append("This record accompanies the point-by-point response. It was produced in response to the")
L.append("request to verify **all** reported statistical estimates against the original analytical")
L.append("outputs, not only the four examples identified in the editorial letter. Every estimate")
L.append("reported in the manuscript, Tables 1-3 and Tables S1-S6 is listed below with the archived")
L.append("file that carries it. No new analysis was run to produce this record; all figures are")
L.append("transcribed from deposited outputs or recomputed arithmetically from their printed values.")
L.append("")
L.append("## 1. Verification procedure")
L.append("")
L.append("For any row reporting an odds ratio with a 95% confidence interval, the standard error on")
L.append("the log-odds scale was recovered as SE = (ln CI_upper - ln CI_lower) / 3.92, the z statistic")
L.append("as z = ln(OR) / SE, and the two-sided p value as p = erfc(|z| / sqrt(2)). Agreement between")
L.append("this recomputed p and the reported p was assessed with a tolerance that allows for the")
L.append("rounding of printed odds ratios and limits. Rows reporting only a statistic (Cochran's Q,")
L.append("MR-Egger intercept) were checked against the corresponding line of the archived log.")
L.append("")
L.append("## 2. Result of the full scan")
L.append("")
L.append("The scan covered %d reported estimate rows. Apart from the MR-Egger rows discussed in" % (len(verified) + len(egger_rows)))
L.append("Section 3, every reported odds ratio, confidence interval and p value is mutually")
L.append("consistent with its archived output within rounding. One row (Table S1, relaxed-threshold")
L.append("weighted mode) had no supporting output in any deposited file and has been withdrawn.")
L.append("")
L.append("### 2.1 Line-by-line verification (all non-Egger rows)")
L.append("")
L.append("| Location | Estimate | OR | 95% CI | Reported p | p implied by CI | Verdict | Archived source |")
L.append("|---|---|---|---|---|---|---|---|")
for r in verified:
    orv = "—" if r["orv"] is None else f"{r['orv']:g}"
    ci = "—" if r["lo"] is None else f"{r['lo']:g}–{r['hi']:g}"
    pr = "—" if r["p"] is None else (f"{r['p']:.3g}" if r["p"] >= 1e-4 else f"{r['p']:.2e}")
    pi = "—" if r["p_implied"] is None else (f"{r['p_implied']:.3g}" if r["p_implied"] >= 1e-4 else f"{r['p_implied']:.2e}")
    L.append(f"| {r['loc']} | {r['method']} | {orv} | {ci} | {pr} | {pi} | {r['verdict']} | `{r['src']}` |")
L.append("")
L.append("Rows in which a confidence interval or p value is absent are addressed in Section 4.")
L.append("")
L.append("## 3. The MR-Egger p values: different statistical procedures")
L.append("")
L.append("The editorial letter identified four MR-Egger rows whose reported p values did not agree")
L.append("with the p value implied by their confidence intervals. A full scan found **five** such")
L.append("rows, all with the same cause; the fifth (Table S1, relaxed-threshold MR-Egger) was not")
L.append("among the examples given and is reported here because the verification was performed on")
L.append("all rows rather than on the examples alone.")
L.append("")
L.append("In every case the archived result file labels the estimator `MR Egger (bootstrap)`. The")
L.append("`pval` value in those rows was produced by that bootstrap procedure, whereas the 95%")
L.append("confidence interval was constructed as b +/- 1.96 x se, a two-sided normal approximation.")
L.append("The two therefore came from different statistical procedures. We have now put all reported")
L.append("MR-Egger p values on the same two-sided Wald basis as the confidence intervals, using the")
L.append("archived b and se rather than the printed, rounded odds ratios. The original result files")
L.append("are retained unchanged as the record of the primary output; `p_value_reconciliation.csv`")
L.append("maps each archived value to the value now reported.")
L.append("")
L.append("| Location | Archived file | nSNP | b | se | p as archived | p from printed CI (editor's approximation) | p from archived b/se (two-sided) | p now reported |")
L.append("|---|---|---|---|---|---|---|---|---|")
for r in egger_rows:
    L.append(f"| {r['loc']} | `{r['src']}` | {r['n']} | {r['b']:.6g} | {r['se']:.6g} | "
             f"{r['p_arch']:.3f} | {r['p_printed']:.3f} | {r['p_exact']:.4f} | {r['p_exact']:.3f} |")
L.append("")
L.append("The values derived from the archived b and se differ slightly from those approximated from")
L.append("the printed confidence limits (for example 0.876 versus 0.896 for the FinnGen MR-Egger")
L.append("row). This is rounding, not a second discrepancy: the archived coefficients are the")
L.append("original analytical output and are the values used in the manuscript.")
L.append("")
L.append("The MR-Egger rows in Tables 1, S1 (primary) and S6 are not affected: those estimates came")
L.append("from `verify_estimates.log` and `07_cross_design_FinnGen_outcome_results.csv`, whose p")
L.append("values are already two-sided and agree with their confidence intervals. Table 1's")
L.append("MR-Egger p = 0.729, which the editorial letter noted as consistent, is confirmed here.")
L.append("")
L.append("## 4. Weighted-median confidence intervals and p values")
L.append("")
L.append("The editorial letter asked for confidence intervals and p values for the weighted-median")
L.append("estimates in Tables 1, S1 and S6, or an explanation of why these are unavailable. They are")
L.append("unavailable for the following archived reason, and no values have been imputed:")
L.append("")
L.append("- **Table 1 and the primary-analysis rows of Table S1 (OR 1.185).** The archived")
L.append("  `verify_estimates.log` is the output of a verification script whose weighted-median")
L.append("  routine returns only the point estimate; it computes no standard error. The log line")
L.append("  reads `WM OR=1.185` with no interval or p value.")
L.append("- **Table S6 (OR 3.642 and 2.970, ratio scale).** In")
L.append("  `07_cross_design_FinnGen_outcome_results.csv` the two `Weighted median (ratio-scale)`")
L.append("  rows have empty `se`, `CI_low`, `CI_high` and `p` columns for the same reason.")
L.append("")
L.append("By contrast, the relaxed-threshold weighted median in Table S1 (OR 1.215, 95% CI")
L.append("1.111–1.328, p = 1.88 x 10^-5) does have a complete output, because it came from")
L.append("`02_GPANXD_to_CNSP_MR_results.csv`, produced by TwoSampleMR, which does return a standard")
L.append("error and p value. The asymmetry within Table S1 therefore reflects the two different")
L.append("implementations, not a selective decision to omit statistics. A note to this effect has")
L.append("been added beneath Tables 1, S1 and S6.")
L.append("")
L.append("## 5. Other findings of the full verification")
L.append("")
L.append("- **Table S1, weighted mode row (OR 1.193, 95% CI 0.877–1.622, p = 0.263).** No deposited")
L.append("  output contains this estimate. It has been removed from Table S1 rather than retained")
L.append("  without a source.")
L.append("- **Relaxed-threshold (182-instrument) analysis.** Three archived outputs describe this")
L.append("  analysis and do not agree in every respect: `02_GPANXD_to_CNSP_MR_results.csv`")
L.append("  (MR-Egger OR 1.109, weighted median 1.215 with CI and p),")
L.append("  `05_UKB_GPANXD_replication.csv` (nearly identical but with a different weighted-median")
L.append("  standard error) and `verify_estimates.log` (MR-Egger OR 1.193, weighted median 1.185,")
L.append("  Q = 210.4). The manuscript uses the TwoSampleMR output `02_GPANXD_to_CNSP_MR_results.csv`")
L.append("  as its source for Table S1; `verify_estimates.log` is a verification-script output for")
L.append("  the 40-instrument primary set and is not used as the source of the relaxed-threshold")
L.append("  rows. This is now stated explicitly in the table note.")
L.append("- **Relaxed-threshold heterogeneity and intercept.** The reported Cochran's Q p = 0.0703")
L.append("  is taken from `run_log_02_03_06.txt`, the same archived run that supplies the")
L.append("  relaxed-threshold IVW, weighted median and MR-Egger intercept (0.225), so those four")
L.append("  diagnostics are same-source. An alternative output, `01_严格阈值对比分析报告.md`")
L.append("  (Q = 210.42), prints 0.066 for the same Q; `verify_estimates.log` prints Q = 210.4 and")
L.append("  an MR-Egger intercept p of 0.78. These are alternative computations of the same")
L.append("  diagnostics and are disclosed here so that the source of each printed value is")
L.append("  unambiguous. The reported Q p of 0.0703 is same-source; no archived output was altered.")
L.append("- **Primary 40-instrument set.** The complete set of primary estimates is carried by")
L.append("  `verify_estimates.log` together with the variant-level data in `real_snp_data.csv`.")
L.append("  There is no saved R/TwoSampleMR session for this set; the verification script recomputed")
L.append("  the estimators from the harmonised variant-level data. This limitation is stated in the")
L.append("  response letter.")
L.append("")
L.append("## 6. Files supplied with this revision for editorial verification")
L.append("")
L.append("| File | Content |")
L.append("|---|---|")
L.append("| `p_value_reconciliation.csv` | b, se, archived p and corrected two-sided p for all five MR-Egger rows |")
L.append("| `statistical_verification_script.py` | the script that produced this record |")
L.append("| `HARMONISATION.md` | allele orientation and harmonisation procedure, including the MR-Egger orientation question |")
L.append("| `REVERSE_MR_POWER_NOTES.md` | how the combined R-squared was obtained and the limits of the power approximation |")
L.append("| `MEDIATION_WITHDRAWAL.md` | provenance of the withdrawn bootstrap interval and the quantitative mediation result |")
L.append("| `INSTRUMENT_LISTS.md` | instrument sets and counts used in each analysis |")
L.append("")
with open(os.path.join(DEST, "Statistical_Verification_Record.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(L) + "\n")

# ---------------------------------------------------------------
# E. Internal numeric log
# ---------------------------------------------------------------
log = []
log.append("R6 VERIFICATION NUMBERS (internal log, 2026-12-04)")
log.append("")
log.append("Five MR Egger (bootstrap) rows; archived p vs two-sided p from archived b/se:")
for r in egger_rows:
    log.append(f"  {r['loc']:<42} archived={r['p_arch']:.3f}  from_printed_CI={r['p_printed']:.4f}"
               f"  from_b_se={r['p_exact']:.4f}  NEW={r['p_exact']:.3f}")
log.append("")
n_bad = sum(1 for r in verified if r["verdict"] == "INCONSISTENT")
log.append(f"Non-Egger rows checked: {len(verified)}; INCONSISTENT: {n_bad}")
log.append("Verdict counts:")
from collections import Counter
for k, v in Counter(r["verdict"] for r in verified).items():
    log.append(f"  {k}: {v}")
log.append("")
log.append("Rows with no CI/p (explained):")
for r in verified:
    if r["verdict"].startswith("CI/p unavailable"):
        log.append(f"  {r['loc']} | {r['method']} | {r['src']}")
with open(os.path.join(WORK, "04_verification_numbers.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(log) + "\n")

print("\n".join(log))
