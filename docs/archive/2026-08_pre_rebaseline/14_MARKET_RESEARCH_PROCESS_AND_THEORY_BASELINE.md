# Market Research Process and Theory Baseline V0.1

> **文档定位：** `BUSINESS + DATA + SEMANTIC PROCESSING / TEACHING BASELINE`
>
> **目标读者：** 需要一边推进工程、一边建立数据工程与 NLP 判断框架的产品负责人、运营和工程人员
>
> **当前产品方向：** `Solution C Operator MVP`
>
> **Golden validation seed：** `Steam Cleaner`
>
> **重要边界：** 本文不是 Software Architecture，不定义服务、数据库、队列、部署、类、接口或最终算法

---

## 如何阅读本文

这份文档首先是一份教学材料，其次才是一份工作 Baseline。它不要求读者先掌握数据工程、NLP 或机器学习术语，而是始终回答六个问题：

1. 这个理论概念是什么？
2. 它解决什么真实问题？
3. 它在当前项目里对应什么？
4. 用 Steam Cleaner 怎样理解？
5. 它带来什么工程原则？
6. 哪些已经确定，哪些仍未确定？

全文严格使用四种状态标签：

| 标签 | 含义 | 可以怎样使用 |
| --- | --- | --- |
| **【通用理论】** | 不依赖本项目、在数据工程/NLP/知识处理中普遍成立的概念 | 用来理解“为什么” |
| **【已验证事实】** | 已由当前仓库 Raw、Phase 1 数据现实或已确认业务合同支持的事实 | 可以作为当前工作的事实输入 |
| **【工作性推论】** | 为了把事实组织成可实施框架而提出的当前解释或建议 | 可以指导下一步，但必须允许验证后修订 |
| **【明确未决设计】** | 证据不足或本阶段刻意不冻结的规则、算法、技术或架构 | 不得被悄悄实现成既成事实 |

> 看到“示例”“可采用”“候选”“建议”时，不应自动理解为已经冻结。只有明确标注为【已验证事实】的内容，才属于本文确认的当前事实。

### 本文与现有文档的关系

- 本文不替代 [`00_PROJECT_BASELINE.md`](./00_PROJECT_BASELINE.md)、[`11_PHASE1_MULTI_SOURCE_EVIDENCE_CONSOLIDATION_AND_DATA_REALITY_MODEL.md`](../../evidence/phase1/11_PHASE1_MULTI_SOURCE_EVIDENCE_CONSOLIDATION_AND_DATA_REALITY_MODEL.md)、[`12_FUTURE_MARKET_RESEARCH_CAPABILITY_BLUEPRINT.md`](../future/12_FUTURE_MARKET_RESEARCH_CAPABILITY_BLUEPRINT.md) 或 [`13_SOLUTION_C_OPERATOR_MVP.md`](./13_SOLUTION_C_OPERATOR_MVP.md)。
- 本文把这些文档中已经出现的业务事实、数据现实和处理边界，整理成一条可学习、可讨论、可继续设计的知识链。
- 若本文中的工作性推论与后续真实实验冲突，应修改推论，而不是修改事实。
- 本文中的 `Bronze / Silver / Gold` 是理解数据成熟度的概念模型，不等于已经批准的存储分层或系统部署架构。

### 一句话总览

```text
Product Seed
→ 自动采集市场数据
→ 保留 Raw
→ Source Adapter 转换为 Common Evidence
→ 清洗与语义处理
→ 形成可追溯 Concept
→ 运营表与人工决策
```

---

## 目录

1. 我们在造什么
2. 完整理论地图
3. Acquisition 与松耦合
4. Raw / Bronze：为什么原始数据不能被覆盖
5. Source Adapter → Common Evidence
6. Data Quality：Missingness / Identity / Deduplication / Provenance / Lineage
7. Data Engineering → NLP 的分界
8. Atomic Expression Extraction
9. Normalization / Canonicalization
10. Semantic Resolution
11. Concept Formation
12. Taxonomy 与五类 Concept
13. Semantic Judgment vs Statistics
14. Evidence Support 与“高频”
15. Human-in-the-loop
16. 完整 Processing Framework
17. Steam Cleaner 与 28 份 Raw 的正确位置
18. Frozen vs Open
19. 工程决策检查表

---

# 1. 我们在造什么

## 理论概念

**【通用理论】** 一个数据产品的定义应来自它为用户完成的业务转换，而不是来自它当前使用的 API、脚本、模型或数据库。这里的核心转换是把分散的市场信号变成可供运营判断的、带证据的业务知识。

原始数据、文本片段、统计数字和 Concept 分别处于不同抽象层：

```mermaid
flowchart LR
    I["Product Seed + Market"]
    A["Market Acquisition"]
    R["Raw observations"]
    E["Common Evidence"]
    X["Expressions"]
    C["Concepts"]
    T["Operator table"]
    D["Operator decision"]

    I --> A --> R --> E --> X --> C --> T --> D
```

## 解决的问题

运营人员真正需要的不是 28 个 JSON，也不是一张词频表，而是：市场里反复出现了哪些使用场景、卖点、痛点、产品形态和用户问题；这些判断由哪些真实表达支撑；下一步是否值得继续研究或行动。

如果从技术名词开始定义产品，项目容易退化为“API 聚合器”“爬虫工程”或“模型演示”。如果从业务转换开始，采集工具和算法就会回到它们应有的位置：为证据到决策的链条服务。

## 本项目对应物

**【已验证事实】** 当前 Solution C Operator MVP 的最小输入是 `Product Seed + Market`，主要输出是五类、可追溯、可人工审核的 Concept 运营表。最终工具必须能对没有开发者预先准备 Raw 的新 Product Seed 发起采集并完成处理；只把已有 Steam Cleaner Raw 处理一次，不构成 MVP 完成。

**【工作性推论】** 可以把当前产品的稳定业务定义写成：

> 一个从 Product Seed 出发，自动获取多源市场证据，将其转换为可解释、可追溯、可人工修订的市场 Concept，并交付运营表的研究工具。

它不是普通搜索工具、单纯 NLP Pipeline、通用 Agent、自动选品系统或自主 GO/NO-GO 决策器。

## Steam Cleaner 示例

输入 `Steam Cleaner + US` 后，最终工具应自己完成 Broad Acquisition，保留本次运行的 Raw，把 Amazon 查询、Google 相关查询、TikTok caption、Instagram comment、YouTube title 等转换为共同证据，再形成例如 `Car Cleaning`、`Chemical-Free`、`Grease Removal`、`Handheld`、`Surface Safety` 等候选方向，并让运营看到原始支持证据。

这些名称在本文中只是教学示例。真实 Concept、计数和证据必须从实际数据及人工 Review 得出。

## 工程原则

> **产品的稳定核心是 `Seed → Evidence → Meaning → Concept → Decision`；Provider、采集方式、模型和存储只是可演进的实现手段。**

## 当前已定 / 未定

- **【已验证事实】已定：** 最终工具目标是 `Product Seed → 自动采集 → Common Evidence → 清洗/语义处理 → Concept → 运营表`。
- **【已验证事实】已定：** Broad Acquisition 属于可重复 MVP 的产品边界；Steam Cleaner 一次性离线处理只是 walking slice。
- **【明确未决设计】未定：** Software Architecture、运行时拓扑、数据库、队列、技术栈、最终算法和 Agent 形态。

---

# 2. 完整理论地图

## 理论概念

**【通用理论】** 数据从“外部观察”变成“业务知识”时，会经历抽象、约束和解释逐步增加的过程。Medallion 的 Bronze / Silver / Gold 可帮助理解数据成熟度；NLP Pipeline 可帮助理解文本怎样从字符串变成语义单元；Knowledge Formation 可帮助理解多个表达怎样形成业务 Concept。

三者可以被放在一张地图里，但不能误认为已经决定了物理架构。

