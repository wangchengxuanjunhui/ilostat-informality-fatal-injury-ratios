# -*- coding: utf-8 -*-
"""阶段1-ILOSTAT非正规就业：SDG 8.3.1 口径核查与样本复算（只读缓存数据）。"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

CACHE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\cluster\paper-radar\_cache")
OUT = Path(__file__).resolve().parent / "stage1_sdg0831_check.json"
WB = Path(__file__).resolve().parent.parent / "阶段2-ILOSTAT行业" / "_cache" / "wb_country.json"

d = pd.read_csv(CACHE / "ilostat_sdg0831.csv", low_memory=False)
d["sex"] = d["sex.label"].astype(str).str.strip()
d["cl"] = d["classif1.label"].astype(str).str.strip()
d["yr"] = pd.to_numeric(d["time"], errors="coerce")
broad = d[(d["sex"] == "Total") & (d["cl"] == "Economic activity (Broad sector): Total")].copy()
agg = d[(d["sex"] == "Total") & (d["cl"] == "Economic activity (Aggregate): Total")].copy()
inf = broad[["ref_area.label", "yr", "obs_value", "source.label", "obs_status.label", "note_indicator.label", "note_source.label"]].dropna(subset=["obs_value"])

f = pd.read_csv(CACHE / "INJ_FATL_SEX_MIG_RT_A.csv", low_memory=False)
f["sex"] = f["sex.label"].astype(str).str.strip()
f["cl"] = f["classif1.label"].astype(str).str.strip()
f["yr"] = pd.to_numeric(f["time"], errors="coerce")
fat = f[(f["sex"] == "Total") & (f["cl"] == "Migrant status: Total")].copy()
fat = fat[["ref_area.label", "yr", "obs_value", "source.label", "obs_status.label", "note_indicator.label"]].dropna(subset=["obs_value"])

m = inf.merge(fat, on=["ref_area.label", "yr"], how="inner", suffixes=("_inf", "_fat"))
latest = m.sort_values("yr").groupby("ref_area.label").tail(1).copy()

# 收入组映射（含 8 个名称手工映射）
wb = json.loads(WB.read_text(encoding="utf-8"))[1]
n2i = {r["name"].lower(): r["incomeLevel"]["value"] for r in wb}
alias = {"egypt": "Egypt, Arab Rep.", "kyrgyzstan": "Kyrgyz Republic", "republic of korea": "Korea, Rep.",
         "occupied palestinian territory": "West Bank and Gaza", "türkiye": "Turkiye", "türkiye".encode("latin1", "ignore").decode("utf-8", "ignore").lower(): "Turkiye",
         "republic of moldova": "Moldova", "slovakia": "Slovak Republic", "bolivia, plurinational state of": "Bolivia"}
def income(name):
    k = name.lower()
    if k in n2i: return n2i[k]
    a = alias.get(k)
    if a and a.lower() in n2i: return n2i[a.lower()]
    # 处理编码损坏的 Türkiye
    if "rkiye" in k: return n2i["turkiye"]
    return None
latest["income"] = latest["ref_area.label"].map(income)

r_all = spearmanr(latest["obs_value_inf"], latest["obs_value_fat"])
noza = latest[latest["ref_area.label"] != "South Africa"]
r_noza = spearmanr(noza["obs_value_inf"], noza["obs_value_fat"])

# Aggregate 与 Broad 是否同值
j = agg[["ref_area.label", "yr", "obs_value"]].merge(broad[["ref_area.label", "yr", "obs_value"]], on=["ref_area.label", "yr"], suffixes=("_agg", "_broad"))
res = {
    "sdg0831_definition": "Proportion of informal employment in total employment, by sector and sex (ILO, SDG 8.3.1)",
    "raw": {"sdg_total_rows_all_classif": int(len(d)), "sdg_broad_total_rows": int(len(broad)), "sdg_broad_total_countries": int(broad["ref_area.label"].nunique()),
            "fatality_rows": int(len(fat)), "fatality_countries": int(fat["ref_area.label"].nunique())},
    "classification_dup_note": {"broad_agg_overlap": int(len(j)), "identical_values": int((j["obs_value_agg"] == j["obs_value_broad"]).sum()),
                                 "round004_840_reason": "round-004 用 endswith('): Total') 同时纳入 Broad sector 与 Aggregate 两个 Total 类目，配对行数加倍（840→420），两国类数值全等；主样本应只用 Broad sector: Total。"},
    "matched_broad": {"country_years": int(len(m)), "countries": int(m["ref_area.label"].nunique()), "year_min": int(m["yr"].min()), "year_max": int(m["yr"].max()),
                      "ge2010_country_years": int((m["yr"] >= 2010).sum()), "ge2010_countries": int(m.loc[m["yr"] >= 2010, "ref_area.label"].nunique()),
                      "ge2015_country_years": int((m["yr"] >= 2015).sum()), "ge2015_countries": int(m.loc[m["yr"] >= 2015, "ref_area.label"].nunique())},
    "latest_year_counts": {str(int(k)): int(v) for k, v in latest["yr"].value_counts().sort_index().items()},
    "latest_n": int(len(latest)),
    "latest_informality_median": round(float(latest["obs_value_inf"].median()), 1),
    "latest_informality_iqr": [round(float(latest["obs_value_inf"].quantile(.25)), 1), round(float(latest["obs_value_inf"].quantile(.75)), 1)],
    "latest_fatality_median": round(float(latest["obs_value_fat"].median()), 2),
    "latest_informality_source": {str(k): int(v) for k, v in latest["source.label_inf"].value_counts().head(12).items()},
    "latest_modelled_n": int(latest["source.label_inf"].astype(str).str.contains("Modelled").sum()),
    "latest_fatality_source": {str(k): int(v) for k, v in latest["source.label_fat"].value_counts().head(12).items()},
    "latest_fatality_note_indicator": {str(k)[:120]: int(v) for k, v in latest["note_indicator.label_fat"].fillna("(missing)").astype(str).value_counts().head(8).items()},
    "spearman_latest_all": {"n": int(len(latest)), "rho": round(float(r_all.statistic), 3), "p": round(float(r_all.pvalue), 4)},
    "spearman_latest_excl_ZA": {"n": int(len(noza)), "rho": round(float(r_noza.statistic), 3), "p": round(float(r_noza.pvalue), 4)},
    "income_counts_latest": {str(k): int(v) for k, v in latest["income"].fillna("UNMAPPED").value_counts().items()},
    "mapped_8": {n: (income(n) or "UNMAPPED") for n in ["Egypt", "Kyrgyzstan", "Republic of Korea", "Occupied Palestinian Territory", "Türkiye", "Republic of Moldova", "Slovakia", "Bolivia, Plurinational State of"]},
    "south_africa_latest": latest[latest["ref_area.label"] == "South Africa"][["yr", "obs_value_inf", "obs_value_fat", "note_indicator.label_fat"]].to_dict("records"),
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=2)[:4200])
