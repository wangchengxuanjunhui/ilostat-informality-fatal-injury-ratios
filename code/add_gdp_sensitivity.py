# -*- coding: utf-8 -*-
import json, csv, urllib.request, difflib, os
import pandas as pd, numpy as np
from scipy import stats
ST2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-ILOSTAT非正规就业"
ST3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-ILOSTAT非正规就业"
CACHE = os.path.join(ST3, "_cache"); os.makedirs(CACHE, exist_ok=True)
# 1) WB GDP per capita current US$ latest years
gdp_path = os.path.join(CACHE, "wb_gdp_pc.json")
if not os.path.exists(gdp_path):
    url = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.CD?format=json&per_page=20000&date=2018:2024"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"}), timeout=60) as r:
        data = r.read()
    open(gdp_path, "wb").write(data)
d = json.load(open(gdp_path, encoding="utf-8"))
gdp = {}
for row in d[1]:
    if row["value"] is None: continue
    iso = row["countryiso3code"]; yr = int(row["date"])
    if iso not in gdp or yr > gdp[iso][0]: gdp[iso] = (yr, float(row["value"]))
# 2) WB country list
wb_path = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-ILOSTAT行业\_cache\wb_country.json"
wb = json.load(open(wb_path, encoding="utf-8"))[1]
names = {x["name"]: x["id"] for x in wb}
# extra manual name map
manual = {
 "United Kingdom of Great Britain and Northern Ireland":"GBR", "Republic of Moldova":"MDA",
 "Türkiye":"TUR", "Turkey":"TUR", "Russian Federation":"RUS", "Korea, Republic of":"KOR", "Republic of Korea":"KOR",
 "Iran, Islamic Republic of":"IRN", "Egypt":"EGY", "Viet Nam":"VNM", "Vietnam":"VNM", "Bolivia":"BOL", "Bolivia (Plurinational State of)":"BOL",
 "United States of America":"USA", "United States":"USA", "Côte d'Ivoire":"CIV", "Cote d'Ivoire":"CIV", "Lao People's Democratic Republic":"LAO",
 "Syrian Arab Republic":"SYR", "United Republic of Tanzania":"TZA", "Hong Kong, China":"HKG", "Macao":"MAC", "Occupied Palestinian Territory":"PSE",
 "Kyrgyzstan":"KGZ", "Bolivia, Plurinational State of":"BOL"
}
def iso_for(name):
    if name in names: return names[name]
    if name in manual: return manual[name]
    m = difflib.get_close_matches(name, list(names), n=1, cutoff=0.75)
    return names[m[0]] if m else None
cs = pd.read_csv(os.path.join(ST2, "country_latest_summary.csv"))
cs["iso3"] = cs["country"].map(iso_for)
cs["gdp_year"] = cs["iso3"].map(lambda x: gdp.get(x, (None,None))[0] if x else None)
cs["gdp_pc"] = cs["iso3"].map(lambda x: gdp.get(x, (None,None))[1] if x else None)
print("unmatched:", cs.loc[cs["iso3"].isna(),"country"].tolist())
print("no gdp:", cs.loc[cs["gdp_pc"].isna(),"country"].tolist())
cs.to_csv(os.path.join(ST3, "country_latest_with_gdp.csv"), index=False, encoding="utf-8-sig")
def partial_spearman(df, x, y, z):
    d = df[[x,y,z]].dropna().copy()
    rx = stats.rankdata(d[x]); ry = stats.rankdata(d[y]); rz = stats.rankdata(d[z])
    # residualize rank x and y on rank z
    bz = np.polyfit(rz, rx, 1); ex = rx - np.polyval(bz, rz)
    by = np.polyfit(rz, ry, 1); ey = ry - np.polyval(by, rz)
    r, p = stats.pearsonr(ex, ey)
    return len(d), float(r), float(p)
def main_sets():
    prim = cs[~cs["exclude_primary"]].copy(); prim["lgdp"] = np.log(prim["gdp_pc"])
    inj = prim[prim["case_type"]=="injury_only"].copy()
    for label, df in [("primary n=54", prim), ("injury_only n=36", inj)]:
        n, r, p = partial_spearman(df, "inf", "fat", "lgdp")
        rho, prho = stats.spearmanr(df["inf"], df["fat"])
        print(f"{label}: raw rho={rho:.3f} p={prho:.4f}; partial rho|logGDP={r:.3f} p={p:.4g} (n={n})")
        # rank-based permutation p for partial r? simple t-test okay
main_sets()
