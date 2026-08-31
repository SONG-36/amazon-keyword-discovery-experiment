# Execution Master Plan

> **Role:** Living Execution Plan / 执行总账
> **Authority:** Execution planning and execution record only
> **Status:** ACTIVE — Current execution step: P2 / Q6.4-B
> **Last updated:** 2026-08-31
> **Checkpoint:** `cfaab8b206aaf9bdae5437d5b3bedd1b3a12400f`

## 1. Purpose / Authority Boundary

本文是项目的 Living Execution Plan，统一记录重新整理后的开发方式、实施路线、当前执行步骤、进度、验证结果、偏差、学习与下一步。后续每完成或调整一个步骤，都应持续更新本文，使“计划、执行事实和下一动作”保持在同一份执行总账中。

本文只负责：

- roadmap；
- current execution step；
- progress；
- validation result；
- deviation；
- next action。

本文不是新的 Business / Product / System / Processing authority，不重新定义 `docs/01–03` 的基线，也不以施工便利替代尚未冻结的架构决策。若本文与 `docs/00–03` 发生冲突，以 `docs/00–03` 为准。

| 文档 | 回答的问题 | 当前角色 |
| --- | --- | --- |
| `docs/00_PROJECT_CURRENT_STATE.md` | Where are we? / 项目当前处于什么状态 | Current state authority / 项目状态入口 |
| `docs/01_BUSINESS_AND_PRODUCT_BASELINE.md` | What product? / 为什么做、产品要交付什么 | Business and Product authority |
| `docs/02_ACQUISITION_AND_DATA_BASELINE.md` | What data and how acquired? / 获取什么、能力与数据边界是什么 | Acquisition and Data authority |
| `docs/03_PROCESSING_AND_ENGINEERING_BASELINE.md` | How should processing/runtime behave? / 处理职责和运行语义是什么 | Processing and Engineering authority |
| `docs/04_THEORY_AND_ENGINEERING_GUIDE.md` | Why are these boundaries useful? / 理论和工程概念如何理解 | Teaching / Reference Guide；不拥有当前基线 authority |
| `docs/05_EXECUTION_MASTER_PLAN.md` | What do we do next, what happened, and what changed? | Execution plan and execution record |

`docs/evidence/**` 与 `docs/validation/**` 提供事实证据或验证资产；`docs/archive/**` 与 `docs/archive/future/**` 不拥有当前 authority。

## 2. Master Flow / 项目主航线

```mermaid
flowchart TB
    U["运营输入 Product Seed"]

    subgraph A["Acquisition / 数据获取"]
        A1["Broad Discovery<br/>API"]
        A2["Deep Enrichment<br/>API / 影刀 / Playwright"]
    end

    subgraph B["Bronze — Raw"]
        B1["Immutable Raw Data"]
    end

    subgraph C["Silver — Evidence Engineering"]
        C1["Source Adapter"]
        C2["Common Evidence Model"]
        C3["Quality / Missingness / Identity"]
        C4["Eligibility"]
    end

    subgraph D["Silver — Semantic Processing"]
        D1["Atomic Expression Extraction"]
        D2["Normalization"]
        D3["Semantic Relation"]
    end

    subgraph E["Gold — Business Knowledge"]
        E1["Concept Formation"]
        E2["Concept Typing"]
        E3["Evidence Support"]
        E4["Concept Table"]
        E5["Human Review"]
    end

    U --> A1
    U --> A2
    A1 --> B1
    A2 --> B1
    B1 --> C1 --> C2 --> C3 --> C4
    C4 --> D1 --> D2 --> D3
    D3 --> E1 --> E2 --> E3 --> E4 --> E5
```

这张图是系统主航线和工程地图，用于说明从运营输入到 Human Review 的完整责任链；它不是严格的施工甘特图，也不表示每个节点必须对应一个服务、目录、数据库表、部署单元或独立模型调用。

实际施工允许：

- 为修正已暴露的合同问题而局部回退；
- 用第二个或更多 source 做 cross-source validation；
- 在相邻层之间波浪式推进，以真实结果稳定边界；
- 在不改变 `docs/00–03` 基线的前提下调整实施顺序。

图中的 Bronze / Silver / Gold 是工程地图上的教学类比，不冻结物理存储分层。Broad 是 V0.1 API-first 主链；Deep 是同一 Research Run 下后续可选的 enrichment role，不因出现在全局地图中就自动进入当前实现范围。

## 3. Development Method

当前采用：

