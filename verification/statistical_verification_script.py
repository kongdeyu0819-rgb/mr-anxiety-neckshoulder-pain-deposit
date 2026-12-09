# -*- coding: utf-8 -*-
"""
R6 statistical verification (2026-12-04).
Archived outputs are read-only. The script recomputes Wald p values from the
transcribed coefficients and printed intervals, checks the three df=39 Q rows,
independently reconstructs the corrected two-exposure MVMR from its 27-variant
input, and emits the delivered record verbatim from its frozen template. It is
not an independent full-field audit of every archived CSV. In the submission
package it refreshes the package outputs; in the public verification/ layout
it writes to reproduced_outputs/ beside verification/.

"""
import math, os, csv

AO = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.dirname(AO)
LAYOUT = os.path.basename(AO)
if LAYOUT == "analytical_outputs":
    OUTPUT_DIR = os.path.join(DEST, "_work")
    RECONCILIATION_OUT = os.path.join(AO, "p_value_reconciliation.csv")
    RECORD_OUT = os.path.join(DEST, "Statistical_Verification_Record.md")
    LOG_OUT = os.path.join(OUTPUT_DIR, "04_verification_numbers.txt")
elif LAYOUT == "verification":
    OUTPUT_DIR = os.path.join(DEST, "reproduced_outputs")
    RECONCILIATION_OUT = os.path.join(OUTPUT_DIR, "p_value_reconciliation.csv")
    RECORD_OUT = os.path.join(OUTPUT_DIR, "Statistical_Verification_Record.md")
    LOG_OUT = os.path.join(OUTPUT_DIR, "04_verification_numbers.txt")
else:
    raise RuntimeError("Expected the script inside analytical_outputs/ or verification/")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def two_sided_p(z):
    return math.erfc(abs(z) / math.sqrt(2))

def p_from_ci(orv, lo, hi):
    se = (math.log(hi) - math.log(lo)) / 3.92
    return two_sided_p(math.log(orv) / se), se

def chi2_sf_df39(x):
    """Chi-square survival function for df=39 using regularised upper gamma."""
    z = x / 2.0
    terms = sum(z ** (j - 0.5) / math.gamma(j + 0.5) for j in range(1, 20))
    return math.erfc(math.sqrt(z)) + math.exp(-z) * terms

