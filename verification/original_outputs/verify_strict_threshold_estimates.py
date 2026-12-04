# -*- coding: utf-8 -*-
"""Verify strict/relaxed threshold IVW, WM, Egger estimates from local harmonized data."""
import io, sys, csv, math, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
BASE = r"D:\workburry数据\AGENT\医学科研专家\MR_NeckPain_Anxiety\results"

rows = []
with open(os.path.join(BASE, "real_snp_data.csv"), encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["mr_keep"] != "TRUE":
            continue
        rows.append({
            "SNP": row["SNP"],
            "bx": float(row["beta.exposure"]), "sx": float(row["se.exposure"]),
            "by": float(row["beta.outcome"]), "sy": float(row["se.outcome"]),
            "pexp": float(row["pval.exposure"]),
        })

def ivw(ps):
    b = sum(p["bx"]*p["by"]/p["sy"]**2 for p in ps) / sum(p["bx"]**2/p["sy"]**2 for p in ps)
    se = math.sqrt(1/sum(p["bx"]**2/p["sy"]**2 for p in ps))
    return b, se

def egger(ps):
    n=len(ps)
    w=[abs(p["bx"])/p["sy"]**2 for p in ps]; sw=sum(w)
    mx=sum(p["bx"]*wi for p,wi in zip(ps,w))/sw
    my=sum(p["by"]*wi for p,wi in zip(ps,w))/sw
    sxx=sum((p["bx"]-mx)**2*wi for p,wi in zip(ps,w))
    sxy=sum((p["bx"]-mx)*(p["by"]-my)*wi for p,wi in zip(ps,w))
    slope=sxy/sxx; ic=my-slope*mx
    se_slope=math.sqrt(1/sxx)
    # se of intercept via standard formula
    denom = n*sw - sw*sw/n if False else None
    # use lm-style: weights w; se_int^2 = (1/n + mx^2/sxx_effective)... simpler bootstrap-free approx:
    se_int = math.sqrt(sum(wi*(p["by"]-my-slope*(p["bx"]-mx))**2 for p,wi in zip(ps,w))/(n-2) * (1/sw + mx*mx*sw/ (sw*sum((p["bx"]-mx)**2*wi for p,wi in zip(ps,w))) ) ) if n>2 else float("nan")
    return slope, se_slope, ic, se_int

def wm(ps):
    ps2 = sorted(ps, key=lambda p: p["by"]/p["bx"])
    w=[1/p["sy"]**2 for p in ps2]; tot=sum(w); cum=0
    for i,p in enumerate(ps2):
        cum+=w[i]
        if cum>=tot/2: return p["by"]/p["bx"]
    return ps2[-1]["by"]/ps2[-1]["bx"]

for label, thr in [("STRICT p<5e-8", 5e-8), ("RELAXED p<1e-5", 1e-5)]:
    ps=[p for p in rows if p["pexp"]<thr]
    b,se=ivw(ps)
    sl,ssl,ic,sic=egger(ps)
    bwm=wm(ps)
    print(f"{label}: n={len(ps)}")
    print(f"  IVW  OR={math.exp(b):.3f} ({math.exp(b-1.96*se):.3f}-{math.exp(b+1.96*se):.3f}) p={math.erfc(abs(b/se)/math.sqrt(2)):.3g}")
    print(f"  WM   OR={math.exp(bwm):.3f}")
    print(f"  Egger OR={math.exp(sl):.3f} ({math.exp(sl-1.96*ssl):.3f}-{math.exp(sl+1.96*ssl):.3f}) p={math.erfc(abs(sl/ssl)/math.sqrt(2)):.3g}")
    print(f"  Egger intercept={ic:.5f} se={sic:.5f} p={math.erfc(abs(ic/sic)/math.sqrt(2)) if sic==sic else float('nan'):.3g}")
    q=sum(((p["by"]-b*p["bx"])/p["sy"])**2 for p in ps); df=len(ps)-1
    print(f"  Q={q:.1f} df={df}")
