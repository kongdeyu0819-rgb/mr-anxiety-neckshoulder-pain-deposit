# -*- coding: utf-8 -*-
"""Regenerate Figures 1-3 and Supplementary Figure S1 for the revised manuscript.
Primary instrument set: 40 genome-wide significant (p<5e-8), non-ambiguous variants.
Outputs: PNG (review) + TIFF 300dpi (submission) in <package>/figures/ (resolved relative to this script).
"""
import io, sys, csv, math, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))              # .../code
DATA_DIR = os.path.normpath(os.path.join(HERE, "..", "original_outputs"))
DATA = os.path.join(DATA_DIR, "real_snp_data.csv")
OUT = os.environ.get("MR_FIGURE_OUT", os.path.normpath(os.path.join(HERE, "..", "..", "figures")))
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "Arial",
    "font.size": 10,
    "axes.linewidth": 0.8,
    "axes.labelsize": 11,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "legend.fontsize": 9,
    "figure.dpi": 150,
})

# ---------- data ----------
snps = []
with open(DATA, encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["mr_keep"] != "TRUE":
            continue
        if float(row["pval.exposure"]) >= 5e-8:
            continue
        snps.append({
            "SNP": row["SNP"],
            "bx": float(row["beta.exposure"]), "sx": float(row["se.exposure"]),
            "by": float(row["beta.outcome"]), "sy": float(row["se.outcome"]),
        })
print(f"instruments: {len(snps)}")

bx = np.array([s["bx"] for s in snps]); sx = np.array([s["sx"] for s in snps])
by = np.array([s["by"] for s in snps]); sy = np.array([s["sy"] for s in snps])

# ---------- estimators ----------
def ivw(bx, by, sy):
    b = np.sum(bx*by/sy**2)/np.sum(bx**2/sy**2)
    return b, math.sqrt(1/np.sum(bx**2/sy**2))

def egger(bx, by, sy):
    w = np.abs(bx)/sy**2
    mx = np.sum(bx*w)/np.sum(w); my = np.sum(by*w)/np.sum(w)
    sxx = np.sum((bx-mx)**2*w); sxy = np.sum((bx-mx)*(by-my)*w)
    slope = sxy/sxx; ic = my - slope*mx
    return slope, ic

def wm(bx, by, sy):
    order = np.argsort(by/bx)
    w = 1/sy[order]**2; theta = (by/bx)[order]
    cum = np.cumsum(w); tot = w.sum()
    return theta[np.searchsorted(cum, tot/2)]

# Orient instruments to the exposure-increasing allele before secondary fits.
# IVW is invariant to a simultaneous sign flip of bx and by; MR-Egger and the
# weighted median are fitted on the oriented coefficients, matching the standard
# TwoSampleMR re-fit recorded in egger_wm_results.csv.
orient = np.where(bx < 0, -1.0, 1.0)
bx_o, by_o = bx * orient, by * orient

def egger_std(bx, by, sy):
    w = 1/sy**2
    mx = np.sum(bx*w)/np.sum(w); my = np.sum(by*w)/np.sum(w)
    sxx = np.sum((bx-mx)**2*w); sxy = np.sum((bx-mx)*(by-my)*w)
    slope = sxy/sxx; ic = my - slope*mx
    return slope, ic

b_ivw, se_ivw = ivw(bx, by, sy)
b_eg, ic_eg = egger_std(bx_o, by_o, sy)   # standard: oriented, 1/sy^2, residual-scaled slope b
# Weighted-median slope is the standard TwoSampleMR re-fit, read from the
# archived output so the plotted line is reproducible from the deposit.
_WM_CSV = os.path.join(DATA_DIR, "egger_wm_results.csv")
with open(_WM_CSV, encoding="utf-8") as _f:
    _wm_vals = {r["quantity"]: float(r["value"]) for r in csv.DictReader(_f)}
b_wm = _wm_vals["wm_b"]                       # 0.1663441736275; log-OR, CI/p in egger_wm_results.csv
print(f"IVW={math.exp(b_ivw):.3f}, Egger={math.exp(b_eg):.3f}, WM={math.exp(b_wm):.3f}")

C = {"ivw": "#1A5276", "egger": "#B03A2E", "wm": "#1E8449", "pt": "#5D6D7E"}

def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".png"), bbox_inches="tight")
    fig.savefig(os.path.join(OUT, name + ".tiff"), dpi=300, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    print("saved", name)

# ---------- Figure 1: study design ----------
fig, ax = plt.subplots(figsize=(7.2, 4.6))
ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(0, 6.4)

def box(x, y, w, h, text, fc, fontsize=9, weight="normal"):
    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=fc, edgecolor="#2C3E50", lw=0.9, zorder=2))
    ax.text(x+w/2, y+h/2, text, ha="center", va="center", fontsize=fontsize, weight=weight, zorder=3)