> **Minimum Upfront Design + Evidence-driven Evolution**

这既不是 Big Design Up Front，也不是 No Design。先建立足以保护核心语义和避免明显返工的最小设计，再用真实 Raw、确定性测试和跨 source 结果推动合同演化。

每个步骤采用统一闭环：

~~~text
解释够用的 20%
-> 写最小真实代码
-> 看真实结果 / tests
-> 补足被真实问题触发的理论与设计
-> 冻结已验证的边界
-> 进入下一步
~~~

执行原则：

1. 每一步都尽量产出以后保留的正式代码、合同、测试或验证资产，不做一次性玩具 Demo。
2. 一次只扩大一个可验证边界，避免在合同尚未被第二个 source 验证前批量复制 source-specific assumption。
3. 先保留事实、provenance、missingness 和 occurrence，再做语义或业务层判断。
4. 只有被真实结果验证的边界才可视为阶段性稳定；尚未验证的内容继续标记为 assumption、TBD 或 planned。
5. 新发现若推翻计划，先记录 Finding / Deviation / Reason，再调整路线或发起 baseline review。

## 4. Current Project State / Milestones

| Milestone | Status | Result / Evidence |
| --- | --- | --- |
| Documentation Re-baseline | **DONE** | `docs/00–04` 已形成当前状态、业务产品、数据获取、处理运行和教学 Guide 的重新基线 |
| Documentation checkpoint | **DONE** | Commit: `cfaab8b206aaf9bdae5437d5b3bedd1b3a12400f` |
| Q6.4-A — Current Code Reality Audit | **DONE** | 已核对当前实现现实，为第一个 executable processing boundary 确定起点 |
| Q6.4-B — First Executable Processing Boundary | **CURRENT / NEXT TO EXECUTE** | P2：Amazon Autocomplete Raw → Source Adapter → minimum Common Evidence |

### 4.1 Current Code Reality

当前代码几乎是空白 scaffold：没有真实 Raw reader、Source Adapter、Common Evidence 实现或 semantic pipeline。现阶段不能把旧设计、文档示意、Raw 目录存在或未来架构候选误认为已经可执行的系统能力。

因此当前不是从完整系统中补一个 parser，而是从真实 Golden Raw 开始建立第一条可执行、可测试、以后继续保留的 processing boundary。

### 4.2 Current Position

~~~text
Current = Q6.4-B / P2
Boundary Proof #1:
Amazon Autocomplete Raw
-> Source Adapter
-> minimum Common Evidence
~~~

## 5. Execution Roadmap

状态语言：

| Status | 含义 |
| --- | --- |
| **DONE** | 已执行并记录结果，当前接受条件已满足 |
| **CURRENT** | 正在执行 |
| **NEXT** | 已明确为下一个执行步骤，但尚未执行 |
| **PLANNED** | 已进入路线图，具体执行合同可在到达该步骤时细化 |
| **BLOCKED** | 存在明确 blocker，必须同时记录原因和解除条件 |

| Phase | Scope | Status | Exit / Primary Validation |
| --- | --- | --- | --- |
| P0 | Documentation Re-baseline | **DONE** | `docs/00–04` 重新基线完成并形成 checkpoint |
| P1 | Current Code Reality Audit | **DONE** | 真实代码起点与缺失能力已确认 |
| P2 | Boundary Proof #1: Amazon Autocomplete Raw → Source Adapter → minimum Common Evidence | **NEXT** | 真实 suggestions 可确定性转换并通过测试 |
| P3 | Boundary Proof #2: Google Autocomplete → same Common Evidence | **PLANNED** | 第二个 source 验证 shared contract，暴露并修正 Amazon-specific assumption |
| P4 | Broad Capability Coverage | **PLANNED** | 系统性覆盖 V0.1 Broad Required capabilities |
| P5 | Cross-source Quality / Missingness / Identity Hardening | **PLANNED** | 横向语义在多 source 真实样本中统一、加固、可表达、可测试 |
| P6 | Eligibility | **PLANNED** | Evidence eligibility 边界和结果可审查 |
| P7 | Atomic Expression Extraction | **PLANNED** | Evidence 可产生 0/1/多个可追溯最小业务表达 |
| P8 | Normalization | **PLANNED** | 原文不覆盖，规范化结果可追溯、可审查 |
| P9 | Semantic Relation | **PLANNED** | 关系判断与字符串相似、identity、统计事实分开 |
| P10 | Concept Formation / Concept Typing | **PLANNED** | evidence-backed candidates 进入五类顶层 taxonomy |
| P11 | Evidence Support | **PLANNED** | 支持事实保持 measurement semantics，不混加不同尺度 |
| P12 | Concept Table + Human Review | **PLANNED** | 运营主表、证据详情和独立 Review 闭环成立 |
| P13 | Research Run + Live Acquisition Integration | **PLANNED** | Broad API-first acquisition 与 Run-owned assets 可重复执行 |
| P14 | Web Integration | **PLANNED** | 接入 V0.1 Internal Operator Web Application 闭环 |

