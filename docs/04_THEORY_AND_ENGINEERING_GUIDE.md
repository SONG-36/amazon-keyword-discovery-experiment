# Theory and Engineering Guide

> **Role:** 教学型工程认知地图
> **Authority:** 非业务/系统 authority
> **Last updated:** 2026-08-30

## 1. 如何使用本文

本文把数据工程、信息抽取和语义处理理论映射到当前项目，解释“为什么工程需要这些边界”，但不能覆盖 01 的业务权威、02 的能力与数据权威、03 的处理与运行语义。

统一阅读方式：

~~~text
理论概念
-> 解决的问题
-> 本项目对应物
-> Steam Cleaner 示例
-> 工程原则
-> 当前已定 / 未定
~~~

Bronze / Silver / Gold 是教学类比，不是已确定的物理目录、数据库层或部署架构。

## 2. 总体认知地图

~~~mermaid
flowchart LR
    A["Acquisition / Ingestion"]
    B["Raw / Bronze"]
    C["Source Adapter"]
    D["Common Evidence"]
    E["Data Quality & Lineage"]
    F["Atomic Expression"]
    G["Normalization"]
    H["Semantic Resolution"]
    I["Concept Formation & Typing"]
    J["Evidence Support"]
    K["Human Review / Gold-like Result"]

    A --> B --> C --> D --> F --> G --> H --> I --> J --> K
    E -. cross-cutting .-> B
    E -. cross-cutting .-> D
    E -. cross-cutting .-> F
    E -. cross-cutting .-> I
    E -. cross-cutting .-> J
~~~

这张图混合数据工程、NLP/semantic processing 和产品 Review。它不是“全都用 LLM”，也不是“只靠 SQL”。

## 3. Data Acquisition / Ingestion / Connector / Loose Coupling

### 理论概念

Data Acquisition 是主动获取外部数据的业务能力；Ingestion 是可靠接入并登记上下文；Connector 封装 Provider 请求与响应；Loose Coupling 让业务处理依赖稳定合同，不依赖某 Provider 的偶然字段。

### 解决的问题

Provider 会变化、失败、限流或被替换。若把 TT-17、Yingdao 或某 JSON 结构写进 Concept 逻辑，外部变化会污染全系统。

### 本项目对应物

- Role：Broad / Deep；
- Capability：Amazon Search、TT-17、IG-15 等；
- Method：API / Yingdao / Playwright / future provider；
- Acquisition Unit：独立执行、记录 status、保存 Raw。

### Steam Cleaner 示例

Steam Cleaner / US 可通过 TT-17 获取内容。未来换 Provider 时，只要 Raw 能经 Adapter 进入 Common Evidence，后续 expression/concept 逻辑不应重写。

### 工程原则

Role、Capability、Method 分开；request/response 留存；source failure 隔离；downstream 不直接依赖 payload；Broad/Deep 共享 processing。

### 当前已定 / 未定

- **已定：** Acquisition 可插拔；V0.1 Broad API-first；Deep 不默认触发。
- **未定：** connector interface、retry、timeout、credential、fallback 和 orchestration。

## 4. Raw / Bronze、Immutability 与 Reprocessing

### 理论概念

Raw 是外部观察的原始快照；Bronze 常指忠实原始层；Immutability 指历史 Raw 不被后续处理覆盖；Reprocessing 指用新规则重新派生下游资产。

### 解决的问题

只保留最终 Concept 会导致模型误判无法验证、新算法无法公平比较、Provider 变化无法追查、Review 失去证据。

### 本项目对应物

Raw 归属 Run 和 Acquisition attempt；Evidence、Expression、Concept 是 derived assets，可重生成但应持久化并关联 Analysis Revision。

### Steam Cleaner 示例

当前 28 Raw 可在不调 API 的情况下重新处理。三个 transcript 的显式 null 必须保留，不能被“清洗”为零。

### 工程原则

Raw 不覆盖；新获取形成新 snapshot；新分析形成新 Revision；transformation 有版本；可重生成不等于无需保存。

### 当前已定 / 未定

