# STROBE checklist — ILOSTAT informal employment × fatal occupational injury rates manuscript v0.4 (submission version)

> 2026-12-23｜对应稿件 `Manuscript_draft_v0.4_submission.md`（229 行）｜状态说明：Reported = 已写，Partial = 部分写或待补充，Pending = 待补（作者信息/图件/声明），N/A = 生态学汇总分析不适用
> 依据：STROBE Statement（von Elm E, et al. Lancet 2007;370:1453–1457，稿件参考文献 [16]），按观察性研究合并清单 22 个编号项展开，本稿为 ILOSTAT 公开汇总统计的生态学国家-年分析，条款按原意做等效映射（“参与者”= 国家/国家-年，暴露 = 非正规就业比例 SDG 8.3.1，结局 = 每 10 万工人致死性职业伤害率）。
> 本表为报告完整性核查，不代表统计结论正确或可投稿。

| # | STROBE 条目 | 稿件位置 | 状态 | 说明 |
|---|---|---|---|---|
| 1a | 标题或摘要中用通用术语指明研究设计 | Title; Abstract 首句 | Reported | “an exploratory ecological analysis” |
| 1b | 摘要给出信息均衡的概述 | Abstract | Reported | 非结构摘要 197 词（≤200），含 n、ρ、CI、弹性、FE 系数与边界 |
| 2 | 科学背景与立论依据 | 1. INTRODUCTION ¶1–2 | Reported | 全球负担、报告口径差异、非正规就业证据 [1]–[11] |
| 3 | 明确研究目标（含假设） | 1. INTRODUCTION ¶4 | Reported | 三问 (i)(ii)(iii)，明示描述性探索、无因果假设 |
| 4 | 在正文早期给出研究设计要素 | 2.1 | Reported | “observational ecological analysis of an unbalanced country-year panel of published aggregate statistics” |
| 5 | 研究现场、地点、相关日期 | 2.1; 2.2 | Reported | ILOSTAT 访问 2026-12，匹配期 2002–2025，各国取最新年 |
| 6a | 纳入/排除标准、来源与选择方法 | 2.2; Figure 1 | Reported | 两指标按国名+年份内连接，2000 起，最新年，南非 2024 除外并作数据处理说明 |
| 6b | 配对研究给出配对标准 | — | N/A | 非配对研究，同一国家-年配对属数据构造 |
| 7 | 明确定义结局、暴露、预测因子、混杂因素、效应修饰因子 | 2.1; 2.3 | Reported | SDG 8.3.1（两种性别合计、broad sector Total）× INJ_FATL_SEX_MIG_RT_A，报告口径/收入组分层，无协变量调整（见 12a） |
| 8 | 给出诊断标准（如有） | 2.3 | Reported | 按 ILOSTAT 注释自由文本编码：coverage 三类、case definition 五类、reference population 五类，只编码明示词 |
| 9 | 说明为控制潜在偏倚所做的努力 | 2.5; 4. Limitations | Reported | 列举口径/覆盖/分母/调查差异/生态混杂，无正式偏倚分析 |
| 10 | 说明样本量如何确定 | 2.5 | Reported | 纳入全部配对国年，无先验样本量或功效计算，主横断面 n=54 |
| 11 | 说明定量变量如何处理 | 2.4 | Reported | Spearman ρ，log-log OLS，log 致死率双向 FE，阈值敏感性（≤10/10 万、2015 起） |
| 12a | 统计方法（含混杂控制） | 2.4 | Reported | 未加权、双侧检验，未纳入报告质量/收入等协变量（已在 Limitations 写明） |
| 12b | 亚组与交互分析方法 | 2.4; 3.4 | Reported | 收入组/报告覆盖/reference population 分层描述，<8 国不算相关 |
| 12c | 缺失数据处理 | 2.2; 2.3; 2.5 | Partial | 元数据缺失编码 Unspecified（不插补），未报告各指标逐变量缺失国年数，内连接/剔除的源记录数未入文 |
| 12d | 抽样策略与权重 | 2.4 | N/A | 全量公开汇总数据，明示“Analyses were unweighted” |
| 12e | 敏感性分析 | 2.4; 3.3; Table 2 | Reported | 南非除外、2015 起、injury-only、Reported 覆盖、去病/通勤、≤10 阈值、留一国家，阈值阈值口径明示为事后者 |
| 13a | 各阶段参加（国家-年）数 | 3.1; Figure 1 图注 | Reported | 420/55（2002–2025），2010 起 353/54，2015 起 255/51，横断面 55→54 |
| 13b | 未参加原因 | 2.2 | Partial | 未给原始 ILOSTAT 记录到 420 国年的逐级排除计数 |
| 13c | 流程图 | Figure 1 图注; `figures/Figure1.png/.tif` | Reported | Figure 1–4 已生成（600 dpi PNG + TIFF，`figure_sources.json` 记录来源与断言）；Figure 1 流程图 3,440/234 与 2,680/130 → 420/55 → 55 → 54 |
| 14a | 参与者特征（含暴露/混杂分布） | 3.1; Table 1 | Reported | 最新年 55 国：年份、coverage、case definition、收入组、中位数/IQR |
| 14b | 各变量缺失数 | Table 1; 3.1; Table 3 | Partial | coverage 3/7、case definition 7、reference population 24 已报，暴露/结局本身无缺失说明 |
| 14c | 随访时间概述 | 3.1; 3.5 | Reported | 面板 2002–2025 不平衡，41/55 国 ≥3 年 |
| 15 | 报告结局事件数或汇总测量 | 3.2; Table 2 | Reported | 55 国横断面以每 10 万率、比例呈现，ρ 与 bootstrap CI、弹性与 rate ratio |
| 16a | 主要结果（含 CI） | 3.2; Table 2 | Reported | ρ=0.373 (p=0.005; bootstrap 95% CI 0.059–0.633)，弹性 0.231 (SE 0.091)，RR 1.17 (1.04–1.33) |
| 16b | 类别边界 | 2.4; Table 2 | Reported | 收入组四级，敏感性阈值 2015、≤10/10 万明示 |
| 16c | 绝对风险 | — | N/A | 相关性生态分析，无绝对风险量 |
| 17 | 主要发现的总结 | 4. DISCUSSION ¶1 | Reported | 弱到中等、口径敏感、无国内纵向支持 |
| 18 | 局限性 | 4. Limitations | Reported | 生态学、54 国无低收入、口径与分母差异、事后阈值、留一国家影响、面板不均衡、按固定收入组 |
| 19 | 审慎解释 | 4. DISCUSSION ¶2–5 | Reported | 只作相关性描述，不比个体风险，点名 Isik [12]、Kahraman [13] |
| 20 | 结论的可推广性 | 4. Limitations; Conclusions | Reported | 限定 55 国配对统计与报告体系 |
| 21 | 资金 | DECLARATIONS (Funding) | Reported | 投稿版已填：无特定资助（no specific grant）；作者块、利益冲突、贡献、AI 使用披露、伦理、数据可得性（含公开仓库链接）均已填写 |
| 22 | 参考文献 | References | Reported | 16 条，3 条 Industrial Health 本刊自引 [3][5][11]，ID 14–15 为官方数据源 |

