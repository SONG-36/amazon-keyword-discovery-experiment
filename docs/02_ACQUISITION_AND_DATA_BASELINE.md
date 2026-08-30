# Acquisition and Data Baseline

> **Authority:** Q3 Repeatable Acquisition + Q4 Steam Cleaner Validation + Q6.3 Acquisition Roles
> **Status:** Current Baseline with known gaps
> **Last updated:** 2026-08-30

## 1. 本文职责与证据边界

本文回答：

1. 正式工具需要的信息能否针对新产品重复获取；
2. 当前已验证、部分验证和仍有缺口的 capabilities；
3. Steam Cleaner 与 28 Raw 能证明什么、不能证明什么；
4. Broad 与 Deep 在同一 Research Run 中如何组织。

能力状态以今天完成的 capability audit 为当前基线，旧 docs 只提供事实交叉校验。

## 2. Acquisition 的业务定义

Acquisition 是从外部 source 获取可供研究的原始观察，并保存为 Run-owned Raw snapshot 的职责。

| 概念 | 含义 |
| --- | --- |
| Acquisition Role | 本次获取在研究中的角色：BROAD 或 DEEP |
| Acquisition Capability | 可执行的发现或增强能力，如 Amazon Search、TT-17、YT-11 |
| Acquisition Method | 实现方式，如 API、Yingdao、Playwright、future provider |

API 不是业务架构；Yingdao/Playwright 也不是 Deep 的定义。Acquisition 必须可插拔，后续 Evidence processing 与 semantic reasoning 共享。

## 3. 能力状态语言

| 状态 | 含义 |
| --- | --- |
| VERIFIED | 已有正向运行证据，已确认可按相同输入形态重新执行 |
| PARTIAL | 能力或部分结果已观察，但关键语义、控制项、正向内容或 continuation 尚未确认 |
| OPEN / BACKLOG | 尚需 Provider Lab 或跨样本验证，不作为当前 blocker |

VERIFIED 不等于完整市场覆盖，也不等于所有产品、页深、region 和时间窗口都已验证。

## 4. Verified Repeatable Discovery

以下满足 Repeatable For New Product = YES：

| 平台 | Capability | 角色价值 | 当前结论 |
| --- | --- | --- | --- |
| Amazon | Amazon Search | Product Seed-driven 商品与相关表达发现 | VERIFIED |
| Amazon | Amazon Autocomplete | Product Seed-driven 搜索建议 | VERIFIED |
| Google | Google Search | 搜索、问题、商品卡与跨 Web 表达 | VERIFIED |
| Google | Google Autocomplete | 搜索建议表达 | VERIFIED |
| Google | Google Trends Related Queries | Product Seed 相关 Top/Rising 查询 | VERIFIED |
| Google | Google Trends Timeseries | Product Seed 相对趋势时间序列 | VERIFIED |
| TikTok | TT-15 Search Suggestions | 平台搜索建议 | VERIFIED |
| TikTok | TT-17 Search by Keyword | Product Seed-driven 内容发现 | VERIFIED |
| YouTube | YT-10 Search | Product Seed-driven 视频/Shorts 发现 | VERIFIED |

这些能力证明可针对新 Product Seed 重新发现，不证明结果全集、稳定排名或绝对需求量。

## 5. Partial Discovery

| 平台 | Capability | 已观察 | 未确认 |
| --- | --- | --- | --- |
| Instagram | IG-12 Search Reels | 可替换 query，返回 Reels/captions/embedded comments | US market/region 控制；Google-indexed，不代表完整 native search |
| TikTok | TT-18 Top Search | query-seeded top-labelled surface | Top 语义、region、cursor/continuation |
| Instagram | IG-09 Popular Search | endpoint 跑过并返回成功结构 | 当前样本 suggestions/posts 没有正向内容 |

这些能力不能被写成完整、稳定、市场可控的 Broad capability。

## 6. Enrichment

| 平台 | Capability | 前置输入 | 当前结论 |
| --- | --- | --- | --- |
| Amazon | Amazon Product | ASIN | 已验证 detail / product expression / limited review-shaped data |
| TikTok | TT-06 / TT-07 / TT-10 | content ID 或 URL | Detail / transcript / comments 已有正向能力证据 |
| Instagram | IG-06 / IG-07 / IG-15 | Reel ID 或 URL | Detail / transcript / comments 已验证 |
| YouTube | YT-07 / YT-11 | video ID 或 URL | Detail / comments 已验证 |
| YouTube | YT-08 Transcript | video URL | PARTIAL：transport/contract 成功，但旧样本 notFound=true，无正向 transcript payload |