def arrow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color="#2C3E50", lw=1.0))

box(2.6, 5.4, 4.8, 0.85, "Exposure: GP-ANXD (UKB, n=459,560)\nOutcome: CNSP (UKB, n=105,396)", "#D6EAF8", 9.5, "bold")
box(0.25, 3.9, 2.9, 1.0, "Primary forward MR\n40 genome-wide SNPs\n(p<5e-8, mean F=37.9)", "#FDF2E9")
box(3.55, 3.9, 2.9, 1.0, "Sensitivity MR\n182 SNPs (p<1e-5)", "#FDF2E9")
box(6.85, 3.9, 2.9, 1.0, "Sensitivity analyses\nEgger, PRESSO, Q,\nleave-one-out", "#FDF2E9")
box(0.25, 2.05, 4.55, 1.15, "Exposure-side analyses\nFinnGen anxiety, EBI anxiety,\nUKB anxiety/panic  →  CNSP", "#EAF2F8")
box(5.2, 2.05, 4.55, 1.15, "Exploratory outcome-side\ncross-design analysis\nGP-ANXD instruments → FinnGen R12\ncervicalgia & shoulder lesions", "#EAF2F8", 8.2)
box(0.25, 0.45, 2.9, 1.0, "Exploratory mediation MR\ninsomnia, CRP, BMI", "#F4ECF7")
box(3.55, 0.45, 2.9, 1.0, "Reverse MR +\nformal power calculation", "#F4ECF7")
box(6.85, 0.45, 2.9, 1.0, "Supplementary\nMVMR and\nphenotype comparison", "#F4ECF7", 8.5)

def seg(x1, y1, x2, y2, head=False):
    """Orthogonal connector segment; arrowhead only on the final segment."""
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>" if head else "-", color="#2C3E50", lw=1.0))

arrow(3.6, 5.4, 1.7, 4.95); arrow(5.0, 5.4, 5.0, 4.95); arrow(6.4, 5.4, 8.3, 4.95)
# primary -> exposure-side replication (straight down)
seg(1.7, 3.9, 1.7, 3.2, head=True)
# primary -> outcome-side cross-design (elbow through corridor y=3.6)
seg(2.9, 3.9, 2.9, 3.6); seg(2.9, 3.6, 7.4, 3.6); seg(7.4, 3.6, 7.4, 3.2, head=True)
# corridor down the gap between the two replication boxes (x=5.0) to row 4
seg(5.0, 3.9, 5.0, 1.9)
seg(5.0, 1.9, 1.7, 1.9); seg(1.7, 1.9, 1.7, 1.45, head=True)          # -> mediation
seg(5.0, 1.9, 5.0, 1.45, head=True)                                    # -> reverse MR
seg(5.0, 1.9, 8.3, 1.9); seg(8.3, 1.9, 8.3, 1.45, head=True)          # -> supplementary
save(fig, "Figure 1 study design")

# ---------- Figure 2: scatter (oriented to exposure-increasing allele) ----------
fig, ax = plt.subplots(figsize=(5.4, 4.6))
ax.errorbar(bx_o, by_o, xerr=1.96*sx, yerr=1.96*sy, fmt="o", ms=3.6, mfc=C["pt"], mec="white",
            mew=0.5, ecolor="#AEB6BF", elinewidth=0.7, capsize=0, zorder=2)
