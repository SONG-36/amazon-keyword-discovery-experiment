# Project Current State

> **Current Phase:** Project Re-baseline / Pre-Software-Architecture Engineering Baseline
> **Last updated:** 2026-08-30
> **Next:** Q6.4 — Processing Module Boundaries / shared vs source-specific responsibilities

## 1. 本文职责

本文是当前项目状态的首要入口，只回答：

1. 项目现在要做什么；
2. Q1 到 Q6.3 哪些已关闭、哪些仍在进行；
3. 哪些结论可以约束后续工程；
4. 下一步是什么，以及哪些工作尚未获准。

详细基线：

- 业务目标、运营输出和信息需求：**docs/01_BUSINESS_AND_PRODUCT_BASELINE.md**
- Acquisition 能力、数据覆盖和 Steam Cleaner 验证：**docs/02_ACQUISITION_AND_DATA_BASELINE.md**
- Processing、Research Run、资产和运行语义：**docs/03_PROCESSING_AND_ENGINEERING_BASELINE.md**
- 理论与工程认知地图：**docs/04_THEORY_AND_ENGINEERING_GUIDE.md**

建议阅读顺序：

~~~text
README
  -> docs/00_PROJECT_CURRENT_STATE.md
  -> docs/01_BUSINESS_AND_PRODUCT_BASELINE.md
  -> docs/02_ACQUISITION_AND_DATA_BASELINE.md
  -> docs/03_PROCESSING_AND_ENGINEERING_BASELINE.md
~~~

## 2. 权威与状态语言

| 标签 | 含义 |
| --- | --- |
| **Current Baseline** | 今天已经确认，可作为当前工程的上游约束 |
| **Working Assumption / Candidate** | 当前倾向或可用于后续比较，但尚未冻结 |
| **Validation Asset** | 用于验证、回归和复核的样本或证据，不是最终运行时依赖 |
| **Open / Not Yet Designed** | 尚未决定，不能由旧文档、样本特例或实现便利替代决策 |

### 2.1 Documentation Authority / Navigation

| 文档区域 | 当前角色 |
| --- | --- |
| `docs/00_PROJECT_CURRENT_STATE.md`、`01_BUSINESS_AND_PRODUCT_BASELINE.md`、`02_ACQUISITION_AND_DATA_BASELINE.md`、`03_PROCESSING_AND_ENGINEERING_BASELINE.md` | **CURRENT AUTHORITY** |
| `docs/04_THEORY_AND_ENGINEERING_GUIDE.md` | **CURRENT TEACHING / REFERENCE GUIDE**；不拥有 Business / Product / Acquisition / Processing authority |
| `docs/evidence/**` | **FACT EVIDENCE ONLY** |
| `docs/validation/**` | **VALIDATION ASSETS ONLY** |
| `docs/archive/2026-08_pre_rebaseline/**` | **HISTORICAL ONLY** |
| `docs/archive/future/**` | **FUTURE ONLY** |

Historical / Future documents do not own current project authority.