已验证 Enrichment 不表示 V0.1 默认执行 Deep，也不表示每个新 entity 都能稳定返回同样字段。

## 7. Q2 信息覆盖

| Required Business Information | 当前覆盖 | 解释 |
| --- | --- | --- |
| Search Demand | COVERED | Amazon/Google/TikTok suggestions、Google questions、Trends related queries 等 |
| Product Market | COVERED | Amazon Search/Product、Google product surfaces 等 |
| Social Content | COVERED | TikTok、Instagram、YouTube discovery 与部分 enrichment |
| Consumer Voice | PARTIAL | Amazon 有限 review-shaped data 与选择性 comments；代表性、页深和广度不足 |
| Trend Context | COVERED | Product-seeded related queries/timeseries 提供相对趋势上下文 |

COVERED 表示有可重复能力支持信息需求，不表示完整市场覆盖或代表性抽样。

## 8. Broad Context 边界

以下是 broad context，不是产品词驱动趋势：

- Google Trending Now；
- TikTok TT-22 Trending Feed；
- Instagram IG-14 Trending Reels；
- YouTube YT-14 Trending Shorts。

它们可以提供广泛背景，但不能直接作为某个 Product Seed 的趋势证据。未来使用时必须建立明确 product relevance 和 provenance。

## 9. Provider Lab Backlog

以下缺口不是当前 blocker：

- IG-12 region / market control；
- Discovery continuation / page 2；
- TT-18 top / region / cursor semantics；
- YT-08 positive transcript payload；
- IG-09 positive posts / suggestions；
- Amazon Product 跨 ASIN 稳定性；
- IG-12 views 字段差异；
- comments continuation cap。

当某缺口会改变 V0.1 Broad profile、Source Coverage 解释或业务结果可用性时，再升级为前置验证。

## 10. Steam Cleaner Golden Validation Dataset

### Validation Asset

当前 Golden Validation Seed 是 Steam Cleaner。inventory 所列 Raw 总数为 28：

| 当前角色 | 数量 | 含义 |
| --- | ---: | --- |
| BROAD_REQUIRED | 10 | 当前 Broad profile 的 product-seeded discovery / context 样本 |
| ENRICHMENT_OR_HISTORICAL | 17 | ASIN 或人工选择内容触发的 detail/transcript/comments 等 |
| OUT_OF_CURRENT_PROFILE | 1 | Google Trending Now US 24h，非 Steam Cleaner product-driven |
| **Total** | **28** | 当前 Golden Validation Dataset |

这 28 Raw 是：

- 真实已采集样本；
- 人工 Concept Draft 的输入；
- data-quality、lineage、identity 和 missingness 的验证资产；
- 后续处理规则或模型的回归资产。

它们不是正式工具的固定输入、完整市场、完整 Consumer Voice corpus、所有 Product Seed 的 schema 保证或 production storage architecture。

### Provenance boundary

Q4 核心判断只能使用 inventory 明确列出的 28 Raw。之前中间层出现的 **data/raw/steam_cleaner/...** 等额外来源不属于此 Golden Dataset，除非后续明确来源、采集时间、方法与 validation revision，并且不与原 28 Raw 无痕混合。

## 11. Q4 当前充分性

| Concept Type | 当前判断 | 边界 |
| --- | --- | --- |
| USE_CASE | SUFFICIENT | 足以形成人工 Draft，不代表市场全集 |
| SELLING_POINT | SUFFICIENT | 足以形成人工 Draft，仍需区分表达角色 |
| PAIN_POINT | SUFFICIENT FOR DRAFT | 可形成方向，但 Consumer Voice 广度仍 Partial |
| PRODUCT_FORM | SUFFICIENT | 商品和搜索表达提供足够初步形态 |
| USER_QUESTION | PARTIAL | 问题覆盖偏弱；同时可能存在 extraction omission |