```mermaid
flowchart TB
    U["Operator input<br/>Product Seed + Market"]

    subgraph A["Acquisition — how observations enter"]
        A1["Broad discovery"]
        A2["Selective / deep enrichment"]
        A3["API / Yingdao / Playwright / other"]
    end

    subgraph B["Bronze — what was observed"]
        B1["Immutable provider Raw"]
        B2["Request / collection context"]
    end

    subgraph S1["Silver — evidence engineering"]
        S11["Source Adapter"]
        S12["Common Evidence"]
        S13["Quality / missingness / identity"]
        S14["Eligibility"]
    end

    subgraph S2["Silver — semantic processing"]
        S21["Atomic Expression Extraction"]
        S22["Normalization / Canonicalization"]
        S23["Semantic Resolution"]
    end

    subgraph G["Gold — business knowledge"]
        G1["Concept Formation"]
        G2["Concept Typing"]
        G3["Evidence Support + Statistics"]
        G4["Operator Table"]
        G5["Human Review"]
    end

    U --> A1
    U --> A2
    A3 --> A1
    A3 --> A2
    A1 --> B1
    A2 --> B1
    B2 --> B1
    B1 --> S11 --> S12 --> S13 --> S14
    S14 --> S21 --> S22 --> S23
    S23 --> G1 --> G2 --> G3 --> G4 --> G5
    G5 -. "correction / feedback" .-> S23
    G5 -. "new evidence need" .-> A2
```

## 解决的问题

这张地图防止四种常见混淆：

1. 把“怎样采到”混成“数据是什么意思”；
2. 把字段清洗混成语义判断；
3. 把表达出现次数混成市场需求；
4. 把机器候选混成最终业务结论。

## 本项目对应物

**【已验证事实】** Phase 1 已观察来自 Amazon、Google、TikTok、Instagram、YouTube 的 28 份 Steam Cleaner Raw，并确认 Query Expression、Product Expression、Content Expression、Consumer Voice、Trend Context 等证据类别及 provenance、missingness、identity、time、region、metric 语义边界。

**【工作性推论】** 这些事实足以建立 Processing Framework 的逻辑顺序，但不足以确定生产系统的物理组件。本文因此冻结“阶段职责和不变量”，不冻结“服务边界和技术实现”。

## Steam Cleaner 示例

`steam cleaner for car` 可能来自 Amazon Autocomplete；它首先是 Raw 中一个 Provider 字段，然后经 Adapter 成为 Query Expression，再经表达抽取保留为一个候选表达，随后才可能支持 `Car Cleaning` Concept。任何环节都不应让原始文字和来源消失。

## 工程原则

> **越往下游，业务解释越强；越往上游，越必须忠实保留外部事实。**

## 当前已定 / 未定

- **【已验证事实】已定：** Acquisition、Raw、Evidence Engineering、Semantic Processing、Concept 与 Human Review 是不同责任层。
- **【工作性推论】已定为理解模型：** Bronze / Silver / Gold 用于沟通数据成熟度。
- **【明确未决设计】未定：** 这些层是否对应目录、表、数据库、服务、任务或部署单元。

---

# 3. Acquisition 与松耦合

## 理论概念

**【通用理论】** Acquisition / Ingestion 负责把外部事实带进系统；Loose Coupling 要求下游依赖稳定的业务合同，而不是依赖某个 Provider 的 JSON 形状。Adapter Pattern 则把 Provider-specific response 翻译成下游理解的证据语言。

研究策略和采集手段是两个正交维度：

- `Broad / Deep` 回答“怎样研究、研究多广或多深”；
- `API / Yingdao / Playwright / Browser / Scraper` 回答“怎样取得数据”。

```mermaid
flowchart LR
    R["Research requirement<br/>Broad or Deep"]

    R --> A["Official / third-party API"]
    R --> Y["Yingdao / RPA"]
    R --> P["Playwright / Browser"]
    R --> S["Other collector"]

    A --> RA["Provider Raw"]
    Y --> RY["Provider Raw"]
    P --> RP["Provider Raw"]
    S --> RS["Provider Raw"]

    RA --> AD["Source-specific Adapters"]
    RY --> AD
    RP --> AD
    RS --> AD
    AD --> CE["Shared Common Evidence"]
    CE --> SP["Shared Evidence Processing<br/>and Semantic Reasoning"]
```

## 解决的问题

如果业务处理直接读取 `organic_results`、`aweme_info` 或某个自动化脚本的临时字段，一旦 Provider 改版或采集方法替换，整个语义处理都要重写。松耦合把变化隔离在 Acquisition 与 Adapter 附近。

## 本项目对应物

**【已验证事实】** 当前 Raw 的 Provider 包括 SerpApi 与 Scrape Creators；未来 Blueprint 也明确 API、影刀、浏览器自动化和未来 scraper 都只是 acquisition method。Broad 与 Deep 不等于某种固定工具。

**【工作性推论】** 当前最值得保护的接口不是“统一爬虫接口”，而是从 Provider Raw 到 Common Evidence 的语义合同。采集可替换，Evidence Processing 和 Semantic Reasoning 应共享。

## Steam Cleaner 示例

今天 `Amazon ProductReview` 可能来自 API；以后某类 Review 可能由影刀或 Playwright 获取。只要 Adapter 都输出带原文、产品身份、作者语境、时间、来源和 Raw reference 的 ProductReview Evidence，后面的表达抽取和 Concept Formation 不应因采集工具改变而推翻。

## 工程原则

> **Acquisition is pluggable; Evidence processing and semantic reasoning are shared.**

同时：可插拔不等于现在就建设通用 Provider Registry、Router、Plugin Architecture 或 Workflow Engine。先保护合同，再决定是否需要基础设施。

## 当前已定 / 未定

- **【已验证事实】已定：** 采集方式与研究策略分离；Provider provenance 必须保留。
- **【工作性推论】已定为框架原则：** 下游处理依赖 Common Evidence，不依赖某个 Provider 的原始 schema。
- **【明确未决设计】未定：** API/影刀/Playwright 的最终组合、影刀触发逻辑、抓取深度、自动路由、失败重试和调度架构。

---

# 4. Raw / Bronze：为什么原始数据不能被覆盖

## 理论概念

**【通用理论】** Raw/Bronze 保存尽可能接近外部响应的不可变观察。Immutability 意味着派生处理可以新增版本，但不能把原始事实改写成“清洗后的事实”。Reprocessing 意味着 Parser、规则或模型升级后，可以从同一份 Raw 重新计算。

## 解决的问题

没有 Raw，会失去四种能力：

- **纠错：** Parser 写错后无法重跑；
- **审计：** 无法回答一个 Concept 为什么出现；
- **比较：** 无法公平比较两个算法版本；
- **追责：** 无法区分 Provider 当时返回了什么与系统后来怎样解释。

## 本项目对应物

**【已验证事实】** 当前仓库包含 28 份 Steam Cleaner JSON Raw。Phase 1 对它们的结构、字段、身份、分页、时间、区域、缺失和指标语义做了事实调查。当前产品合同要求每次 Research Run 的 Provider Raw 独立保留，Processing 不得覆盖 Raw。

**【工作性推论】** Raw 除 payload 外，还需要能够关联本次请求/目标、采集时间、Provider/capability、成功或失败状态等 collection context；具体保存形态仍未确定。

```mermaid
flowchart TD
    S["Source response"] --> R0["Raw version R0"]
    R0 --> P1["Parser / rules V1"]
    R0 --> P2["Parser / rules V2"]
    P1 --> E1["Evidence V1"]
    P2 --> E2["Evidence V2"]
    E1 --> C1["Concept candidates V1"]
    E2 --> C2["Concept candidates V2"]

    P1 -. "never overwrite" .-> R0
    P2 -. "never overwrite" .-> R0
```

## Steam Cleaner 示例

三份 transcript 字段在当前 Raw 中实际为 JSON `null`。如果清洗时把它们直接改写为空字符串或删除字段，后续就无法区分“Provider 明确返回 null”“字段存在但为空”“字段缺失”“采集失败”这几种不同事实。

## 工程原则

> **Raw 只追加或版本化，不被清洗、补值、翻译、模型结果或人工结论覆盖。**

## 当前已定 / 未定

- **【已验证事实】已定：** Raw 必须保留；派生结果不得覆盖 Raw；Raw 应可作为 provenance 链的终点。
- **【工作性推论】已定为质量要求：** 重跑应引用同一 Raw 版本，算法比较应记录 processing version。
- **【明确未决设计】未定：** Raw 最终存文件系统、对象存储或数据库；目录、命名、保留期、压缩、加密、版本和归档策略。

---

