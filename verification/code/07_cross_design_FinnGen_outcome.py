# -*- coding: utf-8 -*-
"""Standard cross-design MR using GP-ANXD instruments and FinnGen R12 outcomes.

The script harmonises the 40 primary instruments, exports variant-level input,
and fits IVW, a second-order weighted median with fixed-seed Gaussian-
perturbation bootstrap, and exposure-oriented MR-Egger with 1/SE(outcome)^2
weights and clipped residual-variance scaling. No network access is needed.
Set MR_FINNGEN_DIR to a directory containing real_snp_data.csv and
finngen_outcomes/finngen_R12_M13_CERVICALGIA.gz plus M13_SHOULDER.gz.
"""
import io, sys, gzip, csv, os, math, random, platform

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
BASE = os.environ.get("MR_FINNGEN_DIR", os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "original_outputs")))
INSTR = os.path.join(BASE, "real_snp_data.csv")
OUTCOMES = {
    "M13_CERVICALGIA": os.path.join(BASE, "finngen_outcomes", "finngen_R12_M13_CERVICALGIA.gz"),
    "M13_SHOULDER": os.path.join(BASE, "finngen_outcomes", "finngen_R12_M13_SHOULDER.gz"),
}
OUT = os.path.join(BASE, "07_cross_design_FinnGen_harmonised.csv")
RESULTS_OUT = os.path.join(BASE, "07_cross_design_FinnGen_outcome_results.csv")
LOG_OUT = os.path.join(BASE, "07_cross_design_standard_refit_log.txt")
SESSION_OUT = os.path.join(BASE, "07_cross_design_standard_refit_session.txt")
SEED = 20261209
NBOOT = 10000