Google Search 原始 Raw 中有 questions，因此 USER_QUESTION = PARTIAL 不能简单解释为“Raw 没有问题”。必须同时检查：

- questions 是否在 Adapter / interim extraction 中遗漏；
- comments 和 product feedback 是否缺少真实疑问；
- 问题是否被过早归入其他 Concept Type。

## 12. Q4 尚未关闭

用户仍需：

1. 检查当前 28 Raw；
2. 形成 Market Expression Corpus；
3. 基于真实表达形成五类 Concept Draft；
4. 与运营标准对照；
5. 记录 merge/split/type/rename 不确定性；
6. Review 数据是否真的支持运营使用。

频率映射、支持度算法、正式验收门槛及额外 Consumer Voice 需要均未冻结。

## 13. Broad 与 Deep

### Current Baseline

| 维度 | BROAD | DEEP |
| --- | --- | --- |
| 起点 | Product Seed + Market | Broad 已发现的 Entity / Direction |
| 目标 | 市场全景、breadth、coverage | 少量对象或方向 enrichment |
| 常见对象 | 搜索、商品列表、内容发现、趋势上下文 | ASIN、video、Reel、某 Concept |
| 成本 | 默认较低、可重复 | 相对更高、选择性执行 |
| Method | V0.1 API-first | API / Yingdao / Playwright / future provider |
| 是否每次执行 | 是，V0.1 主链 | 否，当前不自动触发 |

Deep 不是对 Product Seed 再做一遍 Broad search，而是从 Broad 发现物继续向下挖。

~~~mermaid
flowchart TB
    R["Research Run"]
    B["BROAD<br/>Product Seed driven"]
    D["DEEP<br/>Entity / Direction driven"]
    BR["Broad Raw"]
    DR["Deep Raw"]
    E["Shared Common Evidence Processing"]
    V1["Analysis Revision V1<br/>Broad-only"]
    V2["Analysis Revision V2<br/>Broad + Deep"]

    R --> B --> BR --> E
    R --> D --> DR --> E
    E --> V1
    E --> V2
~~~

图表示逻辑语义，不要求 V0.1 同时实现两个分支。

同一 Run 未来可有：

~~~text
Analysis Revision V1 = Broad Evidence
Analysis Revision V2 = Broad Evidence + Deep Evidence
~~~

这样可以比较 Deep 是否真正新增 Pain Point、User Question、Selling Point 或其他业务增益。Deep 若是同一次研究的继续，属于同一 Run；几个月后重新研究同产品则新建 Run。

## 14. V0.1 Acquisition Baseline

~~~text
Create Run
-> execute Broad API-first acquisition units
-> persist each Raw snapshot and attempt status
-> continue with usable sources when one source fails
-> shared Evidence processing
-> Broad-only Analysis Revision
~~~

- V0.1 不默认触发 Deep；
- 不要求复杂 streaming/event-driven 编排；
- Acquisition Unit 逻辑独立，便于 fault isolation；
- 单一 source failed 不自动等于 Run failed；
- Run 可以 RESULT_READY + PARTIAL；
- Raw 必须归属 Run 和 Acquisition attempt；
- failure、empty、partial 和 success 不得无痕合并。

## 15. 状态汇总

### Current Baseline

- Discovery / Enrichment 能力与 Partial 边界；
- 五类信息覆盖为 4 Covered + Consumer Voice Partial；
- broad context 不等于 product-driven trend；
- 28 Raw 的 10/17/1 角色；
- Broad/Deep 是同一 Run 的 Acquisition Roles；
- V0.1 只实现 Broad API-first；
- Acquisition pluggable，processing shared；
- 单 source failure 不自动导致 Run failure。

### Working Assumption / Candidate

- Deep 未来可由 Broad result 后的运营动作触发；
- Deep 可先从 Consumer Voice enrichment 试验业务增益；
- Provider Lab backlog 按业务影响逐项升级。

### Validation Asset

- Steam Cleaner；
- inventory 所列 28 Raw；
- capability audit 和 factual evidence docs。

### Open / Not Yet Designed

- Broad profile 最终参数、页深和预算；
- Deep entity selection、trigger、budget、stop rule；
- Acquisition Unit 模块边界；
- retry、timeout 和后台任务机制；
- Source Coverage 最终计算合同；
- Provider fallback；
- production credentials 与 deployment。
