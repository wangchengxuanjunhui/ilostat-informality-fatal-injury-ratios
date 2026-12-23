# -*- coding: utf-8 -*-
"""阶段2-ILOSTAT非正规就业：建同国年配对面板 + 横断面/面板分析（真实公开数据）。

数据（只读缓存）：
  _src/cluster/paper-radar/_cache/ilostat_sdg0831.csv
  _src/cluster/paper-radar/_cache/INJ_FATL_SEX_MIG_RT_A.csv
  _src/cluster/paper-radar/_cache/wb_country.json（收入组）
输出（本目录）：
  informality_panel_country_year.csv
  country_latest_summary.csv
  anomaly_list.csv
  results.json
"""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, pearsonr, linregress

CACHE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\cluster\paper-radar\_cache")
OUT = Path(__file__).resolve().parent
WB = OUT.parent / "阶段2-ILOSTAT行业" / "_cache" / "wb_country.json"
SEED = 20261222
N_BOOT = 2000


# ---------- 收入组映射（沿用阶段1） ----------
def make_income_mapper():
    wb = json.loads(WB.read_text(encoding="utf-8"))[1]
    n2i = {r["name"].lower(): r["incomeLevel"]["value"] for r in wb}
    alias = {
        "egypt": "Egypt, Arab Rep.", "kyrgyzstan": "Kyrgyz Republic",
        "republic of korea": "Korea, Rep.",
        "occupied palestinian territory": "West Bank and Gaza",
        "turkiye": "Turkiye",
        "republic of moldova": "Moldova", "slovakia": "Slovak Republic",
        "bolivia, plurinational state of": "Bolivia",
    }

    def income(name):
        k = str(name).lower()
        if k in n2i:
            return n2i[k]
        if "rkiye" in k:
            return n2i.get("turkiye")
        a = alias.get(k)
        if a and a.lower() in n2i:
            return n2i[a.lower()]
        return None

    return income


def parse_note(s):
    s = str(s)
    if "Compensated injuries" in s:
        cov = "Compensated"
    elif "Reported injuries" in s:
        cov = "Reported"
    else:
        cov = "Unspecified"
    if "occupational disease" in s and "commuting" in s:
        cases = "disease+commuting"
    elif "occupational disease" in s:
        cases = "disease"
    elif "commuting" in s:
        cases = "commuting"
    elif "Cases of occupational injury" in s:
        cases = "injury_only"
    else:
        cases = "unspecified"
    m = re.search(r"Type of rate: ([^|]+)", s)
    rate = m.group(1).strip() if m else "Unspecified"
    return cov, cases, rate


def boot_spearman(x, y, rng, n_boot=N_BOOT):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    vals = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, n)
        xx, yy = x[idx], y[idx]
        if np.all(xx == xx[0]) or np.all(yy == yy[0]):
            continue
        vals.append(spearmanr(xx, yy).statistic)
    vals = np.array(vals)
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def boot_panel_spearman(df, rng, n_boot=N_BOOT):
    countries = df["country"].unique()
    arr = {c: df[df["country"] == c][["inf", "fat"]].to_numpy() for c in countries}
    vals = []
    for _ in range(n_boot):
        pick = rng.choice(countries, size=len(countries), replace=True)
        xs, ys = [], []
        for c in pick:
            a = arr[c]
            xs.extend(a[:, 0])
            ys.extend(a[:, 1])
        xs = np.array(xs)
        ys = np.array(ys)
        vals.append(spearmanr(xs, ys).statistic)
    vals = np.array(vals)
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def boot_fallout(df, rng, n_boot=N_BOOT):
    """留一国敏感性：删除单国后 Spearman ρ 的范围。"""
    rows = []
    for c in df["country"].unique():
        sub = df[df["country"] != c]
        r = spearmanr(sub["inf"], sub["fat"]).statistic
        rows.append((c, float(r)))
    rows.sort(key=lambda t: t[1])
    return {"min": rows[0], "max": rows[-1], "n_countries": len(rows)}


