# Processing and Engineering Baseline

> **Authority:** Q5 Process Framework + Q6.1 Runtime Shape + Q6.2 Research Run + Q6.3 Broad/Deep Integration
> **Status:** Responsibilities baselined; detailed algorithms and architecture open
> **Last updated:** 2026-08-30

## 1. 本文职责与边界

本文是进入 Software Architecture 前的直接上游，定义：

- Raw 到运营结果必须经过哪些职责；
- 哪些横向约束必须贯穿全链；
- V0.1 的产品运行形态；
- Research Run 的资产和状态语义；
- Broad/Deep 如何进入同一处理链。

本文冻结职责边界和产品语义，不冻结 Python package layout、database schema、Web framework、background job technology、语义算法或 deployment architecture。

## 2. Process Contract

**Current Baseline**

~~~mermaid
flowchart LR
    A["Raw"]
    B["Source Adapter"]
    C["Common Evidence"]
    D["Evidence Eligibility"]
    E["Atomic Business Expression Extraction"]
    F["Expression Normalization"]
    G["Semantic Relation"]
    H["Concept Formation"]
    I["Concept Typing"]
    J["Evidence Support"]
    K["Business Output"]
    L["Human Review"]

    A --> B --> C --> D --> E --> F --> G --> H --> I --> J --> K --> L
~~~

这是责任合同，不表示每一步必须是一个服务、进程、目录、数据库表或模型调用。

## 3. 各阶段职责

| 阶段 | 负责什么 | 不能偷做什么 |
| --- | --- | --- |
| Raw | 保存 Provider 原始响应与请求上下文 | 覆盖历史、伪装缺失、直接当业务结论 |
| Source Adapter | 理解 source schema，映射可用字段并保留原路径语义 | 无证据地合并跨 source 语义 |
| Common Evidence | 表达共享证据语义、文本、身份、上下文和 provenance | 抹平 metric、time、region 差异 |
| Evidence Eligibility | 判断 relevant、context-only 或 out-of-scope | 用 Steam Cleaner 特例当通用规则 |
| Atomic Expression Extraction | 从 Evidence 提取 0/1/多个最小业务表达 | 把整段内容自由总结成 Concept |
| Expression Normalization | 保留原文并处理可审查的表达差异 | 覆盖原文或删除否定、单位 |
| Semantic Relation | 判断同义、上下位、相关或不确定关系 | 把字符串相似直接当语义相同 |
| Concept Formation | 基于 expressions 形成业务抽象 | 无证据创造方向 |
| Concept Typing | 归入五类顶层 Taxonomy | 用 source 类型代替业务类型 |
| Evidence Support | 聚合独立 Evidence 与来源支持 | 混加不同 measurement scale |
| Business Output | 提供简洁主表与可展开详情 | 把技术字段塞满主表 |
| Human Review | 保存接受、拒绝、改名、合并、拆分等人工知识 | 覆盖 Candidate 或丢失 Review history |

## 4. 处理原则

### 4.1 一条 Evidence 可产生 0/1/多个表达

一段 caption 可同时包含场景、卖点和痛点，也可能与研究无关。不能强制“一条 Evidence = 一个 Concept”。

### 4.2 Original text 永远保留

Normalization 产生新字段或新资产，不覆盖原文。清洗、切分、翻译或规范化都必须能回到原始文本与 Raw field path。

### 4.3 Concept 是 evidence-backed abstraction

Concept 不是词频最高的字符串，也不是模型自由总结，而是对一组可追溯业务表达的可审查抽象。

### 4.4 完整 traceability

~~~text
Concept
-> Expression
-> Evidence
-> Raw
-> Source / Acquisition Attempt
~~~

Analysis Version / Revision 也必须进入链路。

### 4.5 Machine Candidate 与 Human Review 分开

Machine output 是候选；Human Review 是独立 Human Knowledge。Review 后结果不能反向抹掉原 Candidate。

### 4.6 语义判断与统计事实分开

- car detailing 与 car cleaning 是否同一 Concept：语义判断；
- 多少独立 Evidence Unit 支持它：统计事实；
- 是否标为高频：基于统计与业务规则的展示判断。

三者必须可分别复核和版本化。

### 4.7 Measurement scale 不混加

