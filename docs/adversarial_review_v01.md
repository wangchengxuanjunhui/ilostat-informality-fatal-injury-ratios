# 独立对抗自审（Gate B）— ILOSTAT informality manuscript v0.1

- Date: 2026-12-23
- Reviewer: external model `deepseek-v4-pro` via configured LLM channel (second attempt after the 2026-12-23 10:02 run timed out at 900 s).
- Reviewed: `Manuscript_draft_v0.1.md` key design, samples, results and limitations (compact review packet).
- Verdict: **Major revision** (before submission).

## Answers to four gate questions

1. **Contribution and support.** Contribution is an exploratory multi-country description of the cross-sectional association between national informal employment share and fatal occupational injury rates. Evidence only partly supports it: primary latest-year Spearman rho 0.373 (p=0.0054), but fragile (injury-only rho 0.171, p=0.319, excluding broad-case rho 0.262, p=0.090) and two-way FE estimates null. Supports only a weak, definition-sensitive cross-sectional correlation.
2. **Improvement over simplest benchmark.** Adds bootstrap CIs, log-log OLS elasticity and sensitivity checks (modest improvement), but main comparison is a latest-year cross-section of 54 countries, adequate only for hypothesis generation. Main cross-sectional finding is not supported by within-country comparison. Confounding by income, reporting quality and sector composition not adequately addressed.
3. **Conclusions exceeding evidence.** If limited to "positive cross-sectional association, sensitive to fatal-injury definition, not evident within countries", conclusions do not exceed evidence. Any implication that informal employment raises fatal injury rates, or using "doubling ratio" as an effect size, would exceed evidence. Elasticity is descriptive and not causal.
4. **Likelihood of review and demands.** Industrial Health likely to send for review because topic fits and uses public ILOSTAT data, reviewers would demand harmonized injury definitions, confounder adjustment, better panel modeling and explicit outlier treatment.

## P0/P1/P2 items

- **P0**: restrict primary analysis to injury-only fatal injury rates or provide definition categories and separate analyses, add confounder adjustment or partial correlation (GDP per capita, income group, sector composition, reporting-quality proxies), reframe main finding as descriptive cross-sectional and remove/heavily caveat "doubling ratio"/"elasticity" effect language, justify South Africa 2024 exclusion with pre-specified criteria and report with/without plus outlier diagnostics.
- **P1**: report influence diagnostics and name five countries driving within-country rho, expand panel with clustered SE, lagged informality and year-range sensitivity, present FE null as central, stratify or pool income groups and report power constraints.
- **P2**: expand references and reduce self-citation concentration (note: global rule 20 requires 2–3 target-journal self-citations, 3 Industrial Health articles retained), add country labels/income/case-definition to scatterplots, include country-year data availability table.

## Response / next actions

- Table S1 country latest-year data prepared (`Table_S1_country_latest_year.md`).
- Proposed v0.2: (i) present injury-only as co-primary or reframe as definition-sensitive, (ii) add World Bank GDP per capita and partial Spearman / descriptive confounder table, (iii) relabel elasticity as descriptive log-log slope and avoid effect-size framing in abstract/conclusion, (iv) explicit exclusion justification and with/without South Africa results (already in results), (v) make FE null central in abstract/discussion.