# 5. Source Adapter → Common Evidence

## 理论概念

**【通用理论】** Schema Mapping 把源字段映射到共同业务语义；Canonical Data Model 让下游面对稳定对象；Anti-corruption Layer 防止外部系统的命名和结构污染内部业务模型。

统一的目标不是强迫所有 Raw JSON 长得一样，而是让下游能用一致方式处理真正需要理解的 Evidence，同时保留源差异。

## 解决的问题

Amazon suggestion、Google related query、TikTok caption、Instagram comment 和 Amazon review 的结构完全不同。如果全都压成一个 `text` 字段，作者身份、证据类型、父对象、时间、指标和来源会丢失；如果完全不统一，下游每一步都要重复写 Provider 判断。

## 本项目对应物

**【已验证事实】** Phase 1 已确认多种概念性 Evidence Object，包括 `ProductSeed`、`QueryExpression`、`RelatedQuery`、`TrendSignal`、`DiscoveryResult`、`ProductListing`、`ProductDetail`、`ProductExpression`、`ContentItem`、`ContentExpression`、`Transcript`、`ConsumerComment`、`ProductReview`、`PublicMetric`、`TemporalContext`、`RegionContext`、`PaginationState`、`SourceIdentity` 和 `EvidenceProvenance`。这些是概念类别，不是已批准的数据表或类。

**【工作性推论】** Common Evidence 的最小合同可以围绕以下问题组织：

| 问题 | 需要保留的信息 |
| --- | --- |
| 这是什么证据？ | evidence type / subtype |
| 原文是什么？ | original text / source-native value |
| 谁表达的？ | seller / creator / consumer / platform-derived context |
| 属于哪个独立对象？ | evidence unit identity / parent identity |
| 何时、何地观察？ | event time / collection time / market / region |
| 来自哪里？ | platform / provider / capability / Raw reference / field path |
| 缺失还是失败？ | missingness state / acquisition status |
| 数字是什么意思？ | metric type / unit / source semantics |

```mermaid
flowchart LR
    AR["Amazon Raw"] --> AA["Amazon Adapter"]
    GR["Google Raw"] --> GA["Google Adapter"]
    TR["TikTok Raw"] --> TA["TikTok Adapter"]
    IR["Instagram Raw"] --> IA["Instagram Adapter"]
    YR["YouTube Raw"] --> YA["YouTube Adapter"]

    AA --> CE["Common Evidence Contract"]
    GA --> CE
    TA --> CE
    IA --> CE
    YA --> CE

    CE --> Q["Query Expression"]
    CE --> PE["Product Expression"]
    CE --> CO["Content Expression"]
    CE --> CV["Consumer Voice"]
    CE --> TC["Trend Context"]
```

## Steam Cleaner 示例

- Amazon `suggestions[].value` 可适配成 Query Expression；
- TikTok `aweme_info` 中的 caption 可适配成 Content Expression；
- Instagram comment 可适配成 ConsumerComment，并保留其 parent Reel；
- Amazon review body 可适配成 ProductReview，并保留 ASIN、review identity 和 source field path；
- Google Trends Rising 只能成为带 source-native scale 的 TrendSignal，不能被伪装成普通文本次数。

## 工程原则

> **统一的是下游所需的 Evidence 语义，不是抹平所有 Raw 结构。**

## 当前已定 / 未定

- **【已验证事实】已定：** Evidence 类别必须保留来源、类型、身份、时间/区域、missingness 和 metric semantics。
- **【工作性推论】已定为合同方向：** Source-specific Adapter 输出共同证据语言，同时允许保留 source-specific extension。
- **【明确未决设计】未定：** Common Evidence 的最终 schema、字段名、类/表、序列化格式、schema evolution 和 Adapter 代码组织。

---

# 6. Data Quality：Missingness / Identity / Deduplication / Provenance / Lineage

## 理论概念

**【通用理论】** Data Quality 不只是“字段干净”。对研究系统而言，质量至少包括：是否知道缺了什么、是否知道两个对象是不是同一个、是否知道重复是抓取重复还是市场重复、是否知道结论来自哪里、是否能重建完整转换路径。

五个概念的分工如下：

| 概念 | 核心问题 | 不能被误解为 |
| --- | --- | --- |
| Missingness | 为什么没有值？ | 一律是空文本或零 |
| Identity | 哪个来源内对象是“它自己”？ | 跨平台天然同一实体 |
| Deduplication | 哪些重复记录应在某个目的下合并？ | 删除所有相同文字 |
| Provenance | 这个证据/结论从哪里来？ | 只保存平台名 |
| Lineage | 它经过哪些转换成为当前结果？ | 只保存最终 Raw 路径 |

## 解决的问题

如果没有这些区分：

- transcript `null` 可能被误判为“没有人说话”；
- 同一条内容翻页重复可能被算两次；
- 相同 query 在 Amazon 和 Google 同时出现，可能被错误删成一条；
- 一个 Concept 可能只剩漂亮标签，却无法证明由哪些市场表达支持；
- 清洗规则升级后，无法判断哪个结果由哪个版本生成。

## 本项目对应物

### Missingness

**【已验证事实】** 当前 28 份 Raw 存在字段缺失、显式 `null`、空值、能力不适用、未抓取、分页未继续等不同状态。三份 transcript 值在当前 Raw 中实际为 JSON `null`。Source 失败也不应被伪装成“零条证据”。

**【工作性推论】** Evidence 层至少应能区分：`OBSERVED_VALUE`、`EXPLICIT_NULL`、`EMPTY_VALUE`、`FIELD_ABSENT`、`NOT_APPLICABLE`、`NOT_REQUESTED`、`REQUEST_FAILED`、`NOT_FULLY_PAGINATED` 等语义；名字只是示意，最终枚举未冻结。

### Identity

**【已验证事实】** ASIN、TikTok content ID、Instagram media/reel ID、YouTube video ID、review/comment ID 等只在明确的 source scope 内提供身份。跨平台相似标题不证明同一产品或同一内容。

**【工作性推论】** Identity key 应包含平台/Provider scope 与 source-native ID；没有可靠 native ID 时，应保留“不确定身份”，而不是用标题强行造全局 ID。

### Deduplication

**【通用理论】** Dedup 是目的相关的。相同文字可能是采集重复，也可能是不同用户、不同平台或不同商品独立表达同一市场信号。前者可去重，后者可能正是 recurrence evidence。

**【工作性推论】** 至少要区分四层：Raw payload 重复、source entity 重复、Evidence Unit 重复、Expression/Concept 语义重复。每层的合并键与保留规则不同。

### Provenance

**【已验证事实】** 未来证据至少需要保留 platform、provider/acquisition method、capability/endpoint、query/seed/target、source-native identity、collection time、Raw reference、original field path 或等价定位。

### Lineage

**【工作性推论】** 对每个已接受 Concept，应能从当前结果沿链逆向回到：

```mermaid
flowchart RL
    C["Concept"] --> X["Expression / Phrase Candidate"]
    X --> E["Evidence Unit"]
    E --> R["Raw payload + field path"]
    R --> S["Source request / Provider"]

    C -. "processing version" .-> V["Rules / model / human decision"]
    X -. "extraction version" .-> V
```

其中 Provenance 描述每个对象的来源，Lineage 描述对象之间和处理版本之间的转换链。

## Steam Cleaner 示例

假设 `Car Cleaning` 由 `steam cleaner for car`、`car interior cleaning`、`car detailing` 支持：

- 不应把三个表达覆盖成一个字符串；
- 每个表达要指向自己的 Evidence Unit；
- Evidence Unit 要指向具体 Amazon suggestion、TikTok Content Item 或 YouTube item；
- 这些对象再指向 Raw 文件和字段位置；
- `car detailing` 是否与 `Car Cleaning` 同义，需保留语义判断和人工决策记录。

## 工程原则

> **任何“清理”都不能无声破坏缺失语义、独立身份或证据链；任何 Concept 都必须可追溯到 `Expression → Evidence → Raw → Source`。**

## 当前已定 / 未定

- **【已验证事实】已定：** Missingness、Identity、Provenance 是贯穿式约束；不同 Source 的身份不可凭相似文本强行统一。
- **【工作性推论】已定为框架原则：** Dedup 必须分层、可解释；Lineage 需要记录 processing/human decision context。
- **【明确未决设计】未定：** missingness 枚举、去重键/阈值、跨平台 entity resolution、lineage 存储方式、版本模型和审计界面。