## 汇总

| 状态 | 条数 | 条目 |
|---|---:|---|
| Reported | 28 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12e 13a 13c 14a 14c 15 16a 16b 17 18 19 20 21 22 |
| Partial | 3 | 12c 13b 14b |
| Pending | 0 | — |
| N/A | 3 | 6b 12d 16c |

说明：34 个展开子项中 Reported 28、Partial 3（12c/13b/14b，均涉及源记录排除计数与逐变量缺失数）、Pending 0、N/A 3。投稿版 `Manuscript_draft_v0.4_submission.md` 已补作者块、全部 DECLARATIONS 与公开仓库链接；12c/13b/14b 的明细见 `Table_S1_country_latest_year.md`。

## 下一步

1. [已完成 2026-12-23 13:52] 生成 Figure 1–4（`figures/Figure1–4.png/.tif`、`figure_sources.json`、`make_figures.py`），对应 13c。
2. [已完成 2026-12-23] 门 B 对抗自审（`对抗自审_v01.md`）→ v0.2/v0.3/v0.4；Table S1（`Table_S1_country_latest_year.md`）；公开仓库 `ilostat-informality-fatal-injury-ratios`；v0.4 投稿版 `Manuscript_draft_v0.4_submission.md`（作者块 + 声明 + 仓库链接）并通过 writing_check、gate_text、writing-gate。
3. 按 Industrial Health 排版投稿 DOCX（上标引用、三线表、图题页、STROBE/Table S1 附表），门 A 逐页目检，Cover Letter 与投稿。

（本表 2026-12-23 自动事件轮次对照 `Manuscript_draft_v0.4_submission.md` 更新；稿件本体未改。）