Evidence Count、Source Coverage、Raw Occurrence、native entity count、views、likes、comments、rating、review count、Trends index、Rising percentage 和 Provider order 不是同一维度。它们可以并列成为 support context，但不能未经定义相加为“市场分数”。

## 5. 横向约束

### 5.1 Provenance / Lineage

至少能回答：

- 来自哪个 platform/provider/capability；
- 属于哪个 Run 和 Acquisition attempt；
- 来自哪个 Raw snapshot 和 field path；
- 经过哪个 adapter / analysis version；
- 被哪些 Expression / Concept 使用。

### 5.2 Missingness / Data Quality

必须区分：字段不存在、显式 null、空字符串/数组、能力不适用、未抓取、请求失败、succeeded-empty、pagination 未继续和 Provider 明示 partial。缺失不是零，失败也不是“没有市场表达”。

### 5.3 Identity / Dedup

必须区分：Raw record、source-native entity、文本重复、不同 entity 使用相同表达、跨 source 相似对象和语义相近表达。Dedup 不能无痕删除 provenance。

## 6. Open 处理规则

- RELEVANT / CONTEXT_ONLY / OUT_OF_SCOPE 细则；
- Atomic Expression 最小粒度；
- expression subtype；
- Normalization 允许操作；
- Semantic Relation 枚举与判定；
- Concept merge/split 与命名；
- 高频/支持度公式；
- 来源与 Evidence Unit 权重；
- LLM / embedding / rules / hybrid；
- 跨语言处理；
- 跨 Run Concept identity。

当前冻结的是“谁负责什么、不能丢什么”，不是 Steam Cleaner 专属算法。

## 7. Q6.1 — V0.1 Product Runtime Shape

### Current Baseline

> V0.1 是 Python-first Internal Operator Web Application。

Python-first 表示研究核心由 Python 承载；Web Application 表示运营通过网页完成完整闭环，不把 CLI、Notebook 或离线脚本当 operator experience。技术栈尚未冻结，FastAPI/HTMX、SQLite 等只属于 Candidate。

### 用户主流程

~~~text
New Research
-> 输入 Product Seed + Market
-> 创建 Research Run
-> 查看 Run Progress
-> 查看 Concept Result
-> Human Review
-> Saved Research Asset
-> History / Reopen
~~~

### 四个界面概念

| 界面概念 | 运营任务 |
| --- | --- |
| New Research | 输入 Product Seed + Market，创建新 Run |
| Run / Progress | 查看各 source acquisition 和 processing 进度 |
| Result & Review | 查看五类 Concept、展开 Evidence、保存 Review |
| History | 重新打开历史 Run、结果和 Review |

这些是产品能力边界，不等同于四个固定 URL 或组件。

### Runtime 语义

- Run 生命周期不依附浏览器页面；
- 多 source 允许 Partial；
- 单 source 失败不必然使 Run 失败；
- 同一产品再次研究默认新建 Run；
- Concept 可展开看 Evidence；
- Machine result 与 Human Review 分开保存；
- History 是一等能力。

## 8. Q6.2 — Research Run as Asset Root

### 定义

> Research Run = 针对某个 Product Seed + Market，在某个时间点发起的一次独立市场研究快照，是所有研究资产的根。

### Run-owned assets

1. Run input / context；
2. Acquisition attempts / status；
3. Raw snapshots；
4. Common Evidence；
5. Atomic Expressions；
6. Semantic Relations（若产生）；
7. Machine Candidate Concepts；
8. Evidence Support；
9. Human Review；
10. Final / Accepted Result；
11. Analysis Version / Revision。

“必须作为资产考虑”不等于每项一个表或文件。

### 资产语义

| 资产 | 当前语义 |
| --- | --- |
| Raw / Acquisition History | 不覆盖；保留当时观察和执行事实 |
| Evidence / Expression / Concept | 可重新生成，但仍持久化以支持审计、比较和 reopen |
| Human Review | 独立 Human Knowledge，不被重分析覆盖 |
| Final / Accepted Result | 关联具体 Candidate/Revision 和 Review |
| Analysis Version / Revision | 解释规则、模型和输入集合 |

### 多 Revision

~~~text
Run
  ├─ Analysis Revision V1: Broad-only
  └─ Analysis Revision V2: Broad + Deep
~~~

Revision 支持比较 Concept 增减、support 变化、Deep 业务增益、算法版本变化和 Review 适用性。

## 9. 三个独立状态维度

