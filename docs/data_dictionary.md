# 数据字典 · 阶段2-ILOSTAT非正规就业

> 数据源：ILOSTAT 缓存（只读）`_src/cluster/paper-radar/_cache/`；收入组：World Bank 缓存 `阶段2-ILOSTAT行业/_cache/wb_country.json`。
> 构建脚本：`build_informality_panel.py`（随机种子 20261222，bootstrap 2,000 次）。

## 1. informality_panel_country_year.csv（n=420 国年 / 55 国，2002–2025）

| 字段 | 含义 | 来源/口径 |
|---|---|---|
| country | 国家/地区名称（ILOSTAT ref_area.label） | 两表一致 |
| year | 参考年 | `time` 转数值 |
| inf | 非正规就业占总就业比例（%） | SDG 8.3.1，`sex.label=Total`，`classif1.label=Economic activity (Broad sector): Total` |
| fat | 每 10 万工人致死性职业伤害率 | `INJ_FATL_SEX_MIG_RT_A.csv`，`sex=Total`，`classif1=Migrant status: Total` |
| inf_source / inf_note | 非正规就业的数据来源与说明 | ILOSTAT 原字段 |
| fat_source / fat_note / fat_note_source | 致死率来源与口径说明 | ILOSTAT 原字段 |
| income | 世界银行收入组（High / Upper middle / Lower middle） | `wb_country.json`，8 国名手工映射（同阶段1） |
| coverage | 伤害覆盖口径：Reported / Compensated / Unspecified | 从 `fat_note` 的 `Coverage of occupational injuries` 解析 |
| case_type | 案例口径：injury_only / commuting / disease / disease+commuting / unspecified | 从 `fat_note` 的 `Type of cases of occupational injuries` 解析 |
| rate_type | 率的分母说明（per 100'000 workers employed / persons insured / employees） | 从 `fat_note` 解析，未注明为 Unspecified |
| reference_group | 参考人群：Employees / Insured persons / Unspecified | 从 `fat_note_source` 解析 |
| ln_fat / ln_inf | log(fat)、log(inf) | 分析用 |
| exclude_primary | 主分析排除标志（南非 2024，case_type=disease+commuting） | 本轮规则 |

## 2. country_latest_summary.csv（每国最新配对年，n=55）

在面板字段之上增加 `exclude_primary`、`broad_case`（disease/commuting/disease+commuting 记为 1）。最新年分布：2025 年 23、2024 年 12、2023 年 2、2022 年 3、2020 年 2、2019 年 2、2018 年 2、2016 年 2、2015 年 3、2014 年 1、2012 年 1、2011 年 1、2008 年 1。

## 3. anomaly_list.csv

致死率 >20/10 万、case_type 含职业病或通勤事故、或年份 <2015 的国年（逐条列出口径说明），供阶段3 写作与排版时备查。

## 4. 口径说明

- 非正规就业全部来自调查类数据（阶段1 复核：无 ILO 模型估计；55 国为 EU-SILC/HIES、LFS 等）。
- 致死率全部来自行政/登记类数据；覆盖率与病例定义在国别之间不一致，主分析按口径分层并做敏感性。
- 样本无低收入国家（高 34、中高 15、中低 6）。
- 配对规则：同国同年、主口径 `Broad sector: Total`（不用 Aggregate 重复行，阶段1 已核实两者数值全等）。