- **已定：** Raw/history 不覆盖；同一 Run 多 Revision。
- **未定：** 物理存储、retention、hash、compression、schema registry。

## 5. Source Adapter / Schema Mapping

### 理论概念

Schema Mapping 把 Provider 字段映射到项目证据语义。Source Adapter 承担这种解释，不是简单改 key。

### 解决的问题

Amazon related query、Google related question 和 TikTok suggestion 都是文本，却有不同 source relationship；只抽 text 会丢语义。

### 本项目对应物

Adapter 保留 platform/provider/capability、request seed、Raw 与 field path、native identity、metric/time/region semantics、original text 和 missingness。

### Steam Cleaner 示例

Google Search 的 related question 应成为带 question subtype/source relationship 的 Evidence，不能在中间抽取时遗漏。

### 工程原则

Adapter 理解 source schema；不做最终 Concept merge；映射可追溯；保留 source boundary；先表达事实再做语义判断。

### 当前已定 / 未定

- **已定：** Source Adapter → Common Evidence 边界。
- **未定：** Adapter 接口、字段全集、错误类型和 package 划分。

## 6. Canonical / Common Data Model

### 理论概念

Canonical Data Model 是多 source 的共享业务语言。本项目称 Common Evidence，重点是共享证据语义，不是把所有 JSON 压成相同形状。

### 解决的问题

没有 Common Evidence 时，每个下游步骤都要理解所有 Provider 字段，造成重复与耦合。

### 本项目对应物

概念性模型可能表达 evidence identity/type、original text、source/native entity、Run、acquisition role/capability、time/region、Raw reference 和 quality qualifiers；这不是已冻结 schema。

### Steam Cleaner 示例

Amazon title、TikTok caption、Instagram comment 都可成为 text-bearing Evidence，但作者角色、source type、identity 和 metrics 不能抹平。

### 工程原则

统一共享语义而不伪造相同含义；通用字段与 extensions 并存；Common 不等于最小公分母；provenance 是模型的一部分。

### 当前已定 / 未定

- **已定：** downstream 需要 Common Evidence 和完整 lineage。
- **未定：** schema、storage、required/optional fields、extension mechanism。

## 7. Missingness

### 理论概念

Missingness 研究“为什么没有值”。null、空字符串、字段缺失、未请求、失败和不适用不是同一事实。

### 解决的问题

全部转成空值或零，会把“没有采集到评论”误写成“市场没有评论”，把 transcript 获取失败误写成“视频没有说话”。

### 本项目对应物

Raw、Evidence、source status 和 output explanation 都要保留缺失原因。

### Steam Cleaner 示例

两个 TikTok transcript 和一个 Instagram transcript 为 null；YT-08 旧样本 notFound=true。它们既不是正向 transcript，也不是业务零值。

### 工程原则

absence reason 显式；request status 与 content emptiness 分开；succeeded-empty 与 failed 分开；pagination 未继续属于 coverage boundary。

### 当前已定 / 未定

- **已定：** Missingness/Data Quality 是横向约束；缺失不等于零。
- **未定：** 最终枚举、quality flags、operator display、acceptance rule。

## 8. Identity / Dedup

### 理论概念

Identity 判断是不是同一对象；Dedup 根据 identity 或规则处理重复。文本相同、entity 相同和 Concept 相同是不同关系。

### 解决的问题

同一商品可在多卡片出现，不同 ASIN 可标题相同，同一视频可重复抓取，不同来源可使用相同表达。错误去重会夸大或抹掉 support。

### 本项目对应物

区分 Raw record、source-native identity、acquisition duplicate、exact text duplicate、semantic relation 和 Concept membership。

### Steam Cleaner 示例

Amazon 相同标题可对应不同 ASIN，不能只按 title 合并。相同 car detailing 在多个内容中出现，也不能只保留一个 provenance。

### 工程原则

优先 native identity；dedup scope 明确；保留 supporting provenance；exact duplicate 不等于 semantic duplicate；不默认跨平台 identity。

### 当前已定 / 未定