---

# 7. Data Engineering → NLP 的分界

## 理论概念

**【通用理论】** Data Engineering 主要保证数据可读取、可解释、可定位、可重跑；NLP / Semantic Processing 主要判断文本表达了什么，以及不同表达之间是什么关系。前者解决结构和证据可靠性，后者解决语言与业务意义。

```mermaid
flowchart LR
    R["Provider Raw"]

    subgraph DE["Data / Evidence Engineering"]
        A["Parse + adapt"]
        Q["Quality states"]
        I["Identity + provenance"]
        EL["Eligibility"]
    end

    subgraph NLP["NLP / Semantic Processing"]
        X["Extract expressions"]
        N["Normalize without erasing meaning"]
        SR["Resolve semantic relations"]
        CF["Form Concepts"]
    end

    R --> A --> Q --> I --> EL
    EL -->|"meaning-bearing text + context"| X --> N --> SR --> CF
```

## 解决的问题

如果边界不清，团队会把“字段不存在”当成 NLP 问题，把“car 与 automobile 是否同义”当成清洗问题，或者在 Parser 中直接写死 Concept。结果是数据合同、算法与业务规则缠绕，难以测试和修订。

## 本项目对应物

**【已验证事实】** 当前 Source 的结构差异、conditional fields、lists/dicts、native IDs、time/region、pagination、missingness 和 provenance 属于 Evidence Engineering 必须处理的问题；表达等价、意图差异、作者语境、Concept 合并和类型判断属于后续语义问题。

**【工作性推论】** 可以用一个交接问题判断边界：

> 如果不理解句子业务含义，只根据 schema 与可确定规则能完成吗？

若能，通常更靠近 Data Engineering；若必须判断语言意图、上下位、否定、用途或运营行动等价性，通常进入 NLP / Semantic Processing。

## Steam Cleaner 示例

- 从 TikTok response 找到 caption、保留 content ID 和 Raw path：Data Engineering；
- 处理 Unicode、HTML、确定空值状态：Data Engineering；
- 判断 `no harsh chemicals` 与 `chemical free` 是否表达同一卖点：Semantic Processing；
- 判断 `handheld steam cleaner for car` 同时支持 Product Form 与 Use Case：Semantic Processing。

## 工程原则

> **先把证据变得可靠和可追溯，再让 NLP 解释它；NLP 输出不能反向改写 Raw 事实。**

## 当前已定 / 未定

- **【已验证事实】已定：** Structure Extraction / Evidence Preparation 与语义判断分开。
- **【工作性推论】已定为接口原则：** NLP 输入应是带来源、身份和上下文的 eligible Evidence，而不是无法解释的纯文本袋。
- **【明确未决设计】未定：** 交接对象的最终 schema、批处理/流式方式、各步由规则还是模型实现。

---

# 8. Atomic Expression Extraction

## 理论概念

**【通用理论】** Atomic Expression 是一段足以承载一个可判断意义、又尽量不混合多个独立业务命题的最小表达单元。它不是机械意义上的 token，也不一定等于一句话；“atomic”是相对于当前业务任务而言。

可以区分三个对象：

| 对象 | 说明 | 示例 |
| --- | --- | --- |
| Evidence Unit | 一个独立来源对象 | 一条 query、一个 listing、一个 Content Item、一条 review/comment |
| Atomic Expression | 从 Evidence Unit 中抽出的意义单元 | `handheld`、`for car interiors`、`without harsh chemicals` |
| Concept | 多个表达经语义判断形成的运营方向 | `Handheld`、`Car Cleaning`、`Chemical-Free` |

## 解决的问题

整段 caption 或 review 太粗，会把多个意义混在一起；单词切分太细，会破坏否定、用途和修饰关系。没有合理的表达粒度，后续 normalization、semantic merge 和 Concept Formation 都会失真。

## 本项目对应物

**【已验证事实】** Provider-native 的 autocomplete、suggestion、related query、question 等完整表达应保留，不应首先被降解成孤立单词。Free text 则可能包含多个可用表达。`not`、`no`、`without`、`for`、数字和单位都可能改变意义，不能因传统 stopword 或清洗习惯而随意删除。

**【工作性推论】** Atomic Extraction 应同时支持：

1. **Native expression preservation：** Provider 已给出的完整查询表达整体保留；
2. **Free-text segmentation：** 从 title/caption/description/review/comment 中识别一个或多个意义片段；
3. **Context retention：** 表达仍能回到原 Evidence Unit 和必要上下文；
4. **Multi-meaning support：** 一个原句可产生多个表达，一个表达也可支持多个候选 Concept。

## Steam Cleaner 示例

句子：

```text
Can I use this handheld steam cleaner on leather seats without harsh chemicals?
```

教学性拆分可能包括：

- `handheld steam cleaner` → Product Form 候选；
- `use ... on leather seats` → Use Case / suitability 候选；
- `without harsh chemicals` → Selling Point 候选；
- 整个问句 → User Question 候选。

这不是已经批准的自动切分结果。它说明“一个句子、一条证据、一个 Concept”之间并非一一对应。

## 工程原则

> **尽量原子化，但不以破坏否定、数量、单位、对象、用途和问句意图为代价。**

## 当前已定 / 未定

- **【已验证事实】已定：** 原始文字必须保留；Provider-native 完整表达不能被单词频次取代；表达必须保持 provenance。
- **【工作性推论】已定为职责：** Extraction 产生意义候选，不负责最终 Concept 合并或最终分类。
- **【明确未决设计】未定：** atomic expression 的精确粒度、句法/规则/LLM 方法、n-gram 边界、重叠表达政策和多语言处理。

---

# 9. Normalization / Canonicalization

## 理论概念

**【通用理论】** Normalization 减少不影响意义的表面差异；Canonicalization 为可确认等价的对象选择标准表示。二者都不是“把相似内容都变成一样”。

可以分为三层：

1. **Deterministic string normalization：** Unicode、空白、大小写、明确的格式噪音；
2. **Lexical normalization：** 可解释的拼写、单复数、连字符等表面变体；
3. **Semantic canonicalization：** 在确认业务等价后，把多个表达映射到一个 canonical Concept，同时保留原表达。

## 解决的问题

不做 normalization，`chemical-free`、`Chemical Free`、`chemical  free` 会被无意义地分开；做得过头，`safe for leather` 与 `not safe for leather`、`high pressure` 与 `high temperature` 又会被错误合并。

## 本项目对应物

**【已验证事实】** 当前处理允许明确的 whitespace、case、Unicode、safe punctuation、exact duplicate 和明显格式噪音处理；不得静默删除数字、单位、产品属性、作者语境、trend semantics 或否定词。

**【工作性推论】** 最安全的设计是同时保留：

```text
original_text
prepared_text
normalized_expression
normalization_actions
```

字段名未冻结；关键是每次变换可解释、可回放，且 canonical label 不覆盖 source expression。

## Steam Cleaner 示例

- `chemical-free` / `chemical free`：可能是低风险表面归一；
- `sofa cleaning` / `couch cleaning`：需要语义和业务判断，不能只当字符串清洗；
- `car cleaning` / `car detailing`：可能是父子或相关关系，不能因词向量相近直接 canonicalize；
- `1.5 L tank`：数字与单位必须保留。

## 工程原则

> **Normalization 只消除已知无意义差异；Canonicalization 只在语义等价有依据时发生；原表达永不被 canonical label 覆盖。**

## 当前已定 / 未定

- **【已验证事实】已定：** 只做必要清洗，保留意义敏感内容和原始表达。
- **【工作性推论】已定为审计原则：** 记录 normalization action，并区分字符串规范化与语义 canonicalization。
- **【明确未决设计】未定：** 具体 normalization 表、词形策略、拼写纠错、语言检测、单位规范、canonical label 生成方式。

---

# 10. Semantic Resolution

## 理论概念

**【通用理论】** Semantic Resolution 判断两个表达之间的意义关系，而不只是计算字符串相似度。常见关系包括等价、上下位、相关、冲突、不同和不确定，但具体关系集合必须服务业务判断。