若旧文档与本轮 Q1→Q6.3 新结论冲突，以这组 Current Baseline 为准。旧 **docs/archive/2026-08_pre_rebaseline/**、旧规划和未来蓝图只属于 historical/superseded design input；其中可验证的 API、Raw、字段和运行事实仍可作为事实证据。

## 3. 一句话产品定义

**Current Baseline**

> Operator 输入 Product Seed + Market，系统自动获取该产品的多源市场数据，完成可追溯的处理和语义归纳，输出运营可使用并可人工 Review 的 Market Concept Table。

最终产品不是“分析固定 28 个 Steam Cleaner JSON 的工具”。Steam Cleaner 与现有 28 份 Raw 只是 Golden Validation Assets。

## 4. 当前主链

~~~mermaid
flowchart LR
    A["Operator<br/>Product Seed + Market"]
    B["Research Run"]
    C["Broad Acquisition"]
    D["Raw Snapshots"]
    E["Common Evidence"]
    F["Expressions & Semantics"]
    G["Machine Candidate Concepts"]
    H["Market Concept Table"]
    I["Human Review"]
    J["Saved Research Asset"]

    A --> B --> C --> D --> E --> F --> G --> H --> I --> J
~~~

V0.1 只实现 API-first Broad 主链。Deep 是同一 Research Run 下的可选 Acquisition Role，当前不默认触发，也不属于本轮实现授权。

## 5. Q1→Q6.3 状态

| 问题 | 当前状态 | 当前结论 |
| --- | --- | --- |
| Q1 — Business Output | **CLOSED** | 主输出是五类 Market Concept Table；技术细节不塞进主表 |
| Q2 — Required Business Information | **CLOSED** | 需要 Search Demand、Product Market、Social Content、Consumer Voice、Trend Context |
| Q3 — Repeatable Acquisition Capabilities | **CLOSED WITH KNOWN GAPS** | 主要 Product Seed-driven Discovery 能力已验证可重复；部分 endpoint 和 continuation/region 语义仍有缺口 |
| Q4 — Steam Cleaner Validation | **VALIDATION IN PROGRESS** | 28 Raw 初步可支持五类 Concept Draft，但用户尚需亲自完成 Draft 并与运营标准对照；频率映射未冻结 |
| Q5 — Evidence → Concept Process | **PROCESS FRAMEWORK BASELINED; DETAILED ALGORITHMS OPEN** | 处理职责链和横向约束已形成；粒度、关系、合并和高频算法未冻结 |
| Q6.1 — V0.1 Product Runtime Shape | **CLOSED** | Python-first Internal Operator Web Application；技术栈未冻结 |
| Q6.2 — Research Run as Asset Root | **CLOSED** | Run 是一次独立研究快照和全部研究资产的根；支持独立状态维度与多个 Analysis Revision |
| Q6.3 — Broad vs Deep Acquisition | **CLOSED** | Broad/Deep 是同一 Run 的两种 Acquisition Role；V0.1 只实现 Broad API-first |

## 6. 已关闭的上游约束

### 6.1 运营输出

第一版主表列：

- 类型；
- Concept / 方向；
- 代表表达；
- 高频程度；
- 用途。

五类 Concept：

- **USE_CASE**
- **SELLING_POINT**
- **PAIN_POINT**
- **PRODUCT_FORM**
- **USER_QUESTION**

“高频程度”是已确认字段需求，但计算和等级映射仍是 Open。

### 6.2 Acquisition 与数据

- 当前主要 Discovery 能力可以覆盖五类信息中的四类，Consumer Voice 为 Partial；
- Acquisition 必须可替换；API、Yingdao、Playwright 或未来 Provider 是 method，不是业务结构；
- 单个 Acquisition Unit 逻辑独立，单一 source 失败不自动等于整个 Run 失败；
- Broad 和 Deep 最终进入共享 Evidence processing。

### 6.3 Processing

~~~text
Raw
-> Source Adapter
-> Common Evidence
-> Evidence Eligibility
-> Atomic Business Expression Extraction
-> Expression Normalization
-> Semantic Relation
-> Concept Formation
-> Concept Typing
-> Evidence Support
-> Business Output
-> Human Review
~~~

Provenance / Lineage、Missingness / Data Quality、Identity / Dedup 是贯穿全链的横向约束。

### 6.4 Research Run

- 每次 Product Seed + Market 研究创建独立 Run；
- Run 生命周期不依附浏览器页面；
- 同一产品再次研究默认新建 Run，不覆盖旧 Run；
- Raw 和 Acquisition history 不覆盖；
- Derived Assets 可重生成，但仍应持久化；
- Human Review 是独立 Human Knowledge；
- 同一 Run 可拥有多个 Analysis Revision。

三个状态维度保持独立：

~~~text
Run Phase
Source Coverage
Human Review
~~~

因此 RESULT_READY + PARTIAL + REVIEWED 是合法组合。

## 7. 当前 Validation 状态

**Validation Asset**

- Golden Validation Seed：Steam Cleaner
- 当前 Golden Raw：28 份
- BROAD_REQUIRED：10
- ENRICHMENT_OR_HISTORICAL：17
- OUT_OF_CURRENT_PROFILE：1（Google Trending Now US 24h）

| Concept Type | 当前判断 |
| --- | --- |
| USE_CASE | SUFFICIENT |
| SELLING_POINT | SUFFICIENT |
| PAIN_POINT | SUFFICIENT FOR DRAFT |
| PRODUCT_FORM | SUFFICIENT |
| USER_QUESTION | PARTIAL |

USER_QUESTION 较弱不等于 Raw 完全没有问题表达；Google Search 原始 Raw 中已有 questions，当前中间抽取可能存在遗漏。

Q4 关闭前仍需要：

1. 用户亲自基于 28 Raw 完成一版 Concept Draft；
2. 与实际运营标准对照；
3. Review 五类 Concept 的业务可用性；
4. 再决定“高 / 中高 / 中 / 低”等支持度表达如何定义。

之前中间层出现的 **data/raw/steam_cleaner/...** 等额外来源不属于 inventory 所列 28 Raw，不得无 provenance 说明进入 Q4 核心结论。

## 8. Open / Not Yet Designed

- Q6.4 Processing module boundaries；
- source-specific 与 shared responsibilities 的最终划分；
- Software Architecture；
- 技术栈最终选择；
- 数据库、Web framework、任务执行方案；
- RELEVANT / CONTEXT_ONLY / OUT_OF_SCOPE 细则；
- Atomic Expression 拆分粒度；
- Semantic Relation 最终枚举与判定；
- Concept merge/split 规则；
- 高频/支持度公式和等级映射；
- LLM、embedding、规则或其他算法的选型；
- Deep 的触发、选择、预算和停止规则；
- production storage schema 与部署方案。

FastAPI/HTMX、SQLite 等只可作为 Candidate，不是 Current Baseline。

## 9. 下一步

**NEXT: Q6.4 — Processing Module Boundaries / shared vs source-specific responsibilities**

Q6.4 应回答：

1. 哪些职责必须留在各 Source Adapter；
2. 从哪个合同开始进入 shared processing；
3. Common Evidence 最少需要表达哪些语义，而不提前冻结数据库；
4. 哪些步骤是确定性处理，哪些是语义判断；
5. provenance、missingness 和 identity 如何跨模块保持完整；
6. 最小 vertical slice 如何验证边界。

Q6.4 不是完整 Software Architecture，也不是实现授权。

## 10. 当前工程边界

~~~text
Software Architecture: NOT YET DESIGNED
Technology Stack: NOT YET FROZEN
Walking Implementation: NOT YET AUTHORIZED
~~~

本次 Round 1 只建立 Current Baseline 文档。未移动或删除旧文件，未改 src/ 或 tests/，未调用 API，未新增 Raw，未 commit，未 push。
