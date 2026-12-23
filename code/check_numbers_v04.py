# -*- coding: utf-8 -*-
"""校验 Manuscript_draft_v0.4 中的关键数值与 阶段2 results.json / country_latest_with_gdp.csv 一致（只读）。"""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "阶段2-ILOSTAT非正规就业" / "results.json"
MS = HERE / "Manuscript_draft_v0.4.md"
MS_V01 = HERE / "Manuscript_draft_v0.1.md"
CSV = HERE / "country_latest_with_gdp.csv"

r = json.loads(RES.read_text(encoding="utf-8"))
text = MS.read_text(encoding="utf-8")
text_v01 = MS_V01.read_text(encoding="utf-8")

errors = []


def eq(name, got, exp, tol=1e-9):
    if isinstance(exp, float):
        ok = abs(float(got) - exp) <= tol
    else:
        ok = got == exp
    if not ok:
        errors.append(f"{name}: got={got!r} exp={exp!r}")


def present(token, src=None):
    if token not in (src if src is not None else text):
        errors.append(f"missing in manuscript: {token}")


s = r["sample"]
eq("panel_cy", s["panel_country_years"], 420)
eq("panel_c", s["panel_countries"], 55)
eq("year_min", s["panel_year_min"], 2002)
eq("year_max", s["panel_year_max"], 2025)
eq("ge2010", (s["ge2010_country_years"], s["ge2010_countries"]), (353, 54))
eq("ge2015", (s["ge2015_country_years"], s["ge2015_countries"]), (255, 51))
eq("latest_n", s["latest_n"], 55)
eq("latest_inf", s["latest_inf_median"], 19.2)
eq("latest_fat", s["latest_fat_median"], 2.71)
eq("latest_cov", s["latest_coverage"], {"Reported": 45, "Compensated": 7, "Unspecified": 3})
eq("latest_case", s["latest_case_type"], {"injury_only": 36, "unspecified": 7, "commuting": 7, "disease+commuting": 4, "disease": 1})
eq("latest_income", s["latest_income"], {"High income": 34, "Upper middle income": 15, "Lower middle income": 6})
eq("za_fat", round(s["south_africa_2024"][0]["fat"], 2), 556.99)

cs = r["cross_section"]
p = cs["primary_excl_ZA"]
eq("prim_n", p["n"], 54)
eq("prim_rho", p["rho"], 0.373)
eq("prim_p", round(p["p"], 4), 0.0054)
eq("prim_boot", p["boot95"], [0.059, 0.633])
eq("prim_elast", p["elasticity_loglog"], 0.231)
eq("prim_ratio", p["ratio_per_doubling"], 1.17)
eq("prim_ratio_ci", p["ratio_per_doubling_ci95"], [1.04, 1.33])
eq("prim_pearson", (p["pearson_logr"], round(p["pearson_logp"], 3)), (0.331, 0.015))

iz = cs["incl_ZA"]
eq("inclZA", (iz["n"], iz["rho"], round(iz["p"], 4), iz["boot95"], iz["elasticity_loglog"], iz["ratio_per_doubling"], iz["ratio_per_doubling_ci95"]),
   (55, 0.376, 0.0047, [0.075, 0.641], 0.279, 1.21, [1.04, 1.42]))

g15 = cs["excl_ZA_ge2015"]
eq("ge2015cs", (g15["n"], g15["rho"], round(g15["p"], 4), g15["boot95"], g15["elasticity_loglog"], g15["ratio_per_doubling"], g15["ratio_per_doubling_ci95"]),
   (50, 0.324, 0.0217, [0.007, 0.613], 0.177, 1.13, [1.0, 1.28]))

io = cs["excl_ZA_injury_only"]
eq("injury_only", (io["n"], io["rho"], round(io["p"], 3), io["boot95"], io["elasticity_loglog"], io["ratio_per_doubling"], io["ratio_per_doubling_ci95"]),
   (36, 0.171, 0.319, [-0.218, 0.53], 0.078, 1.06, [0.9, 1.23]))

rp = cs["excl_ZA_reported"]
eq("reported", (rp["n"], rp["rho"], round(rp["p"], 4), rp["boot95"], rp["elasticity_loglog"], rp["ratio_per_doubling"], rp["ratio_per_doubling_ci95"]),
   (44, 0.33, 0.0288, [-0.005, 0.637], 0.193, 1.14, [1.0, 1.31]))

nb = cs["excl_ZA_no_broad_case"]
eq("no_broad", (nb["n"], nb["rho"], round(nb["p"], 3), nb["boot95"], nb["elasticity_loglog"], nb["ratio_per_doubling"], nb["ratio_per_doubling_ci95"]),
   (43, 0.262, 0.09, [-0.094, 0.581], 0.152, 1.11, [0.97, 1.28]))

fl = cs["excl_ZA_fat_le10"]
eq("fat_le10", (fl["n"], fl["rho"], round(fl["p"], 3), fl["boot95"], fl["elasticity_loglog"], fl["ratio_per_doubling"], fl["ratio_per_doubling_ci95"]),
   (50, 0.279, 0.05, [-0.027, 0.554], 0.116, 1.08, [0.96, 1.22]))