这张路线表不是永久冻结的排期。真实工程发现可以触发阶段拆分、合并、局部回退或顺序调整；每次变更必须记录 date、reason、affected phases、deviation、decision 和 next action，不允许只改状态而丢失原因。

## 6. Current Immediate Step — P2

### Status

**NEXT — NOT YET EXECUTED**

### Goal

用真实 Amazon Autocomplete capability 首次建立 executable Raw → Source Adapter → Common Evidence boundary。

### Input

- Golden Raw：`data/raw/autocomplete/steam_cleaner.json`
- 路径已于 2026-08-31 只读确认。
- Raw 只作为不可变输入读取；P2 不修改、清洗或重写该文件。

### Planned Work

- deterministic Raw read；
- Amazon Autocomplete capability-specific parsing；
- 逐项读取真实 `suggestions` occurrence；
- preserve original text；
- preserve provenance，包括 Raw 文件与 occurrence / field path；
- preserve occurrence semantics，不因文本相同或便利性去重而丢失出现事实；
- 建立 minimum Common Evidence representation；
- 添加 deterministic tests，覆盖正常解析、路径追溯与关键缺失语义。

### Not In Scope

- LLM；
- Concept；
- semantic merge；
- Web；
- DB architecture；
- Deep Enrichment；
- 一次性解析全部 28 Raw；
- 调用外部 API 或重新采集 Raw。

### Acceptance Criteria

1. 当前样本中的 `suggestions` 可稳定、确定性解析。
2. 每条 Evidence 都可追到具体 Raw occurrence / path，而不只追到文件级别。
3. Original text 被保留，不被 normalization、trim、改写或派生值覆盖。
4. 不做 semantic dedup 或 business dedup；重复出现不被无痕删除。
5. 字段不存在、显式 `null`、空字符串、空数组等状态不被 convenience defaults 静默抹平。
6. 相同输入产生稳定结果，deterministic tests PASS。

### Execution Result

**NOT YET EXECUTED**

### Findings

TBD

### Deviations

**NONE**

### Learning / Decision

TBD

### Next

P3 — Google Autocomplete → same Common Evidence。

## 7. P3 Purpose — Cross-source Boundary Validation

P3 将 Google Autocomplete 接入 P2 建立的同一个 Common Evidence contract，目的不是复制 Amazon parser，而是验证 Common Evidence 是否真的 common。

P3 必须重点检查：

- shared representation 是否依赖 Amazon 字段名、层级或 suggestion 形状；
- source relationship、request context、occurrence path 与 missingness 能否表达 Google 的真实语义；
- downstream 是否只依赖 Common Evidence，而不需要认识 Amazon / Google payload；
- 为兼容第二个 source 所做的扩展是否保留两个 source 的事实差异。

如果 Google 暴露 Amazon-specific assumption，则回到 P2/P3 的合同与测试共同修正，记录 deviation、reason、affected contract 和 decision。此类回退属于预期的 evidence-driven evolution，不视为路线失败。

## 8. Broad Coverage Principle

当前路线不是只为了跑一个 Demo。P2/P3 的 Boundary Proof 只负责以两个真实 capability 建立并交叉验证正确的工程合同；边界验证后，必须在 P4 系统性覆盖 V0.1 Broad Required capabilities。

当前原则：

1. 现有 28 Raw 是 Golden Validation Dataset，用于人工验证、回归、data quality、lineage、identity 和 missingness 检查。
2. Golden Raw 文件数量不等于当前必须实现的 parser 数量；实现范围由当前产品 profile 与 capability role 决定。
3. 必须明确区分 `BROAD_REQUIRED`、`ENRICHMENT_OR_HISTORICAL` 和 `OUT_OF_CURRENT_PROFILE`。
4. P4 以 V0.1 Broad Required capability coverage 为完成目标，不以“解析 28 个文件”作为表面完成度。
5. Deep Enrichment 后续按可验证的业务增益接入，例如是否显著增强 PAIN_POINT、USER_QUESTION 或其他 Concept support；不能仅因某份 Raw 已存在就强制当前实现。
6. 新 capability 应复用已验证的 Common Evidence boundary，并用真实差异推动 shared contract 演化，而不是把 provider schema 提升为业务模型。