def fe_ols(df, ycol="ln_fat", xcol="inf"):
    """双向固定效应 OLS：y ~ x + country dummies + year dummies；country 聚类稳健 SE。"""
    d = df.dropna(subset=[ycol, xcol, "country", "year"]).copy().reset_index(drop=True)
    X = pd.get_dummies(d["country"], prefix="c", drop_first=True).astype(float)
    Y = pd.get_dummies(d["year"].astype(int), prefix="y", drop_first=True).astype(float)
    A = np.column_stack([np.ones(len(d)), d[xcol].to_numpy(float), X.to_numpy(), Y.to_numpy()])
    y = d[ycol].to_numpy(float)
    beta, *_ = np.linalg.lstsq(A, y, rcond=None)
    resid = y - A @ beta
    # cluster robust SE (country)
    XtX_inv = np.linalg.pinv(A.T @ A)
    meat = np.zeros((A.shape[1], A.shape[1]))
    for c, idx in d.groupby("country").groups.items():
        idx = np.asarray(list(idx))
        u = A[idx].T @ resid[idx]
        meat += np.outer(u, u)
    G = d["country"].nunique()
    n, k = A.shape
    dfc = G / (G - 1) * (n - 1) / (n - k)
    V = dfc * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(np.diag(V))
    b = beta[1]
    t = b / se[1]
    from scipy.stats import t as tdist
    p = 2 * (1 - tdist.cdf(abs(t), G - 1))
    return {
        "n": int(n), "countries": int(G),
        "beta_inf_per_pp": float(b),
        "se_cluster": float(se[1]),
        "t": float(t), "p_cluster": float(p),
        "ci95": [float(b - 1.96 * se[1]), float(b + 1.96 * se[1])],
        "r2_absorbed_approx": float(1 - resid.var() / np.var(y)),
    }


def cross_section_stats(df, rng, label):
    x = df["inf"].to_numpy(float)
    y = df["fat"].to_numpy(float)
    rho, p = spearmanr(x, y)
    lo, hi = boot_spearman(x, y, rng)
    lr = linregress(np.log(x), np.log(y))
    pr, pp = pearsonr(np.log(x), np.log(y))
    # log-log 弹性：非正规就业每翻倍（×2），致死率约乘 2^slope
    ratio_2x = 2 ** lr.slope
    ratio_2x_ci = [2 ** (lr.slope - 1.96 * lr.stderr), 2 ** (lr.slope + 1.96 * lr.stderr)]
    return {
        "label": label,
        "n": int(len(df)),
        "rho": round(float(rho), 3),
        "p": float(f"{p:.4g}"),
        "boot95": [round(lo, 3), round(hi, 3)],
        "pearson_logr": round(float(pr), 3),
        "pearson_logp": float(f"{pp:.4g}"),
        "elasticity_loglog": round(float(lr.slope), 3),
        "elasticity_se": round(float(lr.stderr), 3),
        "ratio_per_doubling": round(float(ratio_2x), 2),
        "ratio_per_doubling_ci95": [round(float(ratio_2x_ci[0]), 2), round(float(ratio_2x_ci[1]), 2)],
    }