lo = cs["leave_one_country_out"]
eq("loo", (round(lo["min"][1], 3), round(lo["max"][1], 3)), (0.339, 0.442))
present("Bolivia")
present("Guatemala")

inc = {row["group"]: row for row in r["income_strata"]}
eq("inc_hi", (inc["High income"]["n"], inc["High income"]["inf_median"], inc["High income"]["fat_median"], inc["High income"]["rho"], round(inc["High income"]["p"], 3)),
   (34, 4.3, 1.87, 0.313, 0.071))
eq("inc_um", (inc["Upper middle income"]["n"], inc["Upper middle income"]["inf_median"], inc["Upper middle income"]["fat_median"], inc["Upper middle income"]["rho"], round(inc["Upper middle income"]["p"], 3)),
   (14, 57.4, 4.05, -0.327, 0.253))
eq("inc_lm", (inc["Lower middle income"]["n"], inc["Lower middle income"]["inf_median"], inc["Lower middle income"]["fat_median"]),
   (6, 68.2, 5.05))

cov = {row["group"]: row for row in r["coverage_strata"]}
eq("cov_rep", (cov["Reported"]["n"], cov["Reported"]["inf_median"], cov["Reported"]["fat_median"], cov["Reported"]["rho"], round(cov["Reported"]["p"], 3)),
   (44, 12.3, 1.95, 0.33, 0.029))
eq("cov_comp", (cov["Compensated"]["n"], cov["Compensated"]["inf_median"], cov["Compensated"]["fat_median"]), (7, 28.1, 4.57))
eq("cov_uns", (cov["Unspecified"]["n"], cov["Unspecified"]["inf_median"], cov["Unspecified"]["fat_median"]), (3, 36.1, 5.4))

ref = {row["group"]: row for row in r["reference_group_strata"]}
eq("ref_emp", (ref["Employees"]["n"], ref["Employees"]["inf_median"], ref["Employees"]["fat_median"], ref["Employees"]["rho"], round(ref["Employees"]["p"], 3)),
   (16, 55.6, 2.1, 0.338, 0.2))
eq("ref_ins", (ref["Insured persons"]["n"], ref["Insured persons"]["inf_median"], ref["Insured persons"]["fat_median"], ref["Insured persons"]["rho"], round(ref["Insured persons"]["p"], 3)),
   (14, 5.4, 2.88, 0.495, 0.072))
eq("ref_uns", (ref["Unspecified"]["n"], ref["Unspecified"]["inf_median"], ref["Unspecified"]["fat_median"], ref["Unspecified"]["rho"], round(ref["Unspecified"]["p"], 3)),
   (24, 21.3, 2.35, 0.272, 0.199))

pan = r["panel"]
for key, cy, c in [("all", 420, 55), ("excl_ZA", 419, 54), ("ge2010_excl_ZA", 352, 53), ("ge2015_excl_ZA", 254, 50)]:
    row = pan[key]
    eq(f"{key}_cy", (row["country_years"], row["countries"]), (cy, c))
    eq(f"{key}_pooled", row["rho_pooled"], {"all": 0.406, "excl_ZA": 0.405, "ge2010_excl_ZA": 0.366, "ge2015_excl_ZA": 0.329}[key])
    eq(f"{key}_within", row["rho_within_country"], {"all": 0.193, "excl_ZA": 0.193, "ge2010_excl_ZA": 0.04, "ge2015_excl_ZA": -0.016}[key])
    fe = row["fe_log_log"]
    exp_b = {"all": 0.0028, "excl_ZA": 0.0028, "ge2010_excl_ZA": -0.0201, "ge2015_excl_ZA": -0.0243}[key]
    eq(f"{key}_beta", round(fe["beta_inf_per_pp"], 4), exp_b)
    exp_p = {"all": 0.827, "excl_ZA": 0.827, "ge2010_excl_ZA": 0.128, "ge2015_excl_ZA": 0.131}[key]
    eq(f"{key}_p", round(fe["p_cluster"], 3), exp_p)
    eq(f"{key}_se", round(fe["se_cluster"], 4), {"all": 0.0126, "excl_ZA": 0.0126, "ge2010_excl_ZA": 0.013, "ge2015_excl_ZA": 0.0158}[key])

eq("ge2010_within_p", round(pan["ge2010_excl_ZA"]["p_within"], 3), 0.458)
eq("ge2015_within_p", round(pan["ge2015_excl_ZA"]["p_within"], 3), 0.795)
wi = pan["within_influence"]
eq("top5", wi["top5_contributing_countries"], ["Finland", "Argentina", "Türkiye", "Mexico", "Cyprus"])
eq("within_excl", round(wi["within_rho_excl_top5"], 3), 0.033)
eq("within_excl_p", round(wi["within_p_excl_top5"], 3), 0.535)
eq("ge3", wi["n_countries_ge3_years"], 41)

