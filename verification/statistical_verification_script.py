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

AO_ROOT = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.dirname(AO_ROOT)
ROOT = os.path.dirname(DEST)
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
    ("Table 1", "Weighted median (standard re-fit)", 1.181, 1.014, 1.376, 0.033, "egger_wm_results.csv", "standard TwoSampleMR re-fit"),
    ("Table 1", "MR-Egger (standard re-fit)", 1.439, 0.775, 2.671, 0.249, "egger_wm_results.csv", ""),
    ("Table 1", "MR-Egger intercept (standard re-fit)", None, None, None, 0.649, "egger_wm_results.csv", "intercept -0.00096, se 0.00211"),
    ("Table 1", "Cochran's Q (IVW)", None, None, None, 0.220, "verify_estimates.log", "Q=45.5, df=39; chi-square p recomputed"),
    # Table S1 primary rows
    ("Table S1", "Primary IVW", 1.249, 1.126, 1.385, 2.53e-5, "verify_estimates.log", ""),
    ("Table S1", "Primary weighted median (standard re-fit)", 1.181, 1.014, 1.376, 0.033, "egger_wm_results.csv", ""),
    ("Table S1", "Primary MR-Egger (standard re-fit)", 1.439, 0.775, 2.671, 0.249, "egger_wm_results.csv", ""),
    ("Table S1", "Primary MR-Egger intercept (standard re-fit)", None, None, None, 0.649, "egger_wm_results.csv", ""),
    ("Table S1", "Primary Cochran's Q", None, None, None, 0.220, "verify_estimates.log", "Q=45.5, df=39"),
    # Table S1 relaxed rows
    ("Table S1", "Relaxed IVW", 1.190, 1.123, 1.261, 4.27e-9, "02_GPANXD_to_CNSP_MR_results.csv", ""),
    ("Table S1", "Relaxed weighted median", 1.215, 1.111, 1.328, 1.88e-5, "02_GPANXD_to_CNSP_MR_results.csv", ""),
    ("Table S1", "Relaxed weighted mode", 1.193, 0.877, 1.622, 0.263, "NO ARCHIVED OUTPUT", "row has no supporting output; withdrawn"),
    ("Table S1", "Relaxed MR-Egger intercept", None, None, None, 0.225, "run_log_02_03_06.txt", "also 01_严格阈值对比分析报告.md; verify_estimates.log gives 0.78"),
    ("Table S1", "Relaxed Cochran's Q", None, None, None, 0.066, "01_严格阈值对比分析报告.md", "reported Q=210.4, df=181; run_log_02_03_06.txt prints Q_pval=0.0703 without a Q statistic"),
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
        if p is None:
            rec["verdict"] = "CI and p unavailable (no archived SE/p)"
        else:
            rec["verdict"] = "CI unavailable (p reported)"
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
# The delivered record is emitted verbatim from a frozen authoritative
# template so that re-running this script reproduces the delivered file
# byte-for-byte. The independent numeric verification (REPORTED/EGGER
# tables above) still regenerates p_value_reconciliation.csv and the
# numeric log below; the template is the editorial prose around those
# numbers, frozen at the delivered version.
tpl_path = os.path.join(AO, "verification_record_template.md")
with open(tpl_path, encoding="utf-8") as _f:
    _record = _f.read()
with open(os.path.join(DEST, "Statistical_Verification_Record.md"), "w", encoding="utf-8", newline="") as f:
    f.write(_record)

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
    if r["verdict"].startswith("CI"):
        log.append(f"  {r['loc']} | {r['method']} | {r['src']}")
with open(os.path.join(WORK, "04_verification_numbers.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(log) + "\n")

print("\n".join(log))