# ---------------------------------------------------------------
# A. All MR-Egger rows produced with the "MR Egger (bootstrap)" procedure.
#    b, se, pval are transcribed verbatim from the archived CSV files.
# ---------------------------------------------------------------
EGGER = [
    # Relaxed-threshold MR-Egger was re-fitted with the standard WLS estimator
    # from the 182 archived variants (real_snp_data.csv), reproducing the
    # standard fit in real_mr_results.csv. The archived bootstrap slope/SE/p
    # are retained in p_arch/CI columns for provenance comparison only.
    ("Table S1, relaxed-threshold MR-Egger (standard re-fit)",
     "real_mr_results.csv", 182, 0.327750624226038, 0.130235352398683,
     0.0127, 1.388, 1.075, 1.791),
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
    ("Table 1", "Cochran's Q (IVW)", None, None, None, 0.220, "egger_wm_results.csv", "Q=45.5, df=39, Q_p archived; chi-square survival checked"),
    # Table S1 primary rows
    ("Table S1", "Primary IVW", 1.249, 1.126, 1.385, 2.53e-5, "verify_estimates.log", ""),
    ("Table S1", "Primary weighted median (standard re-fit)", 1.181, 1.014, 1.376, 0.033, "egger_wm_results.csv", ""),
    ("Table S1", "Primary MR-Egger (standard re-fit)", 1.439, 0.775, 2.671, 0.249, "egger_wm_results.csv", ""),
    ("Table S1", "Primary MR-Egger intercept (standard re-fit)", None, None, None, 0.649, "egger_wm_results.csv", ""),
    ("Table S1", "Primary Cochran's Q", None, None, None, 0.220, "egger_wm_results.csv", "Q=45.5, df=39, Q_p archived; chi-square survival checked"),
    # Table S1 relaxed rows
    ("Table S1", "Relaxed IVW", 1.190, 1.123, 1.261, 4.27e-9, "02_GPANXD_to_CNSP_MR_results.csv", ""),
    ("Table S1", "Relaxed weighted median", 1.215, 1.111, 1.328, 1.88e-5, "02_GPANXD_to_CNSP_MR_results.csv", ""),
    ("Table S1", "Relaxed weighted mode (historical)", 1.193, 0.877, 1.622, 0.263, "real_mr_results.csv", "182 instruments; b=0.176082714591095, se=0.156923410514946, archived p=0.263309091712177; source verified, not restored to the current IVW/weighted-median/MR-Egger table"),
    ("Table S1", "Relaxed MR-Egger intercept", None, None, None, 0.225, "run_log_02_03_06.txt", "also 01_严格阈值对比分析报告.md; verify_estimates.log gives 0.78"),
    ("Table S1", "Relaxed Cochran's Q", None, None, None, 0.066, "01_严格阈值对比分析报告.md", "reported Q=210.4, df=181; run_log_02_03_06.txt prints Q_pval=0.0703 without a Q statistic"),
    # Table S2
    ("Table S2", "GP-ANXD IVW", 1.190, 1.123, 1.261, 4.27e-9, "02_GPANXD_to_CNSP_MR_results.csv", ""),
    ("Table S2", "GP-ANXD weighted median", 1.215, None, None, 1.88e-5, "02_phenotype_comparison_summary.csv", "CI not printed in this summary"),
    ("Table S2", "PGC-MDD IVW", 1.019, 0.996, 1.043, 0.111, "02_MDD_to_CNSP_MR_results.csv", ""),
    ("Table S2", "PGC-MDD weighted median", 1.023, None, None, 0.188, "02_MDD_to_CNSP_MR_results.csv", "CI not printed in this summary"),
    ("Table S2", "PGC-MDD MR-Egger", 0.988, None, None, None, "02_MDD_to_CNSP_MR_results.csv", "OR only in Table S2; no slope CI/p reported"),
    ("Table S2", "PGC-MDD MR-Egger intercept", None, None, None, 0.484, "run_log_02_03_06.txt", "intercept p reported in Table S2"),
    # Table S3
    ("Table S3", "GP-ANXD direct effect (corrected MVMR)", 1.293, 0.962, 1.737, 0.088, "03_MVMR_results_summary.csv", "27 shared instruments; coefficients independently reconstructed below"),
    ("Table S3", "PGC-MDD direct effect (corrected MVMR)", 0.993, 0.946, 1.043, 0.778, "03_MVMR_results_summary.csv", "27 shared instruments; coefficients independently reconstructed below"),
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
    ("Table 3 / S6", "Cervicalgia IVW multiplicative random", 5.762, 1.806, 18.389, 0.00310, "07_cross_design_FinnGen_outcome_results.csv", "fixed point; residual-scale SE inflation"),
    ("Table S6", "Cervicalgia weighted median (standard)", 3.362, 0.938, 12.053, 0.0627, "07_cross_design_FinnGen_outcome_results.csv", "second-order ratio weights; 10,000 bootstrap draws; seed 20261209"),
    ("Table S6", "Cervicalgia MR-Egger slope (standard)", 20.209, 0.021, 19490.355, 0.391, "07_cross_design_FinnGen_outcome_results.csv", "oriented WLS; clipped residual-variance scaling"),
    ("Table S6", "Cervicalgia MR-Egger intercept (standard)", None, None, None, 0.716, "07_cross_design_FinnGen_outcome_results.csv", "intercept=-0.00844"),
    ("Table S6", "Cervicalgia Cochran's Q (IVW)", None, None, None, 0.001, "07_cross_design_FinnGen_outcome_results.csv", "Q=83.34, df=39; archived p=4.66e-5; chi-square checked"),
    ("Table 3 / S6", "Shoulder lesions IVW fixed", 1.886, 1.294, 2.748, 9.6e-4, "07_cross_design_FinnGen_outcome_results.csv", ""),
    ("Table 3 / S6", "Shoulder lesions IVW multiplicative random", 1.886, 1.083, 3.281, 0.0248, "07_cross_design_FinnGen_outcome_results.csv", "fixed point; residual-scale SE inflation"),
    ("Table S6", "Shoulder lesions weighted median (standard)", 1.818, 1.010, 3.274, 0.0462, "07_cross_design_FinnGen_outcome_results.csv", "second-order ratio weights; 10,000 bootstrap draws; seed 20261209"),
    ("Table S6", "Shoulder lesions MR-Egger slope (standard)", 0.0698, 0.00315, 1.545, 0.0921, "07_cross_design_FinnGen_outcome_results.csv", "oriented WLS; clipped residual-variance scaling"),
    ("Table S6", "Shoulder lesions MR-Egger intercept (standard)", None, None, None, 0.0342, "07_cross_design_FinnGen_outcome_results.csv", "intercept=0.02218; possible directional pleiotropy"),
    ("Table S6", "Shoulder lesions Cochran's Q (IVW)", None, None, None, 0.001, "07_cross_design_FinnGen_outcome_results.csv", "Q=84.43, df=39; archived p=3.41e-5; chi-square checked"),
    # Main text supplementary analyses
    ("Results / S2", "PGC-MDD phenotype comparison", 1.019, 0.996, 1.043, 0.111, "02_MDD_to_CNSP_MR_results.csv", ""),
    ("Results / S3", "GP-ANXD direct effect (corrected MVMR)", 1.293, 0.962, 1.737, 0.088, "03_MVMR_results_summary.csv", "27 shared instruments; coefficients independently reconstructed below"),
]