```mermaid
flowchart TD
    A["Expression A"] --> J{"Business meaning<br/>and operator action"}
    B["Expression B"] --> J

    J --> S["Equivalent candidate"]
    J --> P["Parent / child"]
    J --> R["Related"]
    J --> D["Distinct or conflicting"]
    J --> U["Uncertain → review"]

    S --> M["Eligible for same Concept"]
    P --> K["Keep relationship; do not auto-merge"]
    R --> K
    D --> K
    U --> H["Human decision"]
```

## 解决的问题

文本相似不等于业务等价，文本不同也不等于业务不同。错误合并会丢掉市场方向；过度拆分会把同一方向稀释成大量碎片。Semantic Resolution 的目标不是追求最少 Concept，而是保护对运营行动有意义的边界。

## 本项目对应物

**【已验证事实】** 当前业务已明确 Phrase Candidate 不等于 Concept，映射可能多对多；只有足够确定的同义候选才适合合并，父子、相关和不确定关系不应自动合并。最终判断不能只依赖 edit distance、co-occurrence、embedding 或句子形式。

**【工作性推论】** 可使用 `SAME_CONCEPT / PARENT_CHILD / RELATED / DISTINCT / UNCERTAIN` 作为教学词汇说明判断类型，但它们在本文中不是最终数据库 enum、阈值合同或完整 relation ontology。

## Steam Cleaner 示例

- `steam cleaner for car` ↔ `car steam cleaner`：可能是同一 Concept；
- `couch cleaning` ↔ `sofa cleaning`：可能是同一 Concept；
- `car cleaning` ↔ `car detailing`：可能是上下位或相关；
- `handheld` ↔ `portable`：相关，但 Product Form 与利益点可能不同；
- `high pressure` ↔ `high temperature`：不同；
- `safe on leather` ↔ `not safe on leather`：冲突或不同立场，绝不能因共同词汇合并。

## 工程原则

> **语义合并依据业务意义与运营行动等价性；宁可保留可审查的细分，也不要提前压扁差异。**

## 当前已定 / 未定

- **【已验证事实】已定：** 多对多映射、保守合并、保留不确定性和人工 Review。
- **【工作性推论】已定为判断原则：** 字符串/embedding 相似只可提供候选，不可单独决定业务等价。
- **【明确未决设计】未定：** semantic relation 枚举细节、判断规则、阈值、冲突表示、关系图结构和自动化程度。

---

# 11. Concept Formation

## 理论概念

**【通用理论】** Concept Formation 是从多个具体表达中形成可复用业务抽象的过程。好的 Concept 既不能只是原句复制，也不能抽象到失去行动意义。它应拥有清晰标签、明确边界、支持表达、反例/不确定项和证据覆盖。

## 解决的问题

运营不可能逐条阅读所有表达；但如果直接让模型输出抽象标签，又容易产生“听起来合理但没有证据”的概念。Concept Formation 在压缩信息和保留证据之间建立桥梁。

## 本项目对应物

**【已验证事实】** 当前业务合同要求一个 Concept 保留代表性 expressions、Evidence Unit、Source、Evidence Type 和 Raw provenance。Phrase Candidate 与 Concept 是不同对象；一个表达可支持多个 Concept，一个 Concept 可由多个表达支持。

**【工作性推论】** 一个候选 Concept 至少应能回答：

| 问题 | 期望答案 |
| --- | --- |
| 它叫什么？ | 简短、运营可理解的 label |
| 它是什么？ | 五类之一或待类型 Review |
| 为什么形成？ | 支持它的 expressions 与 semantic decisions |
| 有多少支持？ | 分开的 recurrence facts |
| 支持来自哪里？ | Evidence Units、sources、Raw trace |
| 有什么不确定？ | merge/split/type/conflict/weak evidence |
| 谁接受的？ | machine suggestion 与 human decision |

## Steam Cleaner 示例

`steam cleaner for car`、`car interior cleaning` 可能共同支持 `Car Cleaning`；`car detailing` 是否并入，需要显式判断。`Handheld` 和 `Easy to Carry` 即使来自同一句，也可能分别形成 PRODUCT_FORM 与 SELLING_POINT，而不是一个混合 Concept。

## 工程原则

> **Concept 是证据支持的业务抽象，不是对原表达的替换，也不是模型自由生成的摘要。**

## 当前已定 / 未定

- **【已验证事实】已定：** Concept 必须有 Evidence 支撑、保留代表表达、支持多对多映射，并接受人工 Review。
- **【工作性推论】已定为质量方向：** label 要短、可行动；过于混合的 Concept 应返回拆分，而不是强行多类型。
- **【明确未决设计】未定：** Concept 合并规则、候选生成法、label 生成法、最小证据要求、跨运行 Concept identity 和版本策略。

---

# 12. Taxonomy 与五类 Concept

## 理论概念

**【通用理论】** Taxonomy 用稳定的业务问题组织 Concept；Ontology 则进一步描述概念及其关系。MVP 通常先采用足够小、可操作、可被真实用户验证的 taxonomy，而不是一次设计完美 ontology。

## 解决的问题

没有 taxonomy，运营表会成为杂乱主题列表；taxonomy 过大，则分类成本、歧义和维护成本迅速上升。五类输出是当前产品验证的共同语言，不等于市场研究世界只存在五种意义。

## 本项目对应物

**【已验证事实】** Solution C V0.1 当前运营输出使用且仅使用五个 Primary Type：

| Concept Type | 业务问题 | Steam Cleaner 教学示例 |
| --- | --- | --- |
| `USE_CASE` | 在哪里使用，或用来完成什么任务？ | Car Cleaning、Couch Cleaning |
| `SELLING_POINT` | 为什么值得买；什么能力、优势或效果有吸引力？ | Chemical-Free、Fast Cleaning |
| `PAIN_POINT` | 在解决什么麻烦、污渍、困难或不满？ | Stubborn Grease、Hard-to-Reach Areas |
| `PRODUCT_FORM` | 产品是什么形态、配置、结构或物理设计？ | Handheld、Large Tank |
| `USER_QUESTION` | 用户明确在问、确认、担忧或质疑什么？ | Surface Safety、Heating Time |

每个已接受 Concept 只有一个 Primary Type；一条 Phrase Candidate 可以支持不同类型的多个 Concept。Source platform、句子是否问句、某个固定关键词，都不能单独决定类型。

**【工作性推论】** 分类应依据 Concept 的主要业务角色，而不是表达形式。例如 `Can I clean my couch with this?` 可支持 `Couch Cleaning → USE_CASE`，也可支持 `Couch Suitability → USER_QUESTION`。

## Steam Cleaner 示例

- `Kitchen Cleaning` 是 USE_CASE，`Stubborn Grease` 是 PAIN_POINT；
- `Handheld` 是 PRODUCT_FORM，`Easy to Carry` 是 SELLING_POINT；
- `High Pressure` 与 `Large Tank` 不因都属于“产品特点”就放进同一类；
- 卖家 claim、creator claim 和 consumer experience 即使支持同一 SELLING_POINT，也必须在底层 Evidence 中区分。

## 工程原则

> **类型跟随 Concept 的业务含义；五类是当前输出合同，不是最终市场研究 ontology。**

## 当前已定 / 未定

- **【已验证事实】已定：** V0.1 五类 Primary Type；一个 accepted Concept 一个 Primary Type；不确定类型可进入 Review，而不是自动新增类型。
- **【工作性推论】已定为治理方式：** 只有多产品证据持续证明五类不足，才记录 taxonomy gap 并讨论扩展。
- **【明确未决设计】未定：** 最终 ontology、子类型、关系、跨行业扩展、自动分类方法和 taxonomy 版本迁移。

---

# 13. Semantic Judgment vs Statistics

## 理论概念

**【通用理论】** Semantic Judgment 回答“它是什么意思、是否属于同一业务方向”；Statistics 回答“在定义好的样本和计量单位里观察到多少”。前者产生分类或关系判断，后者产生带 measurement contract 的事实。二者互相需要，但不能相互伪装。

不同 measurement scale 也不能因为都是数字就相加：