- **已定：** Identity/Dedup 是横向约束；无痕合并不可接受。
- **未定：** Evidence Unit、dedup key、跨 source resolution、counting unit。

## 9. Provenance / Lineage

### 理论概念

Provenance 回答数据从哪里来；Lineage 回答经过什么变换成为结果。

### 解决的问题

运营质疑 Concept、开发调整 Prompt、Provider 改 schema 或 Review 改名时，需要回到原始事实与版本。

### 本项目对应物

~~~text
Concept
-> Supporting Expression
-> Common Evidence
-> Raw field/path
-> Acquisition Attempt
-> Research Run
~~~

同时关联 Analysis Version / Revision 和 Human Review。

### Steam Cleaner 示例

Surface Safety 若成为 USER_QUESTION，应能展开到具体 question/comment/review，再回到 Raw 字段，而不是只展示模型解释。

### 工程原则

lineage 不靠日志临时拼；field path 可定位；version 可识别；Review 不破坏 machine lineage；导出后仍可引用 source。

### 当前已定 / 未定

- **已定：** Concept → Expression → Evidence → Raw → Source。
- **未定：** ID scheme、lineage storage、UI 展开、export contract。

## 10. Data Engineering 与 NLP / Semantic Processing 分界

### 理论概念

数据工程负责获取、保存、映射、质量和追溯；NLP/semantic processing 负责识别表达、判断关系和形成抽象。

### 解决的问题

边界不清会让 Adapter 偷做 Concept 判断、让 LLM 修复 schema/missingness、让同一规则散落于 source parser。

### 本项目对应物

~~~text
Data Engineering:
Acquisition -> Raw -> Adapter -> Common Evidence -> Quality/Lineage

Semantic Processing:
Eligibility -> Atomic Expression -> Normalization
-> Semantic Relation -> Concept -> Typing
~~~

Eligibility 可能包含确定性与语义判断，需要 Q6.4 进一步划界。

### Steam Cleaner 示例

读取 Google related_questions 是 mapping；判断相关性是 eligibility；提取 Surface Safety Question 是 extraction；与其他表面安全表达合并是 semantic resolution。

### 工程原则

确定性事实优先用代码；语义不确定性保留；模型不负责弥补丢失 provenance；合同可独立测试；错误可定位。

### 当前已定 / 未定

- **已定：** 两类职责需要分界；语义判断与统计事实分开。
- **未定：** eligibility 划分、模型位置、structured output、fallback。

## 11. Information Extraction / Atomic Business Expression

### 理论概念

Information Extraction 从非结构化文本识别结构化表达。Atomic Business Expression 是面向运营语义的最小可审查单元。

### 解决的问题

一条长 caption 可能同时包含形态、场景、卖点和痛点，整句只形成一个 Concept 会混合多个含义。

### 本项目对应物

一条 Evidence 可产生 0 个、1 个或多个表达。

### Steam Cleaner 示例

“handheld steam cleaner removes kitchen grease without chemicals”可能产生 handheld、kitchen grease removal、without chemicals 三个候选；具体粒度和类型尚未冻结。

### 工程原则

保留 source span/original；允许 0/1/多表达；不提前做 Concept formation；记录不确定性。

### 当前已定 / 未定

- **已定：** 0/1/多表达；original text 保留。
- **未定：** atomicity、span、subtype、schema、extraction method。

## 12. Normalization / Canonicalization

### 理论概念

Normalization 处理大小写、空白、Unicode 或可控变体；Canonicalization 为多个表达选择统一表示。两者都不覆盖原始证据。

### 解决的问题

car-detailing 与 Car detailing 可能只是格式差异；但 no chemicals 与 chemicals、15 oz 与 1.5 oz 不能被清洗混淆。

### 本项目对应物

original_text 与 normalized_expression 并存，normalization 可版本化并接受 Review。

### Steam Cleaner 示例

可统一空白和大小写，但不能删除 not、without、数字、单位或表面对象。

### 工程原则

original immutable；rule/version 可见；可逆优先；保留否定、单位和修饰词；normalization 不等于 semantic merge。