# ---- v0.2 新增：从 country_latest_with_gdp.csv 重算 partial Spearman (控制 log GDP pc) ----
df = pd.read_csv(CSV)
eq("csv_n", len(df), 55)
assert df["gdp_pc"].notna().all()
df["lgdp"] = np.log(df["gdp_pc"])
prim = df[~df["exclude_primary"].astype(str).str.lower().eq("true")].copy()
inj = prim[prim["case_type"] == "injury_only"].copy()


def partial_spearman(d, x, y, z):
    dd = d[[x, y, z]].dropna()
    rx = stats.rankdata(dd[x])
    ry = stats.rankdata(dd[y])
    rz = stats.rankdata(dd[z])
    ex = rx - np.polyval(np.polyfit(rz, rx, 1), rz)
    ey = ry - np.polyval(np.polyfit(rz, ry, 1), rz)
    r, pv = stats.pearsonr(ex, ey)
    return len(dd), float(r), float(pv)


n1, r1, p1 = partial_spearman(prim, "inf", "fat", "lgdp")
n2, r2, p2 = partial_spearman(inj, "inf", "fat", "lgdp")
eq("partial_primary_n", n1, 54)
eq("partial_primary_r", round(r1, 3), 0.060)
eq("partial_primary_p", round(p1, 3), 0.665)
eq("partial_injury_n", n2, 36)
eq("partial_injury_r", round(r2, 3), -0.080)
eq("partial_injury_p", round(p2, 3), 0.642)

# ---- v0.3 修正点：Limitations 的 54 国收入组分布必须与 CSV 一致 ----
n54_inc = prim["income"].value_counts().to_dict()
eq("n54_income", (n54_inc.get("High income", 0), n54_inc.get("Upper middle income", 0), n54_inc.get("Lower middle income", 0)), (34, 14, 6))
n55_inc = df["income"].value_counts().to_dict()
eq("n55_income", (n55_inc.get("High income", 0), n55_inc.get("Upper middle income", 0), n55_inc.get("Lower middle income", 0)), (34, 15, 6))
if "54 countries, with 34 high-income, 14 upper-middle-income and 6 lower-middle-income" not in text:
    errors.append("v0.3 missing corrected 54-country income distribution sentence")
if "54 countries, with 34 high-income, 15 upper-middle-income" in text:
    errors.append("v0.3 still has the inconsistent 54-country / 15 upper-middle sentence")
if "The 55-country cross-section contains 34 high-income, 15 upper-middle-income and 6 lower-middle-income" not in text:
    errors.append("v0.3 missing the 55-country income distribution sentence in section 2.5")

# ---- 关键数字在 v0.3 稿件文本中存在 ----
for tok in ["420", "55", "353", "255", "0.373", "0.059–0.633", "0.231", "1.17", "0.171", "0.319",
            "0.0028", "0.827", "0.406", "0.193", "−0.0201", "−0.0243", "556.99", "0.033", "0.535",
            "0.060", "0.665", "0.080", "0.642"]:
    present(tok)

# ---- v0.2 与 v0.1 的数字 token 对照：v0.1 的数字除删除项外均应保留 ----
num_re = re.compile(r"[-−]?\d[\d,\.]*%?")
v01_tokens = set(num_re.findall(text_v01))
v02_tokens = set(num_re.findall(text))
dropped = sorted(t for t in v01_tokens if t not in v02_tokens)
# 允许删除的仅是旧版本头/版本号/日期类标记
allowed_drop = {"0.1", "2026", "12", "23", "1"}
unexpected = [t for t in dropped if t not in allowed_drop]
if unexpected:
    errors.append(f"v0.1 numeric tokens missing from v0.2: {unexpected}")

# ---- 框架去效应化检查：正文不应再把 slope 当效应量解读（内部修订注记除外） ----
body = text.split("## v0.2 Revision note")[0].split("## v0.3 Revision note")[0]
if "effect size" in body.lower().replace("not interpreted as an effect size", ""):
    errors.append("v0.3 still uses 'effect size' wording outside the disclaimer")
if "rate ratio per doubling" in body and "not interpreted as an effect size" not in text:
    errors.append("missing disclaimer for rate ratio interpretation")

if errors:
    print("FAIL", len(errors))
    for e in errors:
        print(" -", e)
    raise SystemExit(1)
print("OK: all key values match results.json / country_latest_with_gdp.csv and are present in Manuscript_draft_v0.4.md")
print(f"partial primary n={n1} rho={r1:.3f} p={p1:.4f}; injury_only n={n2} rho={r2:.3f} p={p2:.4f}")
print(f"v0.1 numeric tokens dropped in v0.2 (allowed): {dropped}")

# ---- v0.4：摘要词数须 <= 200（Industrial Health 非结构摘要上限）----
ab = text.split("## Abstract")[1].split("**Key words:**")[0].strip()
ab_words = len(ab.split())
if ab_words > 200:
    errors.append(f"abstract word count {ab_words} > 200")
print("abstract words:", ab_words)