| 数值 | 它实际表示什么 | 为什么不能直接相加 |
| --- | --- | --- |
| Raw Occurrence Count | 文本中的匹配次数 | 长文本和单对象重复会放大 |
| Evidence Unit Count | 含该表达/Concept 的独立证据单元数 | 取决于 Evidence Unit 定义和采样范围 |
| Source Coverage | 支持它的 distinct source family 数 | 表示来源广度，不表示需求量 |
| Amazon result order | Provider 返回顺序 | 通常是 ordinal/context，不是等距分值 |
| Google Trends relative interest | 特定查询、区域、时间窗口内的相对指数 | 不是绝对搜索量，跨合同不一定可比 |
| Google Trends Rising % | source-defined relative growth | 不能换算为普通“分数” |
| TikTok / YouTube views | 平台内公开互动/曝光上下文 | 平台、窗口、分发机制不同 |
| Rating / review count | 商品页聚合上下文 | 不是 Concept 频率，也不是跨源统一单位 |

## 解决的问题

常见错误包括：用词频决定两个表达同义、用 embedding similarity 当作最终合并、把 `Rising +190%` 变成 `+19 分`、把 Amazon review count 与 TikTok views 加在一起、把内部 Amazon 运营使用比例变成 Amazon Evidence 权重。

## 本项目对应物

**【已验证事实】** Phase 1 明确各平台指标具有 source-specific semantics，当前证据不支持 Universal Score、Opportunity Score 或跨源加权归一。内部不同运营场景的使用比例不定义证据权重。

**【工作性推论】** 最安全的数据结构和 UI 应并列展示 semantic decision 与 statistical facts：一个 Concept 可以有 relation/human review 记录，同时展示 Evidence Unit Count、Source Coverage、Raw Occurrence 和 per-source support，但不把它们融合成“真理分数”。

## Steam Cleaner 示例

`chemical free` 与 `no harsh chemicals` 是否同一 Concept 是语义判断；它们分别出现于多少独立 listings、queries、content items 或 comments 是统计。即使 TikTok views 很高，也不能证明两个表达同义；即使某表达低频，也不能证明它没有业务价值。

## 工程原则

> **语义判断与统计事实分别计算、分别存储、分别解释；不同 measurement scale 不可乱加。**

## 当前已定 / 未定

- **【已验证事实】已定：** 不做任意 source weighting 或 universal score；Trend 与 recurrence 分开。
- **【工作性推论】已定为呈现原则：** 先展示透明原子指标和其 measurement contract，再由运营判断用途。
- **【明确未决设计】未定：** 未来是否需要某类业务评分、如何校准、适用范围、验证数据与决策损失函数。

---

# 14. Evidence Support 与“高频”

## 理论概念

**【通用理论】** Evidence Support 说明一个结论由哪些独立观察支持；Frequency 只有在计数对象、去重范围、语料边界和时间窗口明确时才有意义。高频是相对于一个已定义 corpus 的描述，不是天然市场需求。

## 解决的问题

如果只数字符串出现次数，一条长 caption 重复 20 次可能压过 19 条独立内容各出现一次。相反，如果只数 Source Coverage，五个平台各一条也会看起来比 Amazon 30 个独立 listings 更“强”。因此不同 recurrence measure 必须并列，而不是互相替代。

## 本项目对应物

**【已验证事实】** 当前 V0.1 区分至少三种 recurrence facts：

1. **Raw Occurrence Count：** 实际匹配次数；
2. **Evidence Unit Count：** 包含表达/Concept 的独立 Evidence Unit 数，同一 unit 内重复最多贡献一个 unit；
3. **Source Coverage：** 支持 Concept 的 distinct source family 数。

当前 Evidence Unit 的业务计数单位是：一条 Query Expression、一个 Product Listing、一个 Content Item、一条 Product Review 或一条 Consumer Comment，各算一个独立 unit。Per-source Support 也应尽量可见。

**【工作性推论】** “支持强”至少要同时回答数量、分布、来源和代表性证据，必要时还要显示证据集中度与 sampling boundary；但这不等于生成一个 composite score。

## Steam Cleaner 示例

一个 TikTok Content Item 内 `car` 出现 8 次：

```text
Raw Occurrence Count += 8
Evidence Unit Count += 1
```

若 `Car Cleaning` 在 Amazon 12 个 units、Google 4 个、TikTok 7 个、YouTube 5 个中得到支持，应保留 per-source support。这个例子仅解释结构，数字不能作为真实 Steam Cleaner 结果，除非从当前 Evidence Corpus 实际计算。

## 工程原则

> **所有频率都必须带计数单位与语料边界；“出现得多”不等于“市场需求大”，低频也不自动等于无价值。**

## 当前已定 / 未定

- **【已验证事实】已定：** 分开 Raw Occurrence、Evidence Unit Count、Source Coverage 与 Trend；不得把 Frequency 称为 Market Demand。
- **【工作性推论】已定为默认透明性：** 输出 per-source support 和代表证据，避免单一指标支配解释。
- **【明确未决设计】未定：** “高/中/低”公式和阈值、过滤公式、最小支持量、时间衰减、采样校正、集中度指标和最终排序规则。

---

# 15. Human-in-the-loop

## 理论概念

**【通用理论】** Human-in-the-loop 不是在自动化失败后临时人工补救，而是把不确定、高损失、需要业务语境的决定显式交给人，同时让机器承担大规模、重复、可检查的候选生成工作。

## 解决的问题

语义边界和运营价值经常依赖任务目的。模型可以发现相似项，却不知道运营是否会对它们采取同一行动；统计可以显示 recurrence，却不能决定一个方向是否值得保留。完全自动冻结 Concept 会把误合并和幻觉变成产品事实。

## 本项目对应物

**【已验证事实】** 当前 V0.1 的 accepted Concept 需要 Human Review。机器可以 extract、prepare、count、generate candidates，并提出 grouping/classification suggestion；人负责 approve、rename、merge、split、reject、change type 和处理 uncertainty。Concept 质量 Review 与运营之后是否 KEEP/行动，是两个不同决定。

```mermaid
flowchart LR
    M["Machine candidates"] --> R["Review queue"]
    R --> A["Approve"]
    R --> RN["Rename / Change type"]
    R --> MS["Merge / Split"]
    R --> RJ["Reject"]
    R --> U["Keep unresolved"]

    A --> AC["Accepted Concept"]
    RN --> AC
    MS --> AC
    RJ --> FB["Decision record"]
    U --> FB
    AC --> OT["Operator table"]
    OT --> BD["Business-use decision"]
    BD --> FB
    FB -. "evaluation data" .-> M
```

## Steam Cleaner 示例

机器可能建议把 `car detailing` 并入 `Car Cleaning`。Review 人员可根据运营行动认为它是子方向，选择保留层级或暂不合并；该决定、理由、证据和版本应留下，而不是只保存最终 label。

## 工程原则

> **机器生成 Candidate，人冻结业务意义；每次人工动作都应成为可追溯的决策数据。**

## 当前已定 / 未定

- **【已验证事实】已定：** Human Review 对 V0.1 Concept acceptance 是 required；机器不能自主冻结最终 Concept。
- **【工作性推论】已定为学习闭环：** 人工决定应结构化记录，用于评估误合并、漏检、分类和粒度问题。
- **【明确未决设计】未定：** Review UI、角色权限、抽样策略、双人复核、冲突解决、反馈如何进入规则/模型训练。

---

# 16. 完整 Processing Framework

## 理论概念

**【通用理论】** 一个可维护的 Processing Framework 应把确定性变换、统计计算、语义判断、知识形成与人工决策拆开，使每一步都有清晰输入、输出、责任和可验证不变量。

## 解决的问题

“把 JSON 扔给 LLM 直接出表”虽然看似快捷，却难以重跑、解释、比较和修订；“先设计全套微服务”则会在业务规则尚未验证时冻结错误抽象。完整框架要给出逻辑处理顺序，但不抢先决定 Software Architecture。

## 本项目对应物

**【工作性推论】** 当前可采用以下逻辑框架作为后续设计和教学 Baseline：

