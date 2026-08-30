# 1. Task Goal

使用当前仓库中已经采集完成的 28 份 Steam Cleaner Raw JSON，从真实市场数据中提取市场表达，再人工归纳出一版市场 Concept / 方向 Draft。

本轮需要判断：

> 现有数据是否足够支撑运营需要的业务结果？

本任务不是为了验证 API 技术，不是为了自动化，也不是为了编写算法。

最终希望初步整理出五类业务方向：

1. 使用场景 / `USE_CASE`
2. 卖点 / `SELLING_POINT`
3. 痛点 / `PAIN_POINT`
4. 产品形态 / `PRODUCT_FORM`
5. 用户问题 / `USER_QUESTION`

# 2. Inputs

分析人员使用：

```text
data/raw/**/*.json
docs/validation/steam_cleaner/RAW_SOURCE_INVENTORY.md
```

`docs/validation/steam_cleaner/RAW_SOURCE_INVENTORY.md` 说明每个 JSON 的平台、Provider、API / Capability、数据内容和当前角色。

不要求阅读 `docs/` 下其他历史设计文档。本任务不调用新的 API。

建议执行顺序：

1. 根据 Raw Source Inventory 逐一检查 28 份 JSON。
2. 将有业务意义的原始市场表达登记到 Output A。
3. 基于真实表达人工归纳 Concept Direction Draft。
4. 标记重复、歧义、弱证据和待 Review 项。
5. 对五类 Concept 分别做数据充分性判断。

# 3. Output A - Market Expression Corpus

第一份输出：

```text
data/interim/steam_cleaner_market_expressions.csv
```

建议字段：

| 字段 | 说明 |
| --- | --- |
| `platform` | `Amazon` / `Google` / `TikTok` / `Instagram` / `YouTube` |
| `api_capability` | 实际来源，例如 `Search`、`Autocomplete`、`TT-17`、`Comments` |
| `raw_file` | 对应 Raw JSON 的仓库路径 |
| `evidence_type` | 业务证据类型，例如 `Search Query`、`Related Search`、`Product Title`、`Video Caption`、`Comment`、`Review`、`Question`、`Trend Related Query` |
| `original_text` | Raw 中的原始文本，必须保留 |
| `cleaned_expression` | 去除明显格式噪音后的人类可读表达 |
| `notes` | 重复、歧义、无业务意义、缺失或其他需要复核的备注 |

原则上，一行记录一条可追溯的市场表达。相同文字来自不同平台、不同内容或不同 Raw 时，不要无痕合并。

## 清洗规则

- 必须保留原始文本。
- 不允许因为清洗而丢失平台、API 或 Raw 文件来源。
- 可以处理空格、Unicode、HTML 和明显格式噪音。
- 不随意删除 `not`、`no`、`without`、`for` 等可能改变语义的词。
- 不随意删除数字和单位。
- 不需要为了“干净”而过度清洗。
- 明显没有业务意义的内容可以在 `notes` 中标记，不要直接无痕删除。

这份表需要回答：

> 当前 28 份 Raw 中，市场真实出现了哪些表达？

# 4. Output B - Concept Direction Draft

第二份输出：

```text
data/outputs/steam_cleaner_concept_draft.csv
```

建议字段：

| 字段 | 说明 |
| --- | --- |
| `concept_type` | 只能使用五个允许值之一 |
| `concept` | 人工总结出的简短市场方向 |
| `representative_expressions` | 支持该 Concept 的真实表达，建议 3-5 条 |
| `supporting_platforms` | 出现相关表达的平台 |
| `support_notes` | 简单说明支持情况，不设计复杂评分算法 |
| `business_use` | 用中文说明运营应如何理解这个方向 |
| `uncertainty` | 记录是否需要合并、拆分、改名、改类型或进一步 Review |

`concept_type` 只允许：

```text
USE_CASE
SELLING_POINT
PAIN_POINT
PRODUCT_FORM
USER_QUESTION
```

Concept 示例：

| Concept | 示例业务理解 |
| --- | --- |
| `Car Cleaning` | 汽车清洁场景 |
| `Couch Cleaning` | 沙发和软装清洁场景 |
| `Grease Removal` | 厨房重油污问题 |
| `Chemical-Free` | 不依赖刺激性清洁剂的卖点 |
| `Handheld` | 便携手持产品形态 |
| `Surface Safety` | 用户对不同表面是否安全的疑问 |

`representative_expressions` 必须来自 Output A，并能追溯到 Raw。不要只写人工总结后的 Concept 名称。

如果 `car detailing` 是否属于 `Car Cleaning` 尚不确定，应在 `uncertainty` 中标记为需要 Review，不要强行做最终判断。

# 5. Important Boundary

本轮 Concept Draft 是人工分析草稿，不是最终业务规则。

分析人员可以提出：

- 哪些表达可能属于同一个 Concept；
- 哪些表达或 Concept 可能需要拆开；
- 哪些分类不确定；
- 哪些方向证据较弱；
- 哪些内容可能只是格式噪音或缺乏业务意义。

不要自行冻结最终 Concept、合并关系或分类。最终判断由后续 Review 决定。

# 6. Data Sufficiency Assessment

完成 Expression Corpus 和 Concept Draft 后，对五类输出分别给出一个简短结论。

## Existing Data Sufficiency

| Concept Type | 允许的判断 |
| --- | --- |
| `USE_CASE` | `SUFFICIENT` / `PARTIAL` / `INSUFFICIENT` |
| `SELLING_POINT` | `SUFFICIENT` / `PARTIAL` / `INSUFFICIENT` |
| `PAIN_POINT` | `SUFFICIENT` / `PARTIAL` / `INSUFFICIENT` |
| `PRODUCT_FORM` | `SUFFICIENT` / `PARTIAL` / `INSUFFICIENT` |
| `USER_QUESTION` | `SUFFICIENT` / `PARTIAL` / `INSUFFICIENT` |

每个判断必须简要说明 Raw 证据基础和原因。

如果判断为 `PARTIAL` 或 `INSUFFICIENT`，不要只写“多抓一点数据”。必须具体说明：

- 缺少哪类业务信息；
- 当前哪些 Raw 或 Evidence 无法支持；
- 希望补充什么类型的 Evidence。

是否调用现有 API，或考虑新的 API、Browser Automation、Yingdao、Playwright，由项目负责人后续决定。分析人员本轮不执行这些动作。

# 7. Acceptance

任务完成时至少满足：

1. 已检查当前 28 份 Raw。
2. 主要有业务意义的市场表达已经进入 Expression Corpus。
3. 每条表达可以追溯到 Platform、API / Capability 和 Raw file。
4. 已形成五类 Concept 的初步 Draft。
5. Concept 使用真实市场表达作为支撑。
6. 不确定项已经明确标记。
7. 已给出五类数据充分性判断及原因。
8. 没有调用新 API。
9. 没有修改 Raw。
10. 没有编写自动化处理代码。
