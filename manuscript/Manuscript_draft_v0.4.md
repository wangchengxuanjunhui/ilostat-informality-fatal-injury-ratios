> **DRAFT v0.4 — Industrial Health submission format (v0.3 with the abstract trimmed to 197 words to meet the journal's 200-word limit; numbers unchanged).** Prepared 2026-12-23 for round-004 candidate 1. Unstructured abstract, numeric citations in order of first citation, 4 tables, figure legends, 3 Industrial Health self-citations. No causal claims.

# Informal employment and national fatal occupational injury rates: an exploratory ecological analysis of paired ILOSTAT data from 55 countries, 2002–2025

**Running title:** INFORMAL EMPLOYMENT AND FATAL INJURY RATES

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Informal employment is widespread and linked to limited occupational safety and health protection, but cross-national evidence on its relation to officially reported fatal injury rates is limited. We paired ILOSTAT data on informal employment (SDG indicator 8.3.1) with national fatal occupational injury rates per 100,000 workers by country-year (2002–2025). We examined the latest-year cross-sectional association (Spearman correlation with bootstrap confidence intervals, partial correlation controlling for log GDP per capita, descriptive log-log regression), reporting strata, and two-way fixed-effects panel models. The panel comprised 420 country-years from 55 countries. In the latest-year cross-section (n = 54; South Africa 2024 excluded as an outlier with a broader case definition), Spearman correlation was 0.373 (p = 0.005; bootstrap 95% CI 0.059–0.633) and the descriptive log-log slope was 0.231. After controlling for log GDP per capita, the partial Spearman correlation was 0.060 (p = 0.665). The association weakened when restricted to injury-only case definitions (ρ = 0.171, p = 0.319) and did not hold in two-way fixed-effects models (β = 0.0028 per percentage point, p = 0.827). This exploratory ecological analysis found a correlation that largely reflected national income differences, was sensitive to reporting definitions, and was unsupported by within-country longitudinal change.

**Key words:** Informal employment, Occupational injuries, Fatal injuries, Cross-national comparison, ILOSTAT, Surveillance

---

## 1. INTRODUCTION

Occupational injuries continue to impose a large burden on workers worldwide. Global estimates for 2019 attributed 2.9 million deaths to work, of which 0.32 million were due to occupational injuries [1]. Official national statistics are the main instrument through which countries monitor fatal occupational injuries, yet cross-national comparison of these statistics is constrained by differences in case definitions, reporting coverage, denominators and completeness of recording [2]. For this reason, cross-national analyses of officially reported fatal injury rates describe reporting systems as much as they describe underlying hazards.

Informal employment has been proposed as a frontier for occupational safety and health research [3]. Informal workers are commonly defined by the absence of formal employment arrangements that provide social protection, labour inspection coverage or occupational safety and health services, and informal employment represents a substantial share of total employment in many low- and middle-income countries [4]. Studies from India documented multiple occupational hazards and a high prevalence of self-reported occupational health problems across informal-sector occupations including weaving, construction, transport, tobacco and fish processing [5]. Community-based and national survey analyses in Brazil, Pakistan, Peru, Argentina and Chile found that workers in informal or non-standard jobs face occupational injuries and adverse health outcomes, although the magnitude of differences from formal workers varies by outcome, sex and setting [6–10]. Evidence from Japan also showed a higher risk of minor and activity-limiting occupational injuries among gig workers than among other workers [11].

Cross-national evidence on informality and fatal occupational injuries remains limited. An unbalanced panel of 46 countries for 2008–2024 found higher fatal injury rates where agricultural employment share, used as an informality proxy, was higher, whereas direct measures of informality were not significant in sensitivity models [12]. National cross-sectional analyses have related fatal work accident rates to national income and employment rate [13]. To our knowledge, the association between the directly measured ILO Sustainable Development Goal indicator of informal employment (SDG 8.3.1) and officially reported national fatal occupational injury rates has not been described in the peer-reviewed literature. The present study describes this association across countries using public ILOSTAT data, reports how it varies across reporting-definition and income strata, and tests whether it is supported by within-country longitudinal change. The analysis is descriptive and exploratory.

The study asked: (i) what is the cross-sectional association between national informal employment and the fatal occupational injury rate in each country's latest available year; (ii) how does the association change across reporting-coverage, case-definition and income strata; and (iii) is the association reproduced in longitudinal within-country and two-way fixed-effects models.

---

## 2. SUBJECTS AND METHODS

### 2.1 Study design and data sources

This is an observational ecological analysis of an unbalanced country-year panel of published aggregate statistics. Data were obtained from ILOSTAT, the International Labour Organization central statistics database [14], accessed in December 2026. Informal employment was measured with SDG indicator 8.3.1, the proportion of informal employment in total employment, by sector and sex, restricted to both sexes combined and to the broad-sector Total category. The fatal occupational injury rate was measured with the ILOSTAT indicator "Fatal occupational injuries per 100'000 workers by sex and migrant status" (INJ_FATL_SEX_MIG_RT_A), restricted to both sexes combined and all migrant statuses. Both indicators are country-year series of published national values. No individual-level data were used.

### 2.2 Sample construction and definitions

Records from the two indicators were inner joined on country name and year and restricted to 2000 onward, producing 420 country-years from 55 countries for 2002–2025. Each country-year therefore pairs the national share of informal employment with the national fatal occupational injury rate from the same reporting year. For the cross-sectional analysis, the latest available year was taken for each of the 55 countries. South Africa 2024 recorded a fatal injury rate of 556.99 per 100,000 with a case definition including occupational disease and commuting accidents, more than 20 times the rate of any other country; this observation was excluded from the primary cross-section (leaving n = 54) and is reported separately. The exclusion was applied after inspection of the assembled data and is treated as a data-preparation decision; South Africa 2024 is retained in the corresponding sensitivity rows.

### 2.3 Reporting metadata and income groups

The fatal injury indicator notes carry free-text clauses describing the coverage of reported injuries, the included case types and the reference population. Following the ILOSTAT notes, coverage was coded as Reported injuries, Compensated injuries or Unspecified. Case definition was coded as injury only, unspecified, commuting accidents only, occupational disease only, or occupational disease together with commuting accidents. Reference population was coded as employees, insured persons, workers employed, unspecified or other. Only explicitly stated terms were coded; absent terms were left as unspecified. World Bank income groups (high, upper-middle, lower-middle, low income) were attached from the World Bank country and lending-group classification through the World Bank API in December 2026 [15]. Country names not matching the World Bank list were mapped manually using the corresponding economy names.

### 2.4 Statistical analysis

Cross-sectional analyses used the latest year per country. We summarised informal employment and fatal injury rates with medians and interquartile ranges (IQR). The association was measured with Spearman rank correlation (ρ), with a percentile bootstrap 95% confidence interval from 2,000 country-level resamples (random seed 20261222). We computed partial Spearman correlation controlling for log GDP per capita (World Bank NY.GDP.PCAP.CD, latest available 2018–2024) by residualising ranked informal employment and ranked fatal injury rate on ranked log GDP per capita. We also fitted a descriptive log-log ordinary least squares regression of the fatal injury rate on informal employment, reporting its slope and the implied rate ratio per doubling with a 95% confidence interval; this slope is not interpreted as an effect size. Leave-one-country-out estimates summarised the influence of individual countries.

Sensitivity analyses repeated the cross-sectional correlation after excluding South Africa 2024, excluding countries whose latest year was before 2015, restricting to injury-only case definitions, restricting to Reported coverage, excluding country-years whose case definition included occupational disease or commuting accidents, and restricting to fatal injury rates of 10 per 100,000 or below. Stratified summaries by World Bank income group, reporting coverage and reference population are descriptive; correlation was not computed for strata with fewer than 8 countries.

Panel analyses used all paired country-years. We computed the pooled Spearman correlation with a country-cluster bootstrap 95% confidence interval (2,000 resamples), the within-country Spearman correlation, and a two-way fixed-effects ordinary least squares regression of the log fatal injury rate on informal employment (per percentage point) with country and year fixed effects and country-clustered standard errors; p values for fixed-effects coefficients used a t distribution with G − 1 degrees of freedom. Panel models were repeated for all country-years, excluding South Africa 2024, and restricting to 2010 onward and 2015 onward. To assess whether the within-country correlation depended on a few countries, we identified the five countries contributing most to the within-country cross-product and repeated the within-country correlation after excluding them. Analyses were unweighted and two-sided tests were used. Analyses were performed in Python 3.14.7 with pandas 3.1.1, NumPy 2.5.3 and SciPy 1.18.1.

### 2.5 Study size, bias and missing data

All country-years with a matched pair of values were included; no a priori sample size or power calculation was performed. The primary latest-year cross-section comprised 54 countries. Potential sources of bias include differences in case definitions, coverage and denominators across national reporting systems, differences in how informal employment is measured across surveys, and ecological confounding by national income and labour-market structure. The 55-country cross-section contains 34 high-income, 15 upper-middle-income and 6 lower-middle-income countries, with no low-income country. Reporting-metadata terms were missing for some country-years and were coded Unspecified rather than imputed. The study is reported in line with the STROBE statement [16].

---

## 3. RESULTS

### 3.1 Sample characteristics

The matched panel comprised 420 country-years from 55 countries for 2002–2025; 353 country-years from 54 countries were from 2010 onward and 255 from 51 countries from 2015 onward. In the 55-country latest-year cross-section, 23 countries had 2025 as their latest year, 12 had 2024, and 20 had an earlier year (Table 1). Across the 55 latest-year observations, median informal employment was 19.2% (IQR 3.9–55.6) and the median fatal occupational injury rate was 2.71 per 100,000 workers (IQR 1.33–4.49). Reporting coverage was Reported injuries for 45 countries, Compensated injuries for 7 and Unspecified for 3. Case definitions were injury only for 36 countries, unspecified for 7, commuting accidents only for 7, occupational disease together with commuting accidents for 4, and occupational disease only for 1. By World Bank income group the cross-section comprised 34 high-income, 15 upper-middle-income and 6 lower-middle-income countries.

### 3.2 Cross-sectional association

In the primary latest-year cross-section of 54 countries (excluding South Africa 2024), Spearman correlation between informal employment and the fatal occupational injury rate was 0.373 (p = 0.005; bootstrap 95% CI 0.059–0.633). After controlling for log GDP per capita, the partial Spearman correlation was 0.060 (p = 0.665), and among injury-only countries (n = 36) the partial correlation was −0.080 (p = 0.642). The descriptive log-log slope was 0.231 (SE 0.091), corresponding to a ratio of 1.17 (95% CI 1.04–1.33) per doubling of informal employment; log-log Pearson r was 0.331 (p = 0.015). Including South Africa 2024 (n = 55) gave ρ = 0.376 (p = 0.005) and log-log slope 0.279. In leave-one-country-out analyses of the primary sample, ρ ranged from 0.339 after removing Bolivia to 0.442 after removing Guatemala.

### 3.3 Sensitivity analyses

The cross-sectional association was attenuated in several sensitivity analyses (Table 2). Restricting to countries whose latest year was 2015 or later (n = 50) gave ρ = 0.324 (p = 0.022; bootstrap 95% CI 0.007–0.613) and elasticity 0.177. Restricting to injury-only case definitions (n = 36) gave ρ = 0.171 (p = 0.319; bootstrap 95% CI −0.218–0.530) and elasticity 0.078. After excluding country-years whose case definition included occupational disease or commuting accidents (n = 43), ρ was 0.262 (p = 0.090) and elasticity 0.152. Restricting to Reported coverage (n = 44) gave ρ = 0.330 (p = 0.029), and restricting to fatal injury rates of 10 per 100,000 or below (n = 50) gave ρ = 0.279 (p = 0.050).

### 3.4 Income group, coverage and reference population

The income strata differed strongly in both variables (Table 3). High-income countries (n = 34) had median informal employment of 4.3% and a median fatal injury rate of 1.87 per 100,000, with ρ = 0.313 (p = 0.071). Upper-middle-income countries (n = 14) had median informal employment of 57.4% and a median fatal injury rate of 4.05 per 100,000, with ρ = −0.327 (p = 0.253). Lower-middle-income countries (n = 6) had median informal employment of 68.2% and a median fatal injury rate of 5.05 per 100,000; correlation was not computed for this stratum.

By reporting coverage, median informal employment and fatal injury rates were 12.3% and 1.95 per 100,000 among countries with Reported coverage (n = 44; ρ = 0.330, p = 0.029), 28.1% and 4.57 among countries with Compensated coverage (n = 7), and 36.1% and 5.40 among countries with Unspecified coverage (n = 3). By reference population, ρ was 0.338 (p = 0.200) for employees (n = 16), 0.495 (p = 0.072) for insured persons (n = 14) and 0.272 (p = 0.199) for unspecified reference populations (n = 24).

### 3.5 Longitudinal panel analysis

Across all 420 country-years from 55 countries, the pooled Spearman correlation was 0.406 (cluster bootstrap 95% CI 0.122–0.625; p < 0.001) and the within-country correlation was 0.193 (p < 0.001). In the two-way fixed-effects model, the coefficient for informal employment was 0.0028 per percentage point (cluster SE 0.0126; p = 0.827; 95% CI −0.0219 to 0.0274). Results were similar after excluding South Africa 2024 (Table 4). Restricting to 2010 onward (352 country-years, 53 countries) gave a within-country ρ of 0.040 (p = 0.458) and a fixed-effects coefficient of −0.0201 per percentage point (SE 0.0130; p = 0.128); restricting to 2015 onward (254 country-years, 50 countries) gave a within-country ρ of −0.016 (p = 0.795) and a coefficient of −0.0243 (SE 0.0158; p = 0.131). The all-years within-country correlation of 0.193 was driven mainly by five countries (Finland, Argentina, Türkiye, Mexico and Cyprus); after excluding these five countries, the within-country ρ was 0.033 (p = 0.535). Of the 55 countries, 41 contributed at least 3 panel years.

---

## 4. DISCUSSION

In this exploratory ecological analysis of paired ILOSTAT data from 420 country-years and 55 countries, higher national informal employment was moderately correlated with higher fatal occupational injury rates in the latest-year cross-section (ρ = 0.373), with a descriptive log-log slope of 0.231. That correlation did not persist after controlling for log GDP per capita (partial ρ = 0.060, p = 0.665). It also weakened and became non-significant when restricted to injury-only case definitions or after excluding broad case definitions and was absent in two-way fixed-effects models of within-country change. The cross-national pattern is therefore best described as a correlation that largely reflects national income differences, is definition-sensitive, and is not corroborated by longitudinal within-country variation.

The direction of the cross-sectional association is consistent with the individual-level literature, in which informal, precarious and gig workers report more occupational hazards and injuries [3,5–11]. The ecological estimate here is smaller and less robust than a reading of that literature might suggest. The 2019 global burden estimates show that occupational injuries account for 0.32 million of 2.9 million work-related deaths [1], and clinical and survey studies show high hazard exposure in informal-sector occupations [5,8–10]. The present country-level measure links national shares of informal employment to national rates of fatal injuries recorded in official statistics, two aggregates that are shaped by different reporting processes.

The comparison with Isik [12] is informative. That 46-country panel used agricultural employment share as an informality proxy and found a positive association in its main specification, while direct informality measures were not significant in sensitivity models; our direct SDG 8.3.1 measure also showed a positive cross-sectional association that did not survive restriction to injury-only case definitions or two-way fixed effects. Together these results suggest that the association between informality and fatal injury rates at the country level is sensitive to which measure is used and to the inclusion of reporting-definition variation. Kahraman et al. [13] related fatal work accident rates to national income and employment rate, and the income-group gradient observed here (median fatal injury rate 1.87 per 100,000 in high-income versus 4.05 and 5.05 in upper-middle and lower-middle-income countries) is consistent with that broader macro-level patterning.

Reporting definitions appear to contribute to the cross-sectional association. The association was stronger in the Reported-coverage subset and weaker when case definitions were restricted to injury only. Reference populations also differed: countries reporting rates for employees had high median informal employment (55.6%) and low median fatal injury rates (2.10), whereas countries reporting rates for insured persons had low median informal employment (5.4%). National series thus pair an exposure share from household or labour-force surveys with a fatality rate drawn from administrative, insurance or inspection records, and the coverage and reference population of those records vary [2,14]. In this setting the cross-sectional correlation partly reflects the co-variation of informal employment with income level and with the reporting system, and cannot be read as an estimate of individual risk.

The panel results qualify the cross-sectional finding. The pooled correlation (0.406) is larger than the latest-year estimate (0.373), whereas the two-way fixed-effects coefficient is near zero in the full panel and negative and non-significant in the post-2010 subsets. Within-country variation in informal employment is modest in many countries and the panel is short and unbalanced, but the absence of a within-country association indicates that the country-level cross-section is driven by differences between countries at a point in time, not by changes within countries over the period covered.

### Limitations

This study is an ecological analysis of published aggregate statistics; it cannot estimate individual-level injury risk or identify causal effects of informal employment. The cross-section contains 54 countries, with 34 high-income, 14 upper-middle-income and 6 lower-middle-income countries and no low-income country, so the estimates describe a selected set of national reporting systems. The informal employment indicator covers total employment in both sexes and the broad sector total, and national survey methods, age coverage and sector definitions differ across countries. The fatal injury indicator combines national series with different coverage categories, case definitions and reference populations, and part of the cross-sectional association tracks these definitional differences rather than hazard. South Africa 2024 was excluded as an extreme broad-definition observation, the sensitivity thresholds were specified after inspecting the data and were not pre-registered, and the leave-one-country-out range shows that individual countries influence the correlation. The panel is unbalanced and short, within-country estimates are informative only for countries with repeated observations, and the World Bank income groups are treated as fixed categories. No covariates for reporting-system quality, employment structure or national income were included in the ecological model.

### Conclusions

In paired ILOSTAT data from 55 countries (2002–2025), national informal employment was correlated with the officially reported fatal occupational injury rate in the latest-year cross-section (ρ = 0.373; 95% CI 0.059–0.633), but the correlation did not persist after controlling for log GDP per capita (partial ρ = 0.060), was sensitive to case definitions, and was not supported by within-country fixed-effects models. Country-level analysis of reported statistics alone cannot establish whether informality is associated with fatal injury risk; harmonised reporting titles, linked labour-force and surveillance data, and within-country analyses with repeated measures are needed.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** [To be completed in submission version: publicly available aggregate ILOSTAT and World Bank statistics; no individual-level data.]
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** ILOSTAT public data are available from https://ilostat.ilo.org/data/ (SDG 8.3.1 and indicator INJ_FATL_SEX_MIG_RT_A); World Bank income groups from https://datahelpdesk.worldbank.org/knowledgebase/articles/906519. Derived datasets, analysis scripts and results will be deposited in a public repository.
- **Competing interests:** [To be completed.]
- **Funding:** [To be completed.]
- **Authors' contributions:** [To be completed.]
- **Acknowledgements:** [To be completed.]
- **Use of artificial intelligence or AI-assisted technologies:** [To be completed.]
- **Reporting guideline:** STROBE [16]; a STROBE checklist will accompany the submission.

---

## Tables

### Table 1. Characteristics of the latest-year cross-section (55 countries)

| Characteristic | Category | Countries, n (%) |
|---|---|---|
| Total | — | 55 (100) |
| Latest available year | 2025 | 23 (41.8) |
| | 2024 | 12 (21.8) |
| | 2023 | 2 (3.6) |
| | 2022 | 3 (5.5) |
| | 2020 | 2 (3.6) |
| | 2019 | 2 (3.6) |
| | 2018 | 2 (3.6) |
| | 2016 | 2 (3.6) |
| | 2015 | 3 (5.5) |
| | 2014 or earlier | 4 (7.3) |
| Reporting coverage | Reported injuries | 45 (81.8) |
| | Compensated injuries | 7 (12.7) |
| | Unspecified | 3 (5.5) |
| Case definition | Injury only | 36 (65.5) |
| | Unspecified | 7 (12.7) |
| | Commuting accidents only | 7 (12.7) |
| | Occupational disease and commuting accidents | 4 (7.3) |
| | Occupational disease only | 1 (1.8) |
| World Bank income group | High income | 34 (61.8) |
| | Upper-middle income | 15 (27.3) |
| | Lower-middle income | 6 (10.9) |
| | Low income | 0 (0.0) |
| Informal employment, % | Median (IQR) | 19.2 (3.9–55.6) |
| Fatal occupational injury rate per 100,000 workers | Median (IQR) | 2.71 (1.33–4.49) |

Percentages may not sum to 100 because of rounding. The latest-year cross-section includes South Africa 2024; the primary analysis excludes it (n = 54).

### Table 2. Cross-sectional association between informal employment and the fatal occupational injury rate in the latest available year

| Analysis set | Countries, n | Spearman ρ | p | Bootstrap 95% CI | Elasticity | Rate ratio per doubling (95% CI) |
|---|---|---|---|---|---|---|
| Including South Africa 2024 | 55 | 0.376 | 0.0047 | 0.075 to 0.641 | 0.279 | 1.21 (1.04–1.42) |
| **Primary: excluding South Africa 2024** | **54** | **0.373** | **0.0054** | **0.059 to 0.633** | **0.231** | **1.17 (1.04–1.33)** |
| Latest year 2015 or later | 50 | 0.324 | 0.0217 | 0.007 to 0.613 | 0.177 | 1.13 (1.00–1.28) |
| Injury-only case definition | 36 | 0.171 | 0.319 | −0.218 to 0.530 | 0.078 | 1.06 (0.90–1.23) |
| Reported coverage | 44 | 0.330 | 0.0288 | −0.005 to 0.637 | 0.193 | 1.14 (1.00–1.31) |
| Excluding occupational disease or commuting cases | 43 | 0.262 | 0.090 | −0.094 to 0.581 | 0.152 | 1.11 (0.97–1.28) |
| Fatal injury rate ≤10 per 100,000 | 50 | 0.279 | 0.050 | −0.027 to 0.554 | 0.116 | 1.08 (0.96–1.22) |

Sensitivity rows exclude South Africa 2024. Elasticity is the log-log ordinary least squares slope (SE 0.091 in the primary sample). The rate ratio per doubling is 2 raised to the elasticity.

### Table 3. Latest-year cross-sectional summaries by income group, reporting coverage and reference population (n = 54, excluding South Africa 2024)

| Stratum | Countries, n | Informal employment, % median (IQR) | Fatal injury rate per 100,000, median (IQR) | Spearman ρ | p |
|---|---|---|---|---|---|
| **World Bank income group** | | | | | |
| High income | 34 | 4.3 (3.3–9.1) | 1.87 (1.27–2.97) | 0.313 | 0.071 |
| Upper-middle income | 14 | 57.4 (41.1–65.4) | 4.05 (2.45–6.48) | −0.327 | 0.253 |
| Lower-middle income | 6 | 68.2 (56.0–84.2) | 5.05 (3.38–10.19) | — | — |
| **Reporting coverage** | | | | | |
| Reported injuries | 44 | 12.3 | 1.95 | 0.330 | 0.029 |
| Compensated injuries | 7 | 28.1 | 4.57 | — | — |
| Unspecified | 3 | 36.1 | 5.40 | — | — |
| **Reference population** | | | | | |
| Employees | 16 | 55.6 | 2.10 | 0.338 | 0.200 |
| Insured persons | 14 | 5.4 | 2.88 | 0.495 | 0.072 |
| Unspecified | 24 | 21.3 | 2.35 | 0.272 | 0.199 |

Correlation was not computed for strata with fewer than 8 countries. IQRs are shown where available in the source results.

### Table 4. Longitudinal panel analyses of informal employment and the fatal occupational injury rate

| Sample | Country-years / countries | Pooled ρ (cluster bootstrap 95% CI) | Within-country ρ (p) | Two-way fixed-effects β per +1 percentage point (cluster SE) | p |
|---|---|---|---|---|---|
| All | 420 / 55 | 0.406 (0.122–0.625) | 0.193 (<0.001) | 0.0028 (0.0126) | 0.827 |
| Excluding South Africa 2024 | 419 / 54 | 0.405 (0.114–0.640) | 0.193 (<0.001) | 0.0028 (0.0126) | 0.827 |
| 2010 onward, excluding South Africa 2024 | 352 / 53 | 0.366 (0.058–0.629) | 0.040 (0.458) | −0.0201 (0.0130) | 0.128 |
| 2015 onward, excluding South Africa 2024 | 254 / 50 | 0.329 (−0.018–0.604) | −0.016 (0.795) | −0.0243 (0.0158) | 0.131 |

The fixed-effects model regresses the natural log of the fatal injury rate on informal employment with country and year fixed effects and country-clustered standard errors. Pooled correlation p < 0.001 in all rows.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: ILOSTAT SDG 8.3.1 informal employment records and fatal occupational injury records, matched country-years (420 country-years, 55 countries), latest-year cross-section (55 countries), and primary cross-section excluding South Africa 2024 (54 countries).
- **Figure 2.** Scatter plot of national informal employment (%) against fatal occupational injury rate per 100,000 workers in each country's latest year (n = 54; log-scaled fatal injury axis), with Spearman ρ = 0.373 and the log-log fitted line.
- **Figure 3.** Forest plot of Spearman correlations with bootstrap 95% confidence intervals across the primary sample, sensitivity sets and reporting strata.
- **Figure 4.** Two-way fixed-effects coefficient for informal employment (per percentage point) with 95% confidence intervals across panel samples.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82.
2. Lim SS, Yoon JH, Rhie J, Bae SW, Kim J, Won JU (2018) The relationship between free press and under-reporting of non-fatal occupational injuries with data from representative national indicators, 2015: focusing on the lethality rate of occupational injuries among 39 countries. Int J Environ Res Public Health **15**, 2856.
3. Fujishiro K (2019) Informal employment as a frontier of occupational safety and health research. Ind Health **57**, 653–654.
4. Benavides FG, Silva-Peñaherrera M, Vives A (2022) Informal employment, precariousness, and decent work: from research to preventive action. Scand J Work Environ Health **48**, 169–172.
5. Nag A, Vyas H, Nag PK (2016) Occupational health scenario of Indian informal sector. Ind Health **54**, 377–385.
6. Santana VS, Loomis D (2004) Informal jobs and non-fatal occupational injuries. Ann Occup Hyg **48**, 147–157.
7. Noman M, Mujahid N, Fatima A (2021) The assessment of occupational injuries of workers in Pakistan. Saf Health Work **12**, 452–461.
8. Silva-Peñaherrera M, Ayala-Garcia A, Mayer EA, Sabastizagal-Vela I, Benavides FG (2022) Informal employment, working conditions, and self-perceived health in 3098 Peruvian urban workers. Int J Environ Res Public Health **19**, 6105.
9. Ronconi L, Anchorena J, Paz J (2025) The incidence and severe consequences of occupational injuries among informal workers in a developing country. Int J Occup Saf Ergon **31**, 560–567.
10. Vargas-Garrido H (2026) Health conditions and occupational injuries in formal and informal employment: evidence from a national population-based survey in Chile. BMC Public Health **26**, 3834.
11. Morita Y, Kandabashi K, Kajiki S, Saito H, Muto G, Tabuchi T (2022) Relationship between occupational injury and gig work experience in Japanese workers during the COVID-19 pandemic: a cross-sectional internet survey. Ind Health **60**, 360–370.
12. Isik V (2026) Fatal occupational injuries in cross-national perspective: panel evidence from 46 countries, 2008–2024. Saf Health Work **17**, 521–529.
13. Kahraman E, Akay Ö, Kılıç AM (2019) Investigation into the relationship between fatal work accidents, national income, and employment rate in developed and developing countries. J Occup Health **61**, 213–218.
14. International Labour Organization. ILOSTAT: SDG 8.3.1 Proportion of informal employment in total employment, by sector and sex; and Fatal occupational injuries per 100'000 workers by sex and migrant status (INJ_FATL_SEX_MIG_RT_A) [online database]. https://ilostat.ilo.org/data/. Accessed December 22, 2026.
15. World Bank. World Bank Country and Lending Groups [online database]. https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups (accessed December 22, 2026).
16. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457.


## v0.2 Revision note (internal, remove before submission)

- Added World Bank GDP per capita (NY.GDP.PCAP.CD) partial Spearman analysis: primary n=54 partial rho=0.060 p=0.665; injury_only n=36 partial rho=-0.080 p=0.642.
- Reframed log-log slope as descriptive, not an effect size or elasticity.
- Gate B had recommended injury_only co-primary, GDP confounding, reframing, and exclusion justification; injury_only already reported and South Africa with/without already reported.

## v0.3 Revision note (internal, remove before submission)

- Corrected the income-group counts in the discussion from 15 to 14 upper-middle-income countries so that the distribution matches the 54-country primary cross-section stated in the same sentence (34 high + 14 upper-middle + 6 lower-middle = 54; verified against country_latest_with_gdp.csv). No other text, numbers, tables or figures changed.

## v0.4 Revision note (internal, remove before submission)

- Abstract trimmed from 217 to 197 whitespace-delimited words to meet the Industrial Health 200-word unstructured-abstract limit; no numeric values, sample sizes, p values, confidence intervals or conclusions changed. Section headings and body untouched (section 4 Discussion already contains the same caveats in full).
- Only the abstract paragraph, the version header line and this note differ from v0.3.