```mermaid
flowchart TB
    I["P0 Product Seed + Market"]
    A["A1 Broad / selected Acquisition"]
    R["B1 Immutable Raw + collection context"]
    AD["S1 Source Adapter"]
    CE["S2 Common Evidence"]
    Q["S3 Quality states<br/>missingness / identity / provenance"]
    EL["S4 Evidence eligibility"]
    EX["N1 Atomic Expression Extraction"]
    NM["N2 Deterministic normalization"]
    SC["N3 Semantic canonicalization candidates"]
    SR["N4 Semantic Resolution"]
    CF["G1 Concept Formation"]
    CT["G2 Five-type assignment"]
    ST["G3 Separate recurrence statistics"]
    ES["G4 Evidence Support assembly"]
    HR["G5 Human Review"]
    OT["G6 Operator table"]
    FB["G7 Feedback / next research need"]

    I --> A --> R --> AD --> CE --> Q --> EL
    EL --> EX --> NM --> SC --> SR --> CF --> CT
    CF --> ST
    CT --> ES
    ST --> ES
    ES --> HR --> OT --> FB

    HR -. "merge/split/type correction" .-> SR
    FB -. "need more breadth/depth" .-> A
```

这是一张 processing responsibility map，不是服务图。各逻辑节点未来可以在同一进程、不同模块或不同系统中实现；现在不做决定。

### 阶段合同

| 阶段 | 输入 | 主要输出 | 必须保留 | 明确不负责 |
| --- | --- | --- | --- | --- |
| Acquisition | Seed / target / market | Provider Raw | request context、source status | Concept 语义 |
| Raw / Bronze | Provider response | immutable observation | payload version、collection context | 清洗覆盖 |
| Adapter | Raw | Common Evidence | source field path、native identity | Semantic merge |
| Quality / Eligibility | Evidence | eligible / ineligible evidence + reason | missingness、provenance、reason | Concept 生成 |
| Extraction | eligible Evidence | Atomic Expressions | original text、context、evidence link | 最终合并/分类 |
| Normalization | Expressions | prepared / normalized variants | original expression、actions | 无依据改义 |
| Semantic Resolution | normalized expressions | relation candidates / decisions | uncertainty、evidence、decision | 统计造语义 |
| Concept Formation | relations + expressions | Concept candidates | many-to-many mapping | 最终业务接受 |
| Type Assignment | Concept candidate | five-type suggestion/decision | classification reason | 合并与计数 |
| Statistics | expressions/concepts + units | recurrence facts | counting contract、corpus boundary | universal score |
| Evidence Support | Concept + facts | traceable support package | Expression → Evidence → Raw → Source | 漂亮但无证据的摘要 |
| Human Review | candidates + support | accepted/revised/rejected Concept | action、reason、reviewer/time | 替代业务后续决策 |
| Operator Table | accepted/reviewable Concepts | usable output | uncertainty、support、source visibility | 自动 GO/NO-GO |

## Steam Cleaner 示例

Walking Slice 1 可从现有 Steam Cleaner Raw 进入 Adapter 与后续处理，用来验证 Processing 与 Web 呈现；Walking Slice 2 才从 `Steam Cleaner + US` 输入发起完整 Broad Acquisition；Walking Slice 3 必须用一个开发者没有预制 Raw 的新 Product Seed 证明可泛化。

## 工程原则

> **先冻结逻辑责任与可追溯不变量，再用实验选择算法，最后才设计与负载、可靠性和团队约束匹配的软件架构。**

## 当前已定 / 未定

- **【已验证事实】已定：** 端到端产品必须包含 Acquisition、Raw preservation、processing、Concept output、evidence visibility 和 Human Review。
- **【工作性推论】已定为当前工作框架：** 上图阶段顺序和职责可用于下一轮数据/语义设计。
- **【明确未决设计】未定：** 节点如何落成代码、服务、任务、数据库、队列、缓存、并发、部署和 observability。

---

# 17. Steam Cleaner 与 28 份 Raw 的正确位置

## 理论概念

**【通用理论】** Golden Dataset / Golden Validation Asset 是固定、可复核的代表性样本，用于建立期望、回归比较和解释错误。它不是生产输入分布本身，也不能单独证明泛化能力。

## 解决的问题

已有 Raw 很容易让团队产生错觉：只要把这批数据做成漂亮结果，工具就完成了。实际上，这只能验证“对固定样本能否处理”，不能验证“运营输入新产品后系统能否自动采集、稳定处理并产生有用结果”。

## 本项目对应物

**【已验证事实】** 当前仓库有且仅有 28 份 Steam Cleaner Raw JSON：Amazon 3、Google 5、Social P0 4、Social P1A 16。当前 Raw inventory 将其中 10 份标记为 `BROAD_REQUIRED`、17 份标记为 `ENRICHMENT_OR_HISTORICAL`、1 份标记为 `OUT_OF_CURRENT_PROFILE`。它们来自一个产品 seed、一个当前市场上下文和有限页深/人工选择对象，不代表完整市场覆盖。

**【已验证事实】** Steam Cleaner 是 Golden Validation Seed。现有 28 份 Raw 可用于 Golden Business Baseline、Expression/Concept 人工分析、Walking Slice 1、回归比较和错误复现；它们不是最终工具的运行输入基线。

```mermaid
flowchart TD
    G["28 Steam Cleaner Raw<br/>Golden validation assets"]
    G --> B["Human Golden Concept Map"]
    G --> W1["Walking Slice 1<br/>Processing + Web"]
    G --> RG["Regression / audit / comparison"]

    P["Final repeatable tool"] --> I["Operator enters any Product Seed + Market"]
    I --> A["Tool initiates Acquisition"]
    A --> NR["New run-specific Raw"]
    NR --> PR["Shared Processing"]
    PR --> O["Concept operator table"]

    G -. "validate, but do not hardcode" .-> PR
```

## Steam Cleaner 示例

- 用 28 份 Raw 人工建立 `Phrase → Concept → Concept Type` Golden Map：正确；
- 用它们测试新 normalization 或 semantic mapping 是否退化：正确；
- 把文件路径写死为生产输入：错误；
- 因 Steam Cleaner 上表现好就宣称对所有产品有效：错误；
- 在新 Product Seed 上由工具自动抓取并完成同一 Evidence/Concept 流程：才是泛化验证。

## 工程原则

> **Steam Cleaner 和当前 28 份 Raw 是验证样本 / Golden validation assets，不是最终工具的运行输入基线，更不是完整市场。**

## 当前已定 / 未定

- **【已验证事实】已定：** 28 份 Raw 的验证资产角色；不调用新 API 也能开始 Golden 与 Walking Slice 1 处理设计。
- **【工作性推论】已定为验证策略：** 固定 Golden 样本做回归，再用新 Product Seed 做 end-to-end generalization。
- **【明确未决设计】未定：** Golden set 的最终标注规模、验收指标、第二/第三 Product Seed、跨类目覆盖和版本更新流程。

---

# 18. Frozen vs Open

## 理论概念

**【通用理论】** Working Baseline 的价值不在于把所有问题都宣布解决，而在于明确哪些约束足够稳定、哪些假设需要实验、哪些决定必须推迟。Frozen invariant 保护系统不犯已知错误；Open design 给后续证据留出空间。

## 解决的问题

如果什么都开放，团队无法协作；如果过早冻结算法和架构，后续实验只能围绕错误设计打补丁。冻结边界的核心是：冻结“为什么与必须保持什么”，开放“具体怎样做到”。

## 本项目对应物

### Frozen / 当前确定

| 主题 | 当前确定内容 | 状态来源 |
| --- | --- | --- |
| 产品目标 | `Product Seed → 自动采集 → Common Evidence → 清洗/语义处理 → Concept → 运营表` | **【已验证事实】** |
| 验证样本 | Steam Cleaner + 当前 28 Raw 是 Golden validation assets，不是最终运行输入基线 | **【已验证事实】** |
| Acquisition | acquisition method 可替换；Broad/Deep 是研究策略，不是工具名称 | **【已验证事实】** |
| 共享处理 | 不同 Acquisition 最终进入共同 Evidence 语言与共享语义处理 | **【工作性推论】**，由当前事实支持 |
| Raw | Raw 保留，不被派生处理覆盖，可重跑可审计 | **【已验证事实】** |
| Evidence | Source-specific Adapter → Common Evidence；保留 evidence type、identity、missingness、time/region、metric semantics、provenance | **【已验证事实】** + **【工作性推论】**合同方向 |
| Traceability | Concept 必须能回到 `Expression → Evidence → Raw → Source` | **【已验证事实】**业务要求 |
| 处理边界 | Data/Evidence Engineering 与 NLP/Semantic Judgment 分开 | **【已验证事实】**方向 |
| Taxonomy | 当前 V0.1 输出五类：USE_CASE / SELLING_POINT / PAIN_POINT / PRODUCT_FORM / USER_QUESTION | **【已验证事实】** |
| 统计 | Raw Occurrence、Evidence Unit Count、Source Coverage、Trend 分开；不同 measurement scale 不乱加 | **【已验证事实】** |
| 人工环 | Machine Candidate + Human Review；机器不自动冻结最终 Concept | **【已验证事实】** |
| 架构状态 | 本文不是 Software Architecture，也不授权实现 | **【已验证事实】**范围边界 |