### Run Phase

概念性状态：

~~~text
CREATED
ACQUIRING
PROCESSING
RESULT_READY
FAILED
~~~

最终 state machine、transition、retry 和 cancelled 等仍 Open。

### Source Coverage

~~~text
COMPLETE
PARTIAL
~~~

它描述 Run 相对 acquisition profile 的来源覆盖，不是 Concept 的来源数或 API request status。

### Human Review

~~~text
UNREVIEWED
IN_REVIEW
REVIEWED
~~~

三维不得压成一个长状态。RESULT_READY + PARTIAL + REVIEWED 是合法组合。

## 10. Q6.3 — Broad / Deep 与处理链

Broad 与 Deep 是同一 Run 下两种 Acquisition Role：

- Broad 从 Product Seed 出发，提供 breadth / coverage；
- Deep 从 Broad 发现的 entity / direction 出发，提供 enrichment；
- Acquisition method 可替换；
- 两者 Raw 都进入共享 Common Evidence 和 semantic processing；
- Deep 不默认每次执行。

### V0.1 阶段式运行

~~~mermaid
flowchart LR
    A["CREATED"]
    B["BROAD ACQUISITION"]
    C["EVIDENCE PROCESSING"]
    D["SEMANTIC ANALYSIS"]
    E["RESULT_READY"]
    F["HUMAN REVIEW"]

    A --> B --> C --> D --> E --> F
~~~

V0.1 不需要先引入复杂 streaming/event-driven orchestration。阶段式执行仍允许 Acquisition Unit 逻辑独立和部分失败。

~~~text
Amazon      SUCCESS
Google      SUCCESS
TikTok      SUCCESS
Instagram   FAILED
YouTube     SUCCESS

Run Phase       = RESULT_READY
Source Coverage = PARTIAL
~~~

### Fault isolation

- 每个 Acquisition Unit 保存独立 attempt/status；
- source failure 不覆盖其他成功 Raw；
- processable Evidence 继续处理；
- 结果展示 Partial coverage；
- 只有可用 Evidence 无法形成有效结果或发生 Run-level failure 时才 FAILED；
- 有效结果门槛尚未设计。

## 11. V0.1 最小业务闭环

~~~text
网页输入新产品
-> 创建独立 Research Run
-> 执行已验证 Broad API capabilities
-> 保存 Raw 与 acquisition status
-> 形成 Common Evidence
-> 完成可追溯语义处理
-> 输出五类 Concept
-> 展示 Evidence Support
-> Human Review
-> 保存结果
-> History 可重新打开
~~~

这定义 V0.1 要闭合什么，不授权现在实现，也不冻结技术方案。

## 12. Q6.4 输入与边界

下一步只讨论 Processing Module Boundaries / shared vs source-specific responsibilities：

- Source Adapter 的最小职责；
- Common Evidence contract 的语义边界；
- eligibility、extraction、normalization、semantics、support 的共享程度；
- provenance/missingness/identity 如何贯穿；
- 确定性处理和模型判断的边界；
- 最小 vertical slice 如何验证。

Q6.4 不直接冻结完整 Software Architecture、Web/DB/queue 技术、production deployment、全部目录结构、完整 data schema 或 Walking Implementation。

## 13. 状态汇总

### Current Baseline

- Process Contract 和七条原则；
- 三类横向约束；
- Python-first Internal Operator Web Application；
- 四个界面概念和主流程；
- Research Run 定义、资产根和不覆盖语义；
- 多 Analysis Revision；
- 三个独立状态维度；
- V0.1 Broad-only 阶段主链；
- Partial source 与 fault isolation；
- History 和 Human Review 是一等能力。

### Working Assumption / Candidate

- Python 单体 Web 可作为 V0.1 实现方向；
- FastAPI/HTMX、SQLite 可在后续比较；
- 先用小 vertical slice 验证 Raw → Common Evidence；
- Deep 先作为运营选择后的 enrichment experiment。

### Validation Asset

- Steam Cleaner 28 Raw；
- 后续人工 Expression Corpus / Concept Draft；
- capability audit 和 existing evidence docs。

### Open / Not Yet Designed

- 处理细则与 module/package boundaries；
- persistence schema；
- state transitions、retry、resume、cancel；
- background execution；
- technical stack；
- architecture and deployment；
- Walking Implementation。