### 当前已定 / 未定

- **已定：** Normalization 不覆盖原文。
- **未定：** 规则、语言处理、stemming、translation、canonical label。

## 13. Semantic Resolution

### 理论概念

Entity Resolution 判断多个记录是否指向同一现实对象。Semantic Resolution 是类比：判断表达是否同义、上下位、相关、冲突或不确定。两者不是同一问题。

### 解决的问题

只按 exact string 会碎片化；只按 embedding similarity 会过度合并。

### 本项目对应物

可能关系包括 same/equivalent、broader/narrower、related-but-distinct、conflicting、uncertain、no relation；这些是教学候选，不是最终枚举。

### Steam Cleaner 示例

grout cleaning 与 bathroom cleaning 可能上下位；chemical-free 与 no detergent needed 可能近义；safe on hardwood 与 damages hardwood 围绕同一主题但立场相反。

### 工程原则

relation 与 merge 分开；保留否定；相似度只是信号；uncertainty 可 Review；关系有版本和证据。

### 当前已定 / 未定

- **已定：** 需要 Semantic Relation；不能等同 Entity Resolution。
- **未定：** 枚举、阈值、算法、merge policy、graph/storage。

## 14. Concept Formation / Abstraction / Concept Induction

### 理论概念

Abstraction 从具体表达形成更高层业务方向；Concept Induction 从数据归纳候选概念，而不是只套词表。

### 解决的问题

运营需要 Car Cleaning 这样的方向，而不是几十条近似 caption；但抽象过度又会失去真实含义。

### 本项目对应物

Concept 拥有 candidate name、type、supporting expressions/evidence、support context、uncertainty、machine revision 和 human review。

### Steam Cleaner 示例

steam clean car seats、car interior detailing、cleaning vehicle upholstery 可能支持 Car Cleaning，但是否合并和命名仍需规则与 Review。

### 工程原则

evidence-backed；抽象层级可审查；formation 与 typing 可分开；merge/split 可追踪；candidate 不等于 accepted。

### 当前已定 / 未定

- **已定：** Concept 证据约束与五类 typing。
- **未定：** induction、name generation、merge/split、cross-run identity。

## 15. Taxonomy vs Ontology

### 理论概念

Taxonomy 是分类层级；Ontology 进一步表达实体、概念和关系的语义网络。

### 解决的问题

项目当前需要稳定的运营顶层分类，不需要提前建设完整知识图谱。

### 本项目对应物

五类顶层 Taxonomy：USE_CASE、SELLING_POINT、PAIN_POINT、PRODUCT_FORM、USER_QUESTION。Semantic Relations 未来可能接近 ontology，但当前未冻结。

### Steam Cleaner 示例

Car Cleaning 属于 USE_CASE 是 taxonomy decision；它与 Handheld、Portability 或 Small Water Tank 的关系更接近 ontology question。

### 工程原则

先满足运营分类；不把 taxonomy 当完整世界模型；类型和关系分开；允许扩展；Review 可纠正 typing。

### 当前已定 / 未定

- **已定：** 五类顶层 Taxonomy。
- **未定：** 子类、跨类关系、ontology、跨产品 concept registry。

## 16. Evidence Support / Aggregation / Measurement Scale

### 理论概念

Aggregation 汇总多个观察；Evidence Support 说明多少独立证据、来源或对象支持 Concept；Measurement Scale 规定数值可进行什么比较。

### 解决的问题

28 Evidence Units + 2 platforms + 2M views + Trends 75 没有合法直接加法。

### 本项目对应物

可分别展示 Evidence Unit Count、Source Coverage、unique entity count、Raw occurrence、source-specific metrics、time/trend context 和 partial qualifiers。

### Steam Cleaner 示例

200 万播放说明该内容对象公开播放量高，不等价于两百万购买需求；Google Trends 75 是相对指数，不是 75 次搜索。

### 工程原则

先定义 counting unit；保留 source semantics；不同 scale 不混加；semantic group 与 aggregation 分开；高频可解释、可重算。

### 当前已定 / 未定