### Open / 当前明确未冻结

以下内容即使已有示例、候选词汇或局部 V0.1 业务约束，也不应被理解为本文批准了最终实现：

1. **具体过滤规则：** stopword、seed suppression、noise、eligibility、阈值和 reject reason 的最终规则；
2. **Atomic Expression 粒度：** token、phrase、clause、sentence、overlap、native expression 与 free-text segmentation 的精确合同；
3. **Semantic relation 枚举细节：** 关系名、方向、层级、冲突、不确定状态和持久化表达；
4. **Concept 合并规则：** same/parent/related 的业务边界、merge threshold、跨来源与跨运行合并；
5. **高频公式：** High/Medium/Low 阈值、时间窗口、去重口径、采样修正、集中度、排序和权重；
6. **LLM / embedding / 算法：** 是否使用、在哪一步使用、模型选择、prompt、阈值、评估和 fallback；
7. **数据库 / 队列 / 技术栈：** 存储、服务、任务运行、缓存、消息、前后端、部署和监控；
8. **影刀触发逻辑和抓取深度：** 什么条件进入影刀/Playwright、Broad/Deep 页深、评论/Review 深度、停止条件和成本控制；
9. **Software Architecture：** 模块/服务边界、运行时拓扑、接口、数据物理模型、部署与运维架构；
10. **最终研究体系：** Broad/Deep 的完整合同、最终 ontology、自动 Deep trigger、跨平台 entity resolution 和最终业务评分。

### 为什么它们仍然开放

| 开放主题 | 需要什么证据后再决定 |
| --- | --- |
| 过滤、粒度、合并 | Steam Cleaner Golden Map + 多 Product Seed error analysis |
| 高频与排序 | 实际分布、sampling boundary、运营阅读与决策反馈 |
| LLM / embedding | 与透明 baseline 对比后的 precision/recall、解释性、成本、稳定性 |
| 影刀/Playwright/深度 | API 缺口、增量 Concept yield、稳定性、成本/时延、合规与人工介入事实 |
| 数据库/队列/架构 | 真实运行量、可靠性目标、并发、重跑、审计、团队维护约束 |

## Steam Cleaner 示例

Steam Cleaner 可以帮助比较“native expression + 规则”“n-gram”“LLM extraction”“embedding suggestions”等方案，但不能因为某方案对这一类目有效就冻结为所有 Product Seed 的最终算法。相同地，28 份 Raw 的文件目录可以支持当前验证，却不能直接推导生产存储架构。

## 工程原则

> **冻结不变量，实验规则，延迟架构；任何开放项在落地前都要写清假设、评价方法和回滚路径。**

## 当前已定 / 未定

- **【已验证事实】已定：** 上述 Frozen 表中的业务与数据不变量。
- **【工作性推论】已定为推进方式：** 先 Golden、再 walking slice、再新 Product Seed、再运营验证。
- **【明确未决设计】未定：** Open 清单中的所有具体规则、算法、技术和 Software Architecture。

---

# 19. 工程决策检查表

## 理论概念

**【通用理论】** 好的 Baseline 应能转化为日常决策问题。检查表不是新架构，而是避免实现越过事实边界的 guardrail。

## 解决的问题

当团队开始写 Adapter、清洗规则、NLP 实验或 UI 时，最容易在局部便利中破坏全链路语义。下面的问题帮助每次改动回到业务和证据链。

## 本项目对应物

在任何实现或设计评审前逐项回答：

### Acquisition

- 这是研究策略变化，还是仅仅替换采集方式？
- 换掉 Provider 后，共同 Evidence 合同是否仍成立？
- partial source failure 是否显式可见？
- 是否无意中建设了尚未需要的通用 Router/Workflow 平台？

### Raw / Evidence

- Raw 是否保持原样并可独立引用？
- request、market、time、provider、capability 是否可追溯？
- `null`、empty、missing、not requested、failed 是否被错误压成同一状态？
- 是否保留 source-native identity、parent identity 和 field path？

### Extraction / Normalization

- 是否保留 original text？
- 是否破坏了 `not/no/without/for`、数字、单位或对象关系？
- 这是确定性格式变化，还是语义判断？后者是否被伪装成 cleaning？
- Provider-native expression 是否被错误拆成只剩词频？

### Semantics / Concept

- Phrase Candidate 与 Concept 是否仍是不同对象？
- merge 是否有业务行动等价依据，还是只有字符串/embedding 相似？
- 一个表达支持多个 Concept、一个 Concept 接收多个表达是否可表示？
- Concept 是否能回到 Expression、Evidence、Raw 和 Source？
- 不确定项是否进入 Review，而不是被强行归类？

### Statistics

- 每个数字的 counting unit、scope、time window 和 sampling boundary 是什么？
- occurrence、evidence unit、source coverage、trend 是否分开？
- 是否把 ordinal、relative index、count、rating、views 等不同 scale 乱加？
- UI 文案是否把 corpus recurrence 误称为 demand、opportunity 或 popularity？

### Human Review / Product Validation

- 哪个决定由机器建议，哪个决定由人接受？
- rename/merge/split/reject/change type 是否留有决策记录？
- 当前结果只是 Steam Cleaner walking slice，还是已经通过新 Product Seed end-to-end 验证？
- 运营是否真的用结果采取下一步行动，并记录了缺失、误分、粒度和时间节省？

## Steam Cleaner 示例

如果实现产生 `Car Cleaning — Frequency 87 — Opportunity High`，评审必须立刻追问：87 是 occurrence 还是 Evidence Units？corpus 范围是什么？是否一条内容重复贡献？High 的公式是否批准？Opportunity 是否有市场需求证据？Concept 的每条支持能否回到 Raw？只要其中一项答不清，该输出就不能被当作业务事实。

## 工程原则

> **每一个下游便利，都必须接受“是否仍忠于原始证据、是否仍可解释、是否越过当前未决边界”的检查。**

## 当前已定 / 未定

- **【工作性推论】已定为工作方法：** 以上检查表用于后续 processing、实验和架构前评审。
- **【明确未决设计】未定：** 检查项如何自动化、哪些成为 test、哪些进入 UI/审计、由谁审批。

---

## 结论：当前正确的推进顺序

本文可以压缩为六句话：

1. **我们造的是 Product Seed 到运营 Concept 表的可重复研究工具，不是 Steam Cleaner 专用分析脚本。**
2. **Steam Cleaner 和当前 28 份 Raw 是 Golden validation assets，不是最终运行输入基线。**
3. **Acquisition 可插拔；Source Adapter 之后的 Common Evidence、Evidence Processing 和 Semantic Reasoning 共享。**
4. **Raw 不覆盖；Concept 必须可追溯到 `Expression → Evidence → Raw → Source`。**
5. **语义判断与统计事实分离，不同 measurement scale 不可乱加，频率不等于市场需求。**
6. **先用 Golden 与新 Product Seed 验证处理和业务价值，再决定 LLM/embedding/算法、抓取深度、数据库/队列/技术栈和 Software Architecture。**

因此，下一步合理的知识与工程顺序不是立刻进入 Software Architecture，而是：

```text
Golden Expression / Concept baseline
→ 明确 Common Evidence 与 Processing contracts
→ 比较可解释的 extraction / semantic approaches
→ Walking Slice 1（已有 Raw）
→ Walking Slice 2（Steam Cleaner end-to-end）
→ Walking Slice 3（新 Product Seed generalization）
→ Walking Slice 4（真实运营验证）
→ 再以真实负载、质量和工作流事实进入 Software Architecture
```
