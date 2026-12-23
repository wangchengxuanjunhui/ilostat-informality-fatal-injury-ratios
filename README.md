# ilostat-informality-fatal-injury-ratios

Analysis code and derived results for an exploratory ecological analysis of informal employment (ILO SDG indicator 8.3.1) and national fatal occupational injury rates per 100,000 workers, using public ILOSTAT country-year data from 55 countries (2002–2025).

## Study summary

- Informal employment: ILOSTAT SDG 8.3.1, proportion of informal employment in total employment (%), both sexes, broad sector Total.
- Fatal occupational injury rate: ILOSTAT `INJ_FATL_SEX_MIG_RT_A`, fatal occupational injuries per 100,000 workers, both sexes, all migrant statuses.
- Pairing: inner join on country name and year from 2000 onward, giving 420 paired country-years from 55 countries (2002–2025); latest available year per country for the cross-sectional analysis (n = 55).
- Primary cross-section (n = 54; South Africa 2024 excluded because its case definition includes occupational disease and commuting accidents and its rate was 556.99 per 100,000): Spearman rho = 0.373 (p = 0.005; bootstrap 95% CI 0.059–0.633).
- After controlling for log GDP per capita (World Bank NY.GDP.PCAP.CD, latest 2018–2024): partial Spearman rho = 0.060 (p = 0.665). Restricted to injury-only case definitions (n = 36): rho = 0.171 (p = 0.319). Two-way fixed-effects panel model: beta = 0.0028 per percentage point (p = 0.827).
- The analysis is descriptive and exploratory; it does not estimate causal effects. The cross-sectional correlation largely reflected national income differences.

## Repository contents

- `code/stage1_sdg0831_check.py` — stage-1 data coverage and pairing checks.
- `code/build_informality_panel.py` — panel construction, reporting-metadata coding, income groups, descriptive results, cross-sectional correlation, bootstrap, leave-one-country-out and panel analyses; outputs derived CSVs and `results.json`.
- `code/add_gdp_sensitivity.py` — World Bank GDP per capita retrieval and partial Spearman correlation controlling for log GDP per capita.
- `code/make_figures.py` — Figures 1–4 (600 dpi PNG/TIF) and `figure_sources.json`.
- `code/check_numbers_v04.py` — assertions confirming manuscript numbers against results files.
- `results/` — derived panel (`informality_panel_country_year.csv`), country latest-year summary (`country_latest_summary.csv`, `country_latest_with_gdp.csv`), anomaly list, `results.json`, stage-1 counts.
- `figures/` — Figures 1–4 (600 dpi PNG) and `figure_sources.json`.
- `docs/` — data dictionary, analysis plan, results summary, adversarial self-review, revision notes, STROBE checklist, Table S1.
- `manuscript/Manuscript_draft_v0.4.md` — manuscript draft (Industrial Health format).

## Reproducing

1. Place the ILOSTAT SDG 8.3.1 and fatal injury indicator files in the cache paths used by `code/stage1_sdg0831_check.py` and `code/build_informality_panel.py`.
2. Run `python code/stage1_sdg0831_check.py`, `python code/build_informality_panel.py`, `python code/add_gdp_sensitivity.py`, `python code/make_figures.py`.
3. World Bank country metadata (`wb_country.json`) and GDP per capita (`wb_gdp_pc.json`) are cached under the stage-3 `_cache` folder; derived files are included in `results/`.

## Data availability

ILOSTAT indicator files are publicly available from the International Labour Organization (https://ilostat.ilo.org/data/); World Bank income groups and GDP per capita from https://datahelpdesk.worldbank.org/. This repository contains derived aggregate data, analysis code, results and figures only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