keep = []
with open(INSTR, encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["mr_keep"] != "TRUE" or row.get("ambiguous", "TRUE") == "TRUE":
            continue
        if float(row["pval.exposure"]) >= 5e-8:
            continue
        keep.append({
            "SNP": row["SNP"],
            "beta_exposure": float(row["beta.exposure"]),
            "se_exposure": float(row["se.exposure"]),
            "ea": row["effect_allele.exposure"].upper(),
            "oa": row["other_allele.exposure"].upper(),
            "eaf_exposure": float(row["eaf.exposure"]),
        })
if len(keep) != 40:
    raise RuntimeError("Expected 40 non-ambiguous primary instruments; got %d" % len(keep))

def load_finngen(path, wanted):
    index = {}
    with gzip.open(path, "rt") as f:
        header = f.readline().rstrip("\n").lstrip("#").split("\t")
        col = {c: i for i, c in enumerate(header)}
        for line in f:
            p = line.rstrip("\n").split("\t")
            rsid = p[col["rsids"]].split(",")[0]
            if rsid in wanted:
                index[rsid] = {
                    "ref": p[col["ref"]].upper(), "alt": p[col["alt"]].upper(),
                    "beta": float(p[col["beta"]]), "se": float(p[col["sebeta"]]),
                    "pval": float(p[col["pval"]]), "af_alt": float(p[col["af_alt"]]),
                }
    return index

def complement(a):
    return {"A": "T", "T": "A", "C": "G", "G": "C"}.get(a, a)

def harmonise(instruments, finn):
    pairs = []
    for k in instruments:
        rec = finn.get(k["SNP"])
        if rec is None:
            continue
        ea, oa = k["ea"], k["oa"]
        fa, foa = rec["alt"], rec["ref"]
        beta_o = rec["beta"]
        if {ea, oa} == {fa, foa}:
            if ea != fa:
                beta_o = -beta_o
        elif {complement(ea), complement(oa)} == {fa, foa}:
            ea, oa = complement(ea), complement(oa)
            if ea != fa:
                beta_o = -beta_o
        else:
            continue
        if ea == complement(oa):
            eaf_o = 1 - rec["af_alt"] if ea != fa else rec["af_alt"]
            if 0.42 < eaf_o < 0.58 and 0.42 < k["eaf_exposure"] < 0.58:
                continue
        pairs.append({
            "SNP": k["SNP"], "beta_exposure": k["beta_exposure"],
            "se_exposure": k["se_exposure"], "beta_outcome": beta_o,
            "se_outcome": rec["se"], "p_outcome": rec["pval"],
        })
    return pairs

def p_z(z):
    return math.erfc(abs(z) / math.sqrt(2.0))

def chi2_sf_df39(x):
    z = x / 2.0
    terms = sum(z ** (j - 0.5) / math.gamma(j + 0.5) for j in range(1, 20))
    return math.erfc(math.sqrt(z)) + math.exp(-z) * terms

def weighted_median(ratios, weights):
    ordered = sorted(zip(ratios, weights), key=lambda x: x[0])
    total = sum(w for _, w in ordered)
    cumulative = 0.0
    centred = []
    for ratio, weight in ordered:
        cumulative += weight
        centred.append((cumulative - 0.5 * weight) / total)
    below = max(i for i, value in enumerate(centred) if value < 0.5)
    return (ordered[below][0] + (ordered[below + 1][0] - ordered[below][0]) *
            (0.5 - centred[below]) / (centred[below + 1] - centred[below]))

def fit_models(pairs, seed):
    oriented = []
    for p in pairs:
        sign = -1.0 if p["beta_exposure"] < 0 else 1.0
        oriented.append((abs(p["beta_exposure"]), sign * p["beta_outcome"],
                         p["se_exposure"], p["se_outcome"]))
    bx, by, sx, sy = [list(x) for x in zip(*oriented)]
    n = len(bx)
    w = [1.0 / s ** 2 for s in sy]
    den = sum(b ** 2 * wi for b, wi in zip(bx, w))
    bf = sum(b * y * wi for b, y, wi in zip(bx, by, w)) / den
    sf = math.sqrt(1.0 / den)
    q = sum(((y - bf * b) / s) ** 2 for b, y, s in zip(bx, by, sy))
    df = n - 1
    sigma2 = q / df
    # Multiplicative random-effects IVW retains the fixed-effect point estimate
    # and inflates its standard error by max(1, sqrt(Q/df)); it does not reweight.
    br = bf
    sr = sf * max(1.0, math.sqrt(sigma2))

    ratios = [y / b for b, y in zip(bx, by)]
    variances = [s ** 2 / b ** 2 + y ** 2 * xse ** 2 / b ** 4
                 for b, y, s, xse in zip(bx, by, sy, sx)]
    wm_weights = [1.0 / v for v in variances]
    bwm = weighted_median(ratios, wm_weights)
    rng = random.Random(seed)
    boot = []
    for _ in range(NBOOT):
        sim_bx = [rng.gauss(b, s) for b, s in zip(bx, sx)]
        sim_by = [rng.gauss(y, s) for y, s in zip(by, sy)]
        boot.append(weighted_median([y / b for b, y in zip(sim_bx, sim_by)], wm_weights))
    mean_boot = sum(boot) / NBOOT
    swm = math.sqrt(sum((b - mean_boot) ** 2 for b in boot) / (NBOOT - 1))

    s0, s1 = sum(w), sum(wi * b for wi, b in zip(w, bx))
    s2 = sum(wi * b * b for wi, b in zip(w, bx))
    t0 = sum(wi * y for wi, y in zip(w, by))
    t1 = sum(wi * b * y for wi, b, y in zip(w, bx, by))
    determinant = s0 * s2 - s1 * s1
    intercept = (t0 * s2 - s1 * t1) / determinant
    slope = (s0 * t1 - s1 * t0) / determinant
    sig2_egger = sum(wi * (y - intercept - slope * b) ** 2
                     for wi, b, y in zip(w, bx, by)) / (n - 2)
    scale = max(1.0, sig2_egger)
    se_intercept = math.sqrt(scale * s2 / determinant)
    se_slope = math.sqrt(scale * s0 / determinant)
    return {
        "IVW (fixed effects)": (bf, sf, p_z(bf / sf)),
        "IVW (random effects)": (br, sr, p_z(br / sr)),
        "Weighted median (standard)": (bwm, swm, p_z(bwm / swm)),
        "MR-Egger slope (standard)": (slope, se_slope, p_z(slope / se_slope)),
        "MR-Egger intercept (standard)": (intercept, se_intercept, p_z(intercept / se_intercept)),
        "Cochran's Q (IVW)": (q, float(df), chi2_sf_df39(q)),
        "egger_sigma": math.sqrt(sig2_egger),
    }

rows = []
results = []
log_lines = [
    "Standard cross-design MR re-fit",
    "Python standard-library implementation; seed=%d; weighted-median bootstrap=%d" % (SEED, NBOOT),
    "Exposure coefficients oriented to bx>0; matching outcome coefficients sign-flipped.",
    "MR-Egger weights 1/SE(outcome)^2 with clipped residual-variance scaling.",
    "Random-effects IVW uses the fixed-effect estimate with multiplicative residual-scale SE inflation.",
    "Weighted median uses second-order ratio weights and Gaussian-perturbation bootstrap.",
    "Effect-estimate p values are two-sided Wald z tests; Q p values are chi-square.",
]
expected_fixed = {"M13_CERVICALGIA": 1.7513473911741906,
                  "M13_SHOULDER": 0.6342998849313823}
for outcome, path in OUTCOMES.items():
    if not os.path.isfile(path):
        raise FileNotFoundError(path)
    finn = load_finngen(path, {k["SNP"] for k in keep})
    pairs = harmonise(keep, finn)
    if len(pairs) != 40:
        raise RuntimeError("%s: expected 40 harmonised variants; got %d" % (outcome, len(pairs)))
    for p in pairs:
        rows.append({"outcome": outcome, **p})
    fits = fit_models(pairs, SEED)
    if abs(fits["IVW (fixed effects)"][0] - expected_fixed[outcome]) >= 1e-10:
        raise RuntimeError(outcome + ": IVW changed unexpectedly")
    log_lines.extend(["", outcome, "Harmonised variants: 40"])
    for method in ("IVW (fixed effects)", "IVW (random effects)",
                   "Weighted median (standard)", "MR-Egger slope (standard)"):
        b, se, pval = fits[method]
        results.append({"outcome": outcome, "method": method, "nsnp": 40,
                        "b": b, "se": se, "OR": math.exp(b),
                        "CI_low": math.exp(b - 1.96 * se),
                        "CI_high": math.exp(b + 1.96 * se), "p": pval})
        log_lines.append("%s: b=%.12f se=%.12f OR=%.9f CI=%.9f-%.9f p=%.12g" %
                         (method, b, se, math.exp(b), math.exp(b - 1.96 * se),
                          math.exp(b + 1.96 * se), pval))
    for method in ("MR-Egger intercept (standard)", "Cochran's Q (IVW)"):
        b, se, pval = fits[method]
        results.append({"outcome": outcome, "method": method, "nsnp": 40,
                        "b": b, "se": se, "OR": "", "CI_low": "", "CI_high": "", "p": pval})
        log_lines.append("%s: b=%.12f se=%.12f p=%.12g" % (method, b, se, pval))
    log_lines.append("Egger residual sigma=%.9f" % fits["egger_sigma"])

with open(OUT, "w", newline="", encoding="utf-8") as f:
    fields = ["outcome", "SNP", "beta_exposure", "se_exposure",
              "beta_outcome", "se_outcome", "p_outcome"]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader(); writer.writerows(rows)
with open(RESULTS_OUT, "w", newline="", encoding="utf-8") as f:
    fields = ["outcome", "method", "nsnp", "b", "se", "OR", "CI_low", "CI_high", "p"]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader(); writer.writerows(results)
with open(LOG_OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(log_lines) + "\n")
with open(SESSION_OUT, "w", encoding="utf-8") as f:
    f.write("Python %s\nPlatform %s\nSeed %d\nBootstrap draws %d\n" %
            (sys.version.replace("\n", " "), platform.platform(), SEED, NBOOT))
print("\n".join(log_lines))
print("Saved:", OUT)
print("Saved:", RESULTS_OUT)