- **已定：** 高频列需要；不同 scale 不能乱加。
- **未定：** 公式、等级、阈值、权重、dedup 后计数、Deep 增量。

## 17. Human-in-the-loop

### 理论概念

HITL 让人参与机器候选的判断、修正和验收；它是知识资产形成机制。

### 解决的问题

Concept 的业务命名、合并、拆分和用途依赖运营语境，算法不能自动决定所有边界。

### 本项目对应物

Machine Candidate 与 Human Review 分开。Review 可表达 keep/reject、rename、merge/split、change type、edit business use、record uncertainty；最终枚举未冻结。

### Steam Cleaner 示例

系统可能把 car detailing 单独成 Concept；运营可决定合并到 Car Cleaning、保留子方向或拒绝，并保留原 Candidate 与理由。

### 工程原则

Review 不覆盖 Candidate；action 可追溯；accepted result 关联 revision；历史可 reopen；一次 Review 不自动成为所有产品永久规则。

### 当前已定 / 未定

- **已定：** Human Review 和 History 是核心能力；Human Knowledge 独立保存。
- **未定：** 操作枚举、权限、冲突处理、re-review、反馈学习。

## 18. Bronze / Silver / Gold 教学类比

### 理论概念

Medallion Architecture 常用 Bronze 表示原始层、Silver 表示清洗与可复用层、Gold 表示业务消费结果。

### 解决的问题

这组词帮助理解层次，但容易被误解成必须创建三个目录或数据库。

### 本项目对应物

~~~text
Bronze-like: Raw snapshots
Silver-like: Common Evidence + Expressions + Relations
Gold-like: Reviewed Concept Result
~~~

### Steam Cleaner 示例

28 JSON 是 Bronze-like validation assets；未来 Expression/Common Evidence 是 Silver-like；Review 后 Concept Table 是 Gold-like。

### 工程原则

类比服务理解；不直接推导物理存储；每层保留 lineage；derived asset 允许 revision；Gold 不删除 Bronze/Silver。

### 当前已定 / 未定

- **已定：** 分层责任与不覆盖原则。
- **未定：** 是否采用 medallion 命名、目录、表和存储技术。

## 19. 工程决策检查表

### Acquisition

- Role、Capability、Method 是否分开？
- 单 source failure 是否可隔离？
- Broad/Deep 是否共享 downstream contract？

### Raw / Evidence

- Raw 是否 immutable？
- Evidence 是否能回到 Raw field？
- missingness、time、region 和 native identity 是否保留？

### Processing

- Adapter 是否只做 source interpretation？
- 一条 Evidence 是否允许 0/1/多个 Expression？
- original 与 normalized 是否并存？
- semantic relation 是否先于无痕 merge？

### Support

- counting unit 是否清楚？
- measurement scale 是否混加？
- Partial coverage 是否透明？

### Human Review

- Machine Candidate 是否保留？
- Review 是否独立版本化？
- Accepted Result 是否关联 Analysis Revision？

任何方案如果答不清这些问题，都不能仅凭“代码更快写”进入 Current Baseline。

## 20. 当前推进顺序

~~~text
Q6.4 Processing Module Boundaries
-> 明确 source-specific vs shared responsibilities
-> 选择最小 vertical slice 验证合同
-> 再进入 Software Architecture / technology comparison
-> 得到明确授权后才 Walking Implementation
~~~

Steam Cleaner 和 28 Raw 适合作为验证切片，但不能反过来冻结所有产品的算法或物理架构。

## 21. 最终记忆句

1. Raw 保存事实，Adapter 解释 source，Common Evidence 提供共享语言。
2. Expression 从证据中抽取，Concept 从表达中归纳，两者都必须可追溯。
3. Semantic judgment 与 statistical fact 分开。
4. 高频基于清晰 measurement semantics，不是把所有数值相加。
5. Human Review 是独立知识资产。
6. Bronze/Silver/Gold 是教学类比，不是当前存储设计。
7. 今天冻结的是职责边界和产品语义；算法、模块、技术栈和 Software Architecture 仍未设计。