# Q provenance: all three Q/df/p triples are archived directly and checked
# against the chi-square survival function.
q_lines = []
with open(os.path.join(AO, "original_outputs", "egger_wm_results.csv"), encoding="utf-8", newline="") as f:
    qmap = {r["quantity"]: float(r["value"]) for r in csv.DictReader(f)}
q_items = [("Primary", qmap["Q_ivw"], int(qmap["Q_df"]), qmap["Q_p"])]
with open(os.path.join(AO, "original_outputs", "07_cross_design_FinnGen_outcome_results.csv"), encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        if row["method"] == "Cochran's Q (IVW)":
            q_items.append((row["outcome"], float(row["b"]), int(float(row["se"])), float(row["p"])))
for label, q, df, archived_p in q_items:
    if df != 39:
        raise RuntimeError("Unexpected Q df for " + label)
    derived = chi2_sf_df39(q)
    if abs(derived - archived_p) > 1e-10:
        raise RuntimeError("Archived Q_p differs from chi-square survival for " + label)
    q_lines.append("  %s: Q=%.12g df=%d archived_p=%.12g chi_square_sf=%.12g" %
                   (label, q, df, archived_p, derived))

# Historical relaxed-threshold weighted mode: verify the previously withdrawn
# printed row against the fifth archived output rather than claiming no source.
with open(os.path.join(AO, "original_outputs", "real_mr_results.csv"), encoding="utf-8", newline="") as f:
    real_mr_rows = list(csv.DictReader(f))
historical_mode = [r for r in real_mr_rows if r["method"] == "Weighted mode"]
if len(historical_mode) != 1:
    raise RuntimeError("Expected one historical weighted-mode row in real_mr_results.csv")
hm = historical_mode[0]
hm_or = math.exp(float(hm["b"]))
hm_lo = math.exp(float(hm["b"]) - 1.96 * float(hm["se"]))
hm_hi = math.exp(float(hm["b"]) + 1.96 * float(hm["se"]))
if not (int(hm["nsnp"]) == 182 and abs(hm_or - 1.1925367) < 1e-6
        and abs(hm_lo - 0.8767905) < 1e-6 and abs(hm_hi - 1.6219881) < 1e-6
        and abs(float(hm["pval"]) - 0.263309091712177) < 1e-15):
    raise RuntimeError("Historical weighted-mode source values do not match the disclosed row")
historical_mode_line = ("  real_mr_results.csv: n=182 OR=%.10g CI=%.10g-%.10g p=%.12g; "
                        "historical/provenance, not restored to current Table S1" %
                        (hm_or, hm_lo, hm_hi, float(hm["pval"])))

# Corrected MVMR: independently reconstruct the two-exposure no-intercept
# weighted least-squares fit from the 27 deposited variant-level records.
mvmr_path = os.path.join(AO, "original_outputs", "03_MVMR_input_data.csv")
with open(mvmr_path, encoding="utf-8", newline="") as f:
    mvmr_rows = list(csv.DictReader(f))
if len(mvmr_rows) != 27 or len({r["SNP"] for r in mvmr_rows}) != 27:
    raise RuntimeError("Corrected MVMR input must contain 27 unique variants")
x1 = [float(r["beta_gpanxd"]) for r in mvmr_rows]
x2 = [float(r["beta_mdd"]) for r in mvmr_rows]
y = [float(r["beta_out"]) for r in mvmr_rows]
w = [1.0 / float(r["se_out"]) ** 2 for r in mvmr_rows]
a = sum(wi * v * v for wi, v in zip(w, x1))
b = sum(wi * u * v for wi, u, v in zip(w, x1, x2))
c = sum(wi * v * v for wi, v in zip(w, x2))
d = sum(wi * v * yy for wi, v, yy in zip(w, x1, y))
e = sum(wi * v * yy for wi, v, yy in zip(w, x2, y))
det = a * c - b * b
beta = {"ukb-b-6991": (d * c - e * b) / det,
        "ieu-a-1187": (a * e - b * d) / det}
resid = [yy - beta["ukb-b-6991"] * u - beta["ieu-a-1187"] * v
         for yy, u, v in zip(y, x1, x2)]
sigma2 = sum(wi * rr * rr for wi, rr in zip(w, resid)) / (len(y) - 2)
se = {"ukb-b-6991": math.sqrt(sigma2 * c / det),
      "ieu-a-1187": math.sqrt(sigma2 * a / det)}
expected_nsnp = {
    "ukb-b-6991": sum(float(r["pval_gpanxd"]) < 5e-8 for r in mvmr_rows),
    "ieu-a-1187": sum(float(r["pval_mdd"]) < 5e-8 for r in mvmr_rows),
}
with open(os.path.join(AO, "original_outputs", "03_MVMR_results_summary.csv"), encoding="utf-8", newline="") as f:
    mvmr_summary = {r["id.exposure"]: r for r in csv.DictReader(f)}
mvmr_lines = []
for exposure_id in ("ukb-b-6991", "ieu-a-1187"):
    row = mvmr_summary[exposure_id]
    p_reconstructed = two_sided_p(beta[exposure_id] / se[exposure_id])
    if int(row["shared_instruments"]) != 27 or int(row["nsnp"]) != expected_nsnp[exposure_id]:
        raise RuntimeError("MVMR instrument counts disagree with variant-level input")
    for label, got, expected in (("b", float(row["b"]), beta[exposure_id]),
                                 ("se", float(row["se"]), se[exposure_id]),
                                 ("p", float(row["pval"]), p_reconstructed)):
        if abs(got - expected) > 1e-10:
            raise RuntimeError("MVMR %s %s differs from independent reconstruction" % (exposure_id, label))
    mvmr_lines.append("  %s: shared=27 exposure_specific_nsnp=%d b=%.12g se=%.12g p=%.12g" %
                      (exposure_id, expected_nsnp[exposure_id], beta[exposure_id],
                       se[exposure_id], p_reconstructed))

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
with open(RECONCILIATION_OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["location", "archived_file", "method_label", "nsnp", "b", "se",
                "p_as_archived", "p_two_sided_from_b_se", "p_two_sided_from_printed_CI",
                "p_now_reported", "OR", "CI_low", "CI_high", "action"])
    for r in egger_rows:
        if r["src"] == "real_mr_results.csv":
            # Standard WLS re-fit: the reported p is the two-sided t p from the
            # archived standard fit (df = n-2), not the normal approximation.
            w.writerow([r["loc"], r["src"], "MR Egger (standard WLS re-fit)", r["n"],
                        f"{r['b']:.10g}", f"{r['se']:.10g}", r["p_arch"],
                        f"{r['p_exact']:.4f}", f"{r['p_printed']:.4f}",
                        f"{r['p_arch']:.4f}", r["orv"], r["lo"], r["hi"],
                        "re-fitted with standard WLS from 182 archived variants; t-based p from archived standard fit; archived bootstrap slope 1.109 (p=0.132) retained for provenance only"])
        else:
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
with open(RECORD_OUT, "w", encoding="utf-8", newline="") as f:
    f.write(_record)
if LAYOUT == "analytical_outputs":
    # Keep the canonical package copy in step with the root-level delivery copy.
    with open(os.path.join(AO, "STATISTICAL_VERIFICATION_RECORD.md"), "w",
              encoding="utf-8", newline="") as f:
        f.write(_record)

# ---------------------------------------------------------------
# E. Internal numeric log
# ---------------------------------------------------------------
log = []
log.append("R6 VERIFICATION NUMBERS (internal log, 2026-12-04)")
log.append("")
log.append("Five MR-Egger rows (four archived bootstrap + one standard WLS re-fit); archived p vs two-sided p from b/se:")
for r in egger_rows:
    log.append(f"  {r['loc']:<42} archived={r['p_arch']:.3f}  from_printed_CI={r['p_printed']:.4f}"
               f"  from_b_se={r['p_exact']:.4f}  NEW={r['p_exact']:.3f}")
log.append("")
log.append("Cochran's Q provenance and chi-square checks:")
log.extend(q_lines)
log.append("")
log.append("Historical relaxed-threshold weighted-mode source check:")
log.append(historical_mode_line)
log.append("")
log.append("Corrected MVMR independently reconstructed from 27 variant-level records:")
log.extend(mvmr_lines)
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
with open(LOG_OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(log) + "\n")

print("\n".join(log))