## 9. Progress / Execution Record Template

后续每个 Pn 使用以下模板。开始执行前补全 Input、Planned Work、Not In Scope 和 Acceptance Criteria；执行后不得只把状态改成 DONE，必须同时记录结果、发现、偏差、决策和下一步。

~~~markdown
## Pn — <Step Name>

### Status
NEXT / CURRENT / DONE / BLOCKED

### Goal
<本步骤要建立或验证的边界>

### Input
<真实输入、版本、路径或前置合同>

### Planned Work
- <planned item>

### Not In Scope
- <explicit exclusion>

### Acceptance Criteria
1. <deterministic, inspectable criterion>

### Execution Result
<NOT YET EXECUTED，或实际命令/产物/测试结果的摘要>

### Findings
- <真实观察到的事实，包括 unexpected data shape>

### Deviations
- <NONE，或 planned vs actual、reason、impact>

### Decisions / Learning
- <由 evidence 支持的阶段性决策；注明是否需要 baseline review>

### Next
<下一执行动作、owner/blocker（如适用）>
~~~

## 10. Execution Ledger

| Date | Phase | Event | Validation / Result | Deviation | Next |
| --- | --- | --- | --- | --- | --- |
| 2026-08-30 | P0 | Documentation Re-baseline checkpoint | Commit `cfaab8b206aaf9bdae5437d5b3bedd1b3a12400f` | NONE | P1 |
| 2026-08-31 | P1 | Current Code Reality Audit completed | 几乎空白 scaffold；无真实 Raw reader / Source Adapter / Common Evidence / semantic pipeline | NONE | P2 |
| 2026-08-31 | P2 | Execution step opened | Golden Raw 路径已只读确认；尚未实现或执行测试 | NONE | Execute P2 |

## 11. Deviation / Roadmap Change Record

当前记录：**NONE**。

未来每项变更至少记录：

| Field | Required content |
| --- | --- |
| Date | 发现或批准变更的日期 |
| Trigger | 触发变更的真实结果、测试或限制 |
| Planned | 原计划或原 acceptance contract |
| Actual | 实际观察或执行结果 |
| Reason | 为什么需要偏离或调整 |
| Impact | 影响的 phase、contract、asset、test 或 baseline |
| Decision | 接受、修正、回退、拆分、延期或发起 baseline review |
| Next | 明确下一动作 |

## 12. Change Discipline

1. `docs/05_EXECUTION_MASTER_PLAN.md` 是 living document，可以随每次执行频繁更新。
2. `docs/01–03` 只在真正的 Business / Product / Acquisition / Data / Processing / Runtime baseline 变化时更新，不能为了匹配当前实现而频繁漂移。
3. 如果执行结果可能推翻 baseline，不得静默修改 `docs/01–03`；先在本文记录 Finding 与 Deviation，再单独 review、批准并记录 baseline change。
4. `docs/00_PROJECT_CURRENT_STATE.md` 继续作为项目当前状态入口；重大 phase 或 next-action 变化需要另行判断是否同步更新，但不得在没有授权时顺手修改。
5. `docs/04_THEORY_AND_ENGINEERING_GUIDE.md` 继续承担教学和解释职责，不替代 authority 文档，也不以理论示意冻结实现。
6. `docs/archive/**`、`docs/archive/future/**`、旧方案和 future blueprint 不拥有当前 authority；可验证事实只能在明确 provenance 下作为输入。
7. 计划状态、执行结果和验证证据必须分开：PLANNED 不等于 implemented，文件存在不等于 capability 可执行，测试未运行不得写 PASS。
8. 所有 DONE 必须能指向实际产物或验证结果；所有 BLOCKED 必须写明 blocker 和解除条件。

## 13. Current Next Action

在不调用 API、不修改 Raw、不提前实现 LLM / Concept / Web / DB 的前提下，执行 P2：

~~~text
data/raw/autocomplete/steam_cleaner.json
-> deterministic Raw reader
-> Amazon Autocomplete Source Adapter
-> minimum Common Evidence
-> deterministic tests
~~~

P2 完成并记录实际结果后，再进入 P3，用 Google Autocomplete 对同一 Common Evidence boundary 做 cross-source validation。