xs = np.linspace(bx_o.min()*0.9, bx_o.max()*1.05, 100)
ax.plot(xs, b_ivw*xs, color=C["ivw"], lw=1.8, label=f"IVW (OR={math.exp(b_ivw):.2f})", zorder=3)
ax.plot(xs, b_eg*xs + ic_eg, color=C["egger"], lw=1.4, ls="--", label=f"MR-Egger (OR={math.exp(b_eg):.2f})", zorder=3)
ax.plot(xs, b_wm*xs, color=C["wm"], lw=1.4, ls=":", label=f"Weighted median (OR={math.exp(b_wm):.2f})", zorder=3)
ax.axhline(0, color="#BDC3C7", lw=0.6, zorder=1)
ax.set_xlabel("SNP effect on GP-ANXD (per-allele log-odds)")
ax.set_ylabel("SNP effect on chronic neck-shoulder pain\n(per-allele log-odds)")
ax.legend(frameon=False, loc="upper left")
for sp in ax.spines.values():
    sp.set_color("#424949")
save(fig, "Figure 2 scatter")

# ---------- Figure 3: funnel ----------
ratio = by/bx
inv_se = np.abs(bx)/sy
fig, ax = plt.subplots(figsize=(5.2, 4.4))
ax.scatter(ratio, inv_se, s=22, facecolor=C["pt"], edgecolor="white", lw=0.5, zorder=2)
mean_r = b_ivw
# pseudo-SE funnel lines
se_range = np.linspace(0, inv_se.max()*1.05, 100)
ax.plot(mean_r - 1.96/se_range, se_range, color="#95A5A6", lw=0.9, ls="--", zorder=1)
ax.plot(mean_r + 1.96/se_range, se_range, color="#95A5A6", lw=0.9, ls="--", zorder=1)
ax.axvline(mean_r, color=C["ivw"], lw=1.5, label=f"IVW estimate", zorder=3)
ax.axvline(0, color="#7F8C8D", lw=0.8, ls=":", zorder=1)
ax.set_xlabel("SNP ratio estimate (outcome effect / exposure effect, log-odds)")
ax.set_ylabel("Precision (1 / SE of ratio estimate)")
ax.set_ylim(bottom=0)
# R5/E6: restrict the horizontal axis to the occupied range so the
# distribution of individual variant estimates can be assessed.
_pad = 0.08 * float(np.ptp(ratio))
ax.set_xlim(float(ratio.min()) - _pad, float(ratio.max()) + _pad)
ax.legend(frameon=False, loc="upper left")
for sp in ax.spines.values():
    sp.set_color("#424949")
save(fig, "Figure 3 funnel")

# ---------- Figure S1: leave-one-out ----------
loo = []
for i in range(len(snps)):
    mask = np.ones(len(snps), dtype=bool); mask[i] = False
    b, _ = ivw(bx[mask], by[mask], sy[mask])
    loo.append(math.exp(b))
loo = np.array(loo)
order = np.argsort(loo)
fig, ax = plt.subplots(figsize=(5.6, 6.2))
ax.hlines(range(len(loo)), loo[order], loo[order], color="#AEB6BF", lw=0.8)
ax.plot(loo[order], range(len(loo)), "o", ms=3.2, color=C["ivw"], mec="white", mew=0.4)
ax.axvline(math.exp(b_ivw), color=C["egger"], lw=1.2, ls="--", label=f"Overall IVW (OR={math.exp(b_ivw):.2f})")
ax.set_yticks([])
ax.set_xlabel("Leave-one-out IVW odds ratio")
ax.set_ylabel("Excluded SNP (ordered)")
ax.legend(frameon=False, loc="lower right")
for sp in ax.spines.values():
    sp.set_color("#424949")
save(fig, "Figure S1 leave one out")

print("ALL FIGURES DONE")