def main():
    rng = np.random.default_rng(SEED)
    income_of = make_income_mapper()

    # --- 读数据 ---
    d = pd.read_csv(CACHE / "ilostat_sdg0831.csv", low_memory=False)
    d["sex"] = d["sex.label"].astype(str).str.strip()
    d["cl"] = d["classif1.label"].astype(str).str.strip()
    d["yr"] = pd.to_numeric(d["time"], errors="coerce")
    inf = d[(d["sex"] == "Total") & (d["cl"] == "Economic activity (Broad sector): Total")]
    inf = inf.dropna(subset=["obs_value"])[
        ["ref_area.label", "yr", "obs_value", "source.label", "note_indicator.label"]
    ].rename(columns={
        "ref_area.label": "country", "yr": "year", "obs_value": "inf",
        "source.label": "inf_source", "note_indicator.label": "inf_note",
    })

    f = pd.read_csv(CACHE / "INJ_FATL_SEX_MIG_RT_A.csv", low_memory=False)
    f["sex"] = f["sex.label"].astype(str).str.strip()
    f["cl"] = f["classif1.label"].astype(str).str.strip()
    f["yr"] = pd.to_numeric(f["time"], errors="coerce")
    fat = f[(f["sex"] == "Total") & (f["cl"] == "Migrant status: Total")]
    fat = fat.dropna(subset=["obs_value"])[
        ["ref_area.label", "yr", "obs_value", "source.label", "note_indicator.label", "note_source.label"]
    ].rename(columns={
        "ref_area.label": "country", "yr": "year", "obs_value": "fat",
        "source.label": "fat_source", "note_indicator.label": "fat_note",
        "note_source.label": "fat_note_source",
    })

    m = inf.merge(fat, on=["country", "year"], how="inner")
    m = m[m["year"] >= 2000].copy()
    m["income"] = m["country"].map(income_of)
    cov_cases = m["fat_note"].map(parse_note)
    m["coverage"] = [c[0] for c in cov_cases]
    m["case_type"] = [c[1] for c in cov_cases]
    m["rate_type"] = [c[2] for c in cov_cases]
    ref = m["fat_note_source"].astype(str).str.extract(r"Reference group coverage: ([^|]+)")[0]
    ref = ref.fillna("NA").str.strip()
    ref = ref.replace({"NA": "Unspecified", "Employees": "Employees", "Insured persons": "Insured persons",
                       "Workers employed": "Workers employed"})
    m["reference_group"] = ref
    m["ln_fat"] = np.log(m["fat"])
    m["ln_inf"] = np.log(m["inf"])
    m["exclude_primary"] = (m["country"] == "South Africa") & (m["year"] == 2024) & (m["case_type"] == "disease+commuting")
    m = m.sort_values(["country", "year"]).reset_index(drop=True)
    m.to_csv(OUT / "informality_panel_country_year.csv", index=False, encoding="utf-8-sig")

    # --- 每国最新一年 ---
    latest = m.sort_values("year").groupby("country").tail(1).reset_index(drop=True)
    latest["exclude_primary"] = (latest["country"] == "South Africa") & (latest["case_type"] == "disease+commuting")
    latest["broad_case"] = latest["case_type"].isin(["disease", "commuting", "disease+commuting"])
    latest.to_csv(OUT / "country_latest_summary.csv", index=False, encoding="utf-8-sig")

    # --- 异常清单 ---
    anom = m[(m["fat"] > 20) | (m["case_type"].isin(["disease", "commuting", "disease+commuting"]))
             | (m["year"] < 2015)].copy()
    anom = anom[["country", "year", "inf", "fat", "income", "coverage", "case_type", "rate_type",
                 "reference_group", "fat_source", "fat_note"]]
    anom.to_csv(OUT / "anomaly_list.csv", index=False, encoding="utf-8-sig")

    # --- 横断面分析 ---
    prim = latest[~latest["exclude_primary"]].copy()  # n=54
    cs = {}
    cs["incl_ZA"] = cross_section_stats(latest, rng, "latest year, n=55 incl. South Africa 2024")
    cs["primary_excl_ZA"] = cross_section_stats(prim, rng, "latest year, primary: excl. South Africa broad-case 2024")
    cs["excl_ZA_ge2015"] = cross_section_stats(prim[prim["year"] >= 2015], rng, "excl. ZA, latest year >=2015")
    cs["excl_ZA_injury_only"] = cross_section_stats(prim[prim["case_type"] == "injury_only"], rng, "excl. ZA, injury-only case definition")
    cs["excl_ZA_reported"] = cross_section_stats(prim[prim["coverage"] == "Reported"], rng, "excl. ZA, Reported coverage")
    cs["excl_ZA_no_broad_case"] = cross_section_stats(prim[~prim["broad_case"]], rng, "excl. ZA, no disease/commuting cases")
    cs["excl_ZA_fat_le10"] = cross_section_stats(prim[prim["fat"] <= 10], rng, "excl. ZA, fatality <=10/100k")
    cs["leave_one_country_out"] = boot_fallout(prim, rng)

    # 收入组分层
    inc_rows = []
    for g, sub in prim.groupby("income"):
        row = {"group": g if g else "UNMAPPED", "n": int(len(sub)),
               "inf_median": round(float(sub["inf"].median()), 1),
               "fat_median": round(float(sub["fat"].median()), 2),
               "inf_iqr": [round(float(sub["inf"].quantile(.25)), 1), round(float(sub["inf"].quantile(.75)), 1)],
               "fat_iqr": [round(float(sub["fat"].quantile(.25)), 2), round(float(sub["fat"].quantile(.75)), 2)]}
        if len(sub) >= 8:
            rho, p = spearmanr(sub["inf"], sub["fat"])
            row["rho"] = round(float(rho), 3)
            row["p"] = float(f"{p:.4g}")
        inc_rows.append(row)
    inc_rows.sort(key=lambda r: -r["n"])

    # 覆盖率分层
    cov_rows = []
    for g, sub in prim.groupby("coverage"):
        row = {"group": g, "n": int(len(sub)),
               "inf_median": round(float(sub["inf"].median()), 1),
               "fat_median": round(float(sub["fat"].median()), 2)}
        if len(sub) >= 8:
            rho, p = spearmanr(sub["inf"], sub["fat"])
            row["rho"] = round(float(rho), 3)
            row["p"] = float(f"{p:.4g}")
        cov_rows.append(row)

    # 参考人群分层（Employees / Insured persons / Workers employed）
    ref_rows = []
    for g, sub in prim.groupby("reference_group"):
        row = {"group": g, "n": int(len(sub)),
               "inf_median": round(float(sub["inf"].median()), 1),
               "fat_median": round(float(sub["fat"].median()), 2)}
        if len(sub) >= 8:
            rho, p = spearmanr(sub["inf"], sub["fat"])
            row["rho"] = round(float(rho), 3)
            row["p"] = float(f"{p:.4g}")
        ref_rows.append(row)

    # --- 面板分析 ---
    panel = m.copy()
    panel_nz = panel[~panel["exclude_primary"]].copy()
    pan = {}
    for tag, sub in [("all", panel), ("excl_ZA", panel_nz),
                     ("ge2010_excl_ZA", panel_nz[panel_nz["year"] >= 2010]),
                     ("ge2015_excl_ZA", panel_nz[panel_nz["year"] >= 2015])]:
        rho, p = spearmanr(sub["inf"], sub["fat"])
        lo, hi = boot_panel_spearman(sub, rng)
        fe = fe_ols(sub)
        within = sub.copy()
        within["inf_dm"] = within["inf"] - within.groupby("country")["inf"].transform("mean")
        within["fat_dm"] = within["fat"] - within.groupby("country")["fat"].transform("mean")
        if within.groupby("country")["inf"].transform("nunique").gt(1).sum() > 3:
            rw, pw = spearmanr(within["inf_dm"], within["fat_dm"])
        else:
            rw, pw = float("nan"), float("nan")
        pan[tag] = {
            "label": tag, "country_years": int(len(sub)), "countries": int(sub["country"].nunique()),
            "rho_pooled": round(float(rho), 3), "p_pooled": float(f"{p:.4g}"),
            "boot95_cluster": [round(lo, 3), round(hi, 3)],
            "rho_within_country": round(float(rw), 3), "p_within": float(f"{pw:.4g}") if pw == pw else None,
            "fe_log_log": fe,
        }

    # 组内相关的影响国：按组内交叉乘积贡献排序，去掉前 5 国后复算
    w = panel_nz.copy()
    w["inf_dm"] = w["inf"] - w.groupby("country")["inf"].transform("mean")
    w["fat_dm"] = w["fat"] - w.groupby("country")["fat"].transform("mean")
    contrib = w.assign(prod=w["inf_dm"] * w["fat_dm"]).groupby("country").agg(
        n=("prod", "size"), within_prod=("prod", "sum")).reset_index()
    contrib = contrib[contrib["n"] >= 3].sort_values("within_prod", ascending=False)
    top5 = contrib.head(5)["country"].tolist()
    rest = w[~w["country"].isin(top5)]
    rw_rest, pw_rest = spearmanr(rest["inf_dm"], rest["fat_dm"])
    pan["within_influence"] = {
        "top5_contributing_countries": top5,
        "within_rho_excl_top5": round(float(rw_rest), 3),
        "within_p_excl_top5": float(f"{pw_rest:.4g}"),
        "n_countries_ge3_years": int(len(contrib)),
        "top5_within_rho": [{"country": r["country"], "n": int(r["n"]),
                             "within_prod": round(float(r["within_prod"]), 1)} for _, r in contrib.head(5).iterrows()],
    }

    # 面板中总体口径构成
    def comp(s):
        vc = s.value_counts()
        return {str(k): int(v) for k, v in vc.items()}

    res = {
        "generated": "2026-12-22",
        "data_sources": {
            "sdg0831": "ILOSTAT SDG 8.3.1 Proportion of informal employment in total employment (%) — Broad sector: Total, sex Total",
            "fatality": "ILOSTAT Fatal occupational injuries per 100'000 workers — sex Total, Migrant status Total",
            "income": "World Bank country income groups (cached 2026-12-22)",
        },
        "sample": {
            "panel_country_years": int(len(m)),
            "panel_countries": int(m["country"].nunique()),
            "panel_year_min": int(m["year"].min()), "panel_year_max": int(m["year"].max()),
            "ge2010_country_years": int((m["year"] >= 2010).sum()),
            "ge2010_countries": int(m.loc[m["year"] >= 2010, "country"].nunique()),
            "ge2015_country_years": int((m["year"] >= 2015).sum()),
            "ge2015_countries": int(m.loc[m["year"] >= 2015, "country"].nunique()),
            "latest_n": int(len(latest)),
            "latest_year_dist": {str(int(k)): int(v) for k, v in latest["year"].value_counts().sort_index().items()},
            "latest_inf_median": round(float(latest["inf"].median()), 1),
            "latest_inf_iqr": [round(float(latest["inf"].quantile(.25)), 1), round(float(latest["inf"].quantile(.75)), 1)],
            "latest_fat_median": round(float(latest["fat"].median()), 2),
            "latest_fat_iqr": [round(float(latest["fat"].quantile(.25)), 2), round(float(latest["fat"].quantile(.75)), 2)],
            "panel_coverage": comp(m["coverage"]),
            "panel_case_type": comp(m["case_type"]),
            "latest_coverage": comp(latest["coverage"]),
            "latest_case_type": comp(latest["case_type"]),
            "latest_income": comp(latest["income"].fillna("UNMAPPED")),
            "south_africa_2024": latest[latest["country"] == "South Africa"][["country", "year", "inf", "fat", "case_type"]].to_dict("records"),
        },
        "cross_section": cs,
        "income_strata": inc_rows,
        "coverage_strata": cov_rows,
        "reference_group_strata": ref_rows,
        "panel": pan,
        "exclusions": {
            "primary": "latest-year cross-section excludes South Africa 2024 (fatality 556.99/100k; case definition includes occupational disease and commuting accidents; >20x every other country)",
            "south_africa_in_panel": int((m["country"] == "South Africa").sum()),
            "note": "no other exclusions were applied a priori; sensitivity sets listed above; anomalies in anomaly_list.csv",
        },
    }
    (OUT / "results.json").write_text(json.dumps(res, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=2, default=str)[:6000])


if __name__ == "__main__":
    main()
