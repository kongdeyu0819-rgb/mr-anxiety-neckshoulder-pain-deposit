#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reproduce the insomnia mediation proportion reported in the sixth revision.

The denominator is the primary-analysis total effect (OR 1.249, 95% CI
1.126-1.385, 40 genome-wide significant instruments, verify_estimates.log).
The two step coefficients are read from the archived step-specific CSV files.
A parametric bootstrap (200,000 draws, seed 20261207) resamples both step
coefficients and the total-effect log odds ratio. No internet access and no
individual-level data are required; all inputs ship with this deposit.

Run from any directory:
    python code/71_mediation_bootstrap.py
"""
import csv
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "original_outputs")


def ivw(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row["method"].startswith("Inverse variance weighted"):
                return float(row["b"]), float(row["se"]), int(row["nsnp"])
    raise ValueError("no IVW row in " + path)


# Step coefficients: read from archived outputs, no manual entry.
bXM, seXM, nXM = ivw(os.path.join(OUT, "06_ANXD_to_Insomnia_MR.csv"))
bMY, seMY, nMY = ivw(os.path.join(OUT, "06_Insomnia_to_CNSP_MR.csv"))

# Denominator: primary-analysis total effect, log-OR and its SE from the CI.
OR_XY = 1.249
bXY = math.log(OR_XY)
se_bXY = (math.log(1.385) - math.log(1.126)) / (2 * 1.96)

B = 200000
SEED = 20261207
random.seed(SEED)
xm = [random.gauss(bXM, seXM) for _ in range(B)]
my = [random.gauss(bMY, seMY) for _ in range(B)]
bxy = [random.gauss(bXY, se_bXY) for _ in range(B)]


def pct(sv, p):
    idx = p * (len(sv) - 1)
    lo, hi = int(math.floor(idx)), int(math.ceil(idx))
    if lo == hi:
        return sv[lo]
    return sv[lo] * (hi - idx) + sv[hi] * (idx - lo)


def ci(vals):
    s = sorted(vals)
    return pct(s, 0.025), pct(s, 0.5), pct(s, 0.975)


prod = bXM * bMY
prop = prod / bXY
se_prod = math.sqrt((bMY ** 2) * (seXM ** 2) + (bXM ** 2) * (seMY ** 2))
fixed = [(xm[i] * my[i]) / bXY for i in range(B)]
loA, medA, hiA = ci(fixed)
propag = [(xm[i] * my[i]) / bxy[i] for i in range(B)]
loB, medB, hiB = ci(propag)
delta_lo = prop - 1.96 * se_prod / bXY
delta_hi = prop + 1.96 * se_prod / bXY

L = []
A = L.append
A("=" * 78)
A("INSOMNIA MEDIATION - PRIMARY-ANALYSIS DENOMINATOR")
A("=" * 78)
A("DENOMINATOR (methodological basis)")
A("  OR_XY = 1.249 (95% CI 1.126-1.385), 40-SNP primary IVW")
A("  source = original_outputs/verify_estimates.log")
A("  log(OR_XY) = %.6f ; SE[log(OR_XY)] = %.6f (from printed CI)" % (bXY, se_bXY))
A("  legacy denominator 1.18 is NOT used (no methodological basis).")
A("")
A("INPUTS (from archived step-specific CSV, no manual entry)")
A("  X->M  b=%.6f  SE=%.6f  nSNP=%d" % (bXM, seXM, nXM))
A("  M->Y  b=%.6f  SE=%.6f  nSNP=%d" % (bMY, seMY, nMY))
A("  product = %.9f ; SE(product) = %.9f" % (prod, se_prod))
A("")
A("POINT ESTIMATE")
A("  proportion mediated = product / log(1.249) = %.2f%%" % (prop * 100))
A("")
A("PARAMETRIC BOOTSTRAP 95%% CI (%d draws, seed %d)" % (B, SEED))
A("  [A] denominator fixed      : %.2f%% to %.2f%%  (median %.2f%%)" % (loA * 100, hiA * 100, medA * 100))
A("  [B] denominator resampled  : %.2f%% to %.2f%%  (median %.2f%%)" % (loB * 100, hiB * 100, medB * 100))
A("      <- propagates total-effect uncertainty (reported value)")
A("  delta method (fixed denom) : %.2f%% to %.2f%%" % (delta_lo * 100, delta_hi * 100))
A("")
A("BOUNDARY")
A("  - step 1: 182 relaxed; step 2: 39 insomnia-specific (only step 2 is mediator-specific);")
A("    total effect: 40 strict-threshold; step-1/denominator threshold mismatch is a limitation.")
A("    All quantities are on the log-odds scale.")
A("  - steps and total effect share UK Biobank summary statistics, so covariance")
A("    is non-zero and cannot be estimated without individual-level data. The")
A("    interval is therefore approximate and reported as exploratory.")
A("=" * 78)
txt = "\n".join(L) + "\n"

# Save a machine-readable result next to the archived outputs.
dest = os.path.join(OUT, "mediation_bootstrap_result.txt")
with open(dest, "w", encoding="utf-8") as f:
    f.write(txt)
print(txt)
print("written:", dest)
