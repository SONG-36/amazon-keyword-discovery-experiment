# Execution Master Plan

> **Role:** Living Execution Plan / Living Execution Ledger
> **Authority:** Execution route, current step, progress, results, deviations, and next action only
> **Status:** ACTIVE — Review Gate A DONE；Current NEXT is Phase 2B-2
> **Last updated:** 2026-08-31
> **Documentation Re-baseline checkpoint:** `cfaab8b206aaf9bdae5437d5b3bedd1b3a12400f`
> **Current code checkpoint:** Common Evidence V0.1 identity contract — this execution update

## 1. Purpose / Authority Boundary

本文是项目的 Execution Master Plan / Living Execution Ledger。它只负责记录执行路线、当前步骤、进度、实际结果、偏差、路线变更和下一步，使计划与代码现实保持同步。

本文不重新定义 Business、Product、Acquisition、Data、Processing 或 Runtime baseline，也不能因为施工方便而替代尚未冻结的架构决策。若本文与 `docs/00–03` 冲突，以 `docs/00–03` 为准。

| 文档 | 回答的问题 | Authority / Role |
| --- | --- | --- |
| `docs/00_PROJECT_CURRENT_STATE.md` | Where are we? / 当前在哪里 | Current state authority / 项目状态入口 |
| `docs/01_BUSINESS_AND_PRODUCT_BASELINE.md` | What product? / 做什么产品 | Business and Product authority |
| `docs/02_ACQUISITION_AND_DATA_BASELINE.md` | What data / acquisition capability? / 获取什么数据、具备什么采集能力 | Acquisition and Data authority |
| `docs/03_PROCESSING_AND_ENGINEERING_BASELINE.md` | How should processing/runtime behave? / 处理职责与运行语义 | Processing and Engineering authority |
| `docs/04_THEORY_AND_ENGINEERING_GUIDE.md` | Why / how to understand? / 理论与工程认知 | Theory / teaching guide，不拥有当前 baseline authority |
| `docs/05_EXECUTION_MASTER_PLAN.md` | What next, what happened, what changed? / 如何执行 | Execution plan / progress / results / deviations |

`docs/05` 可以随真实执行频繁调整。`docs/01–03` 只有在对应 baseline 真正变化、经过单独 review 时才更新；不得为了配合当前实现而漂移。`docs/evidence/**` 与 `docs/validation/**` 是事实证据或验证资产；`docs/archive/**` 与旧版 `05` 只作为历史材料，不拥有当前 authority。

## 2. Master Flow / 系统主航线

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

这是系统主航线和职责地图，不是严格甘特图。逻辑链顺序与施工顺序可以不同，也不表示每个节点必须成为独立服务、目录、数据库表、部署单元或模型调用。

当前把 Research Run / Raw Asset Foundation 提前，是为了让每次真实搜索从一开始就成为可保存、可追溯、可重开、可重处理的研究资产，而不是先把结果临时放在脚本内存中，最后再补资产语义。

Bronze / Silver / Gold 只是工程地图上的教学类比，不冻结物理存储分层。Broad 是 V0.1 API-first 主链；Deep 是同一 Research Run 下未来可选的 enrichment role，不因出现在总图中就自动进入当前实现范围。

## 3. Development Method

当前采用：

> **Minimum Upfront Design + Evidence-driven Evolution**

新的执行方法：

1. 先建立稳定的数据获取、保存和追溯底座。
2. 批量覆盖已确认的 V0.1 Broad capabilities。
3. 将不同 source 的稳定 schema 映射到 system-owned Common Evidence。
4. 再集中进入 Evidence → Concept 主链。
5. 最后完成 Live productization / Internal Operator Web App。

统一闭环：

```text
解释够用的 20%
→ 写最小真实代码
→ 看真实 Raw / tests / execution result
→ 补足被证据触发的理论与设计
→ 阶段性稳定已验证边界
→ 进入下一步
```

执行原则：

1. 每一步边做边学；用真实代码和真实 Raw 驱动抽象。
2. 不做 Big Design Up Front，也不做无设计乱写；只做足以保护核心语义、降低明显返工的 minimum upfront design。
3. 已验证模块保留为正式代码、合同和测试，不做一次性教学 Demo。
4. 一类稳定 provider/capability schema 对应一个 capability-specific adapter；不是一份 Raw 对应一个 parser，也不是一个 Product Seed 对应一个 adapter。
5. 先保留事实、provenance、identity、missingness 和 occurrence，再做语义归纳或业务判断。
6. Amazon Autocomplete 已完成 Reader boundary 与 Source Adapter boundary 的学习和验证任务；不再要求它单源一路走到 Concept Table。
7. 新发现若推翻计划，先记录 Finding / Deviation / Reason，再调整路线；若触及 `docs/00–03`，另行发起 baseline review。

## 4. Status Language

| Status | 含义 |
| --- | --- |
| **DONE** | 已实现并有可核验产物或结果，当前 acceptance 已满足 |
| **CURRENT** | 正在执行，已有实际工作进入该边界 |
| **NEXT** | 已明确为下一执行入口，但尚未开始实现 |
| **PLANNED** | 已进入路线图，具体执行合同可在接近该阶段时细化 |
| **PARTIAL** | 只完成该范围中的一部分，必须明确已完成与缺失边界 |
| **BLOCKED** | 存在明确 blocker，必须同时记录原因和解除条件 |
| **NOT IMPLEMENTED** | 当前代码中不存在该实现；不能由 Raw 存在或 capability 已验证推断为已实现 |

## 5. Execution Roadmap

Phase 0 是已完成的重新基线与代码现实起点；Phase 1–4 是四个向前交付阶段。施工允许在相邻阶段之间用真实结果迭代，但不得丢失阶段目标、实际结果和变更原因。

| Phase | Scope | Status | Exit / Primary Validation |
| --- | --- | --- | --- |
| Phase 0 | Re-baseline & Code Reality | **DONE** | Authority 重新基线完成；真实代码起点、Raw Reader 和第一个 Source Adapter 已核验 |
| Phase 1 | Data Acquisition & Raw Asset Foundation | **DONE — PASS** | Product Seed + Market 可创建 Run；真实 Amazon Autocomplete live response 可持久化为 Run-owned、不可覆盖、可定位、可重读的 Raw snapshot；SUCCESS / EMPTY / FAILED / PARTIAL 与 failure isolation 已验证 |
| Phase 2 | Multi-source Evidence Engineering | **CURRENT — REVIEW GATE A DONE；PHASE 2B-2 NEXT** | V0.1 Broad capability-specific adapters 覆盖完成，并统一进入 Common Evidence；provenance / identity / missingness / quality 系统性收敛 |
| Phase 3 | Evidence → Business Knowledge | **PLANNED** | Common Evidence 经 Eligibility 到 Concept Table / Human Review 的共享链路可执行、可追溯、可验证 |
| Phase 4 | Productization | **PLANNED** | 已验证的 Acquisition + Processing + Concept pipeline 包装为 Internal Operator Web App，并支持历史重开 |

### 5.1 Phase 0 — Re-baseline & Code Reality

**Status: DONE**

完成内容：

- Documentation Re-baseline 完成，checkpoint：`cfaab8b206aaf9bdae5437d5b3bedd1b3a12400f`。
- Current Code Reality Audit 完成。
- Deterministic Raw Reader 已实现并提交：`0bb1770`。
- Amazon Autocomplete Source Adapter 已实现并提交：`fa72c96`。
- 当前工作树在本轮编辑前为 clean；不存在“Adapter 已实现但未提交”的 blocker。

Phase 0 证明了 Raw Reader 与 capability-specific Source Adapter 的职责边界。它不等于 Common Evidence、Research Run persistence 或完整 processing pipeline 已实现。

### 5.2 Phase 1 — Data Acquisition & Raw Asset Foundation

**Status: DONE — PASS**

目标是建立可重复的数据入口：

```text
Product Seed + Market
→ Research Run
→ 至少一个真实 Live Broad API capability
→ Acquisition Unit
→ Run-owned Raw snapshots + acquisition status/context
→ 可供 Adapter 重开与重处理
```

本阶段不只建立空的 Run / persistence framework，还必须用至少一个真实 Broad capability 验证从 Product Seed + Market 到 Run-owned Raw snapshot 的 live path。本阶段不要求一次完成 Web，可以先建立 Python-first / internal executable flow。初始实现可以 filesystem-visible，但物理持久化设计保持开放；Raw / artifacts 可以文件化，状态与关系未来可以数据库化。不得在此时冻结 final directory schema、SQL schema 或数据库技术。

详细执行合同见第 7 节。

### 5.3 Phase 2 — Multi-source Evidence Engineering

**Status: CURRENT — REVIEW GATE A DONE；PHASE 2B-2 NEXT**

目标是针对 V0.1 Broad Required capabilities 建立 capability-specific adapters，并将 provider/capability schema 统一翻译为 Common Evidence。

范围包括：

- Amazon Search / Amazon Autocomplete；
- Google Search / Google Autocomplete；
- Google Trends Related Queries / Timeseries；
- TikTok TT-15 / TT-17；
- YouTube YT-10；
- Instagram IG-12，按当前 baseline 保留 PARTIAL 与 market/region caveat。

关键边界：

- 一类稳定 schema / capability 一个 adapter，不按 28 份 Raw 机械计算 parser 数。
- 更换 Product Seed 或 Market 时复用同一个 capability adapter。
- Source Adapter 负责 provider/capability schema translation；Common Evidence 负责 system-owned shared semantics。
- provenance / identity / missingness / quality 在多源真实样本中系统性收敛。
- Amazon Autocomplete Adapter 是第一个已实现样本，是后续多源覆盖的 seed module；它不代表最终 Common Evidence schema，也不要求沿 Amazon 单源继续做到 Concept。

Capability coverage 见第 8 节。

### 5.4 Phase 3 — Evidence → Business Knowledge

**Status: PLANNED**

目标是统一处理 Common Evidence，形成运营可使用、可追溯、可人工 Review 的 Concept Table：

```text
Common Evidence
→ Eligibility
→ Atomic Expression Extraction
→ Normalization
→ Semantic Relation
→ Concept Formation
→ Concept Typing
→ Evidence Support
→ Concept Table
→ Human Review
```

这是后续重点学习区，可能涉及 NLP、LLM、embedding、clustering、semantic resolution 和 statistics。本文只安排职责与验证顺序，不提前选择具体模型、算法、供应商或阈值。

### 5.5 Phase 4 — Productization

**Status: PLANNED**

目标是把已验证的 Acquisition + Processing + Concept pipeline 包装为 V0.1 Internal Operator Web App：

- New Research；
- Run Progress；
- Result & Review；
- History / Reopen；
- 通过 Web 暴露已在 Phase 1–3 跑通的 live acquisition workflow；
- 后续可选 Deep Enrichment UI / operator flow。

Web 技术栈尚未冻结。FastAPI、HTMX、SQLite 等仍只是 candidate，不得在本计划中写成已定架构。

## 6. Current Immediate Position

### Verified Current Facts

- Deterministic Raw Reader 已实现并提交。
- Amazon Autocomplete Source Adapter 已实现并提交。
- Phase 1A Research Run / Acquisition Unit / immutable Raw Snapshot provisional filesystem foundation 已实现并验证。
- Phase 1B Amazon Autocomplete live acquisition 已接入并以 `Portable Carpet Cleaner` / `US` 完成真实运行验证。
- Phase 1C 已持久化 SUCCESS / EMPTY / FAILED / PARTIAL terminal outcomes，并验证 failure isolation、list/reopen、coverage 与无 API reprocessing。
- Phase 2A Common Evidence V0、Amazon Autocomplete mapper 与 immutable derived Evidence batch persistence 已实现并验证。
- Phase 2B-0 已只读审计 10 个 Broad Golden Raw；Reality Matrix 为 PASS_WITH_GAPS。
- Phase 2B-1 已实现 Google Autocomplete 与 TikTok TT-15 source adapter、Common Evidence mapper、Raw-first live acquisition 和 Evidence persistence；三平台 `SEARCH_SUGGESTION` shared semantics 已验证。
- Review Gate A 已将 Common Evidence 演进为 V0.1，加入 optional `source_entity_id` 与 required `source_resource_type`，并正式分离 native entity identity 与 snapshot occurrence identity。
- 当前 `src/` 中已实现的 live ingestion 包括 Amazon Autocomplete、Google Autocomplete 与 TikTok TT-15；其他 Broad live capabilities 不得虚构为已实现。

### Current Position

```text
Phase 0                         DONE
Phase 1A Run + Raw Foundation  DONE
Phase 1B Live Broad capability DONE
Phase 1C Runtime hardening     DONE
Phase 1 overall               PASS
Phase 2 Amazon seed module     DONE
Phase 2A Common Evidence V0    DONE
Phase 2B-0 Raw Reality Matrix  DONE — PASS_WITH_GAPS
Phase 2B-1 Suggestion Family   DONE — PASS
Review Gate A                 DONE — PASS
Phase 2B-2 Discovery/Content  NEXT — NOT STARTED
Phase 3 Evidence → Concept     PLANNED
Phase 4 Productization         PLANNED
```

### Current NEXT

> **Phase 2B-2 — Discovery / Content Family；NOT STARTED**

Review Gate A 已接受 `source_entity_id`、`source_resource_type` 与 two identity layers；Amazon、Google、TikTok Search Suggestion Family 全部兼容 Common Evidence V0.1。

Current NEXT 是 Phase 2B-2，但尚未开始 implementation；不得把本次 contract update 解释为 Amazon Search、Google Search、TT-17、YouTube 或 Instagram 已接入。

## 7. Phase 1 — Data Acquisition & Raw Asset Foundation

### Status

**DONE — PASS — 2026-08-31**

### Goal

建立可重复的 Research Run 资产根和 Raw snapshot 持久化机制，并接入至少一个真实 Broad API capability，使 Product Seed + Market 的 live response 能被保存、追溯、重开、审计和重新处理。

### Must Establish

- run identity；
- `product_seed`；
- `market`；
- `created_at` 与 basic lifecycle context；
- acquisition unit semantics；
- source / platform / capability；
- request context；
- acquisition status；
- 至少一个真实 Broad capability 的 live integration；
- raw snapshot reference；
- immutable Raw principle；
- source failure isolation；
- source coverage `PARTIAL` semantics；
- failure、empty、partial 与 success 的可区分表达。

Acquisition unit 应是可独立记录状态和 Raw 的逻辑执行单元。单一 source/capability 失败不能迫使其他可用 source 停止，也不能自动把整个 Run 伪装为失败；合法结果可以是 `RESULT_READY + PARTIAL`。同样，failure 不能伪造成 empty data，empty response 也不能无痕当作 success-with-content。

### Not Yet Freeze

- final SQL schema；
- ORM；
- SQLite / Postgres；
- final filesystem layout；
- background job framework；
- Web framework；
- final API orchestration framework；
- final provider router；
- deployment topology；
- production storage architecture。

### Initial Implementation Strategy

可以先采用 Python-first、filesystem-visible 的内部可执行流程，让 Run、attempt/context 与 Raw snapshot 能被直接观察和测试。该选择只是最小实现策略，不是最终物理架构决定。

Phase 1 内部采用轻量施工顺序，不升级为新的 architecture authority：

1. **Phase 1A — Research Run + Raw Snapshot Foundation**；
2. **Phase 1B — One Real Live Broad Capability Integration**；
3. **Phase 1C — Acquisition status / failure isolation / lookup / reopen hardening**。

在足够多真实 acquisition 与 reprocessing 证据出现之前，保持以下开放性：

- Raw snapshot 和大体积 artifact 适合文件化保存；
- lifecycle status、identity、关系与索引未来可能数据库化；
- shared semantics 先通过行为和 acceptance 稳定，再决定最终 schema 与 storage boundary。

### Not In Scope for the Foundation Step

- 一次完成 Internal Operator Web App；
- 实现 Common Evidence 或 Evidence → Concept；
- 批量实现所有 adapters；
- 接入 Deep Enrichment；
- 冻结 production database / filesystem schema；
- 以临时脚本调用外部 API 后只保留内存结果。

### Foundation Acceptance Criteria

1. 能以 Product Seed + Market 创建一个独立 Research Run，并获得稳定、可引用的 run identity。
2. 能把一次 capability response 归属到该 Run 和明确的 acquisition unit / attempt。
3. 每个 snapshot 保留 source/platform/capability、request context、created context 与 status 的可追溯关系。
4. Raw snapshot 不覆盖历史；同产品再次研究或同 capability 再次执行不会无痕替换旧 Raw。
5. 能从 Run 或 snapshot reference 重新定位某个 Raw snapshot。
6. acquisition failure 不需要伪造成 empty data；failure、empty、partial、success 可区分。
7. 单一 source failure 可隔离，其他可用 acquisition units 能继续形成可用资产。
8. 后续 capability-specific Adapter 能读取已保存 snapshot，而不依赖原 API 调用仍在内存中。
9. 至少一个真实 Broad capability 已验证完整 live path：Product Seed + Market → Research Run → Live Broad API → Acquisition Unit → Run-owned Raw snapshot。
10. 行为有确定性测试，并以真实或 fixture-equivalent provider response 验证 ownership、immutability、lookup 与 failure semantics。

### Expected Execution Record

Phase 1 开始后，应在本文补充：采用的最小 physical strategy、实际产物、测试结果、暴露的语义问题、偏差、未冻结项和 Phase 2 handoff；不得只把状态改成 DONE。

### Phase 1A Execution Result

**Status: DONE — 2026-08-31**

**Files / executable contracts**

- `src/amazon_keyword_discovery/ingestion/research_run_store.py`：Research Run、Acquisition Unit、Raw Snapshot 与最小 filesystem store；
- `tests/test_research_run_store.py`：ownership、secret sanitization、immutability、multiple snapshots、reopen/lookup application flow；
- `.gitignore`：`data/runs/` runtime root 不进入 Git。

**PROVISIONAL FILESYSTEM IMPLEMENTATION**

当前 physical strategy 为 `<runtime_root>/<run_id>/run.json`，Acquisition Unit 与 Raw Snapshot 位于该 Run 的 `acquisitions/` 子树。Metadata 使用 JSON；Raw body 以 `response.body` 原始 bytes exclusive-create 保存。该布局仅用于 Phase 1 evidence，不是 final production storage architecture。

**Validation**

- targeted pytest：6 passed；full pytest：27 passed；Ruff：PASS；
- Golden Raw smoke：5,849 bytes 保存前后完全一致，SHA-256 均为 `cf891ed583769242c71f6ddb5097f7e767230b5618144acd2dce920eef02f9f6`；
- 新 Store instance 可 load Run / Acquisition Unit / Snapshot 并定位 Raw；已有 Reader + Amazon Adapter 可从保存的 snapshot 重读 10 个 occurrences；
- request context 中已知 secret keys 被递归移除，测试 metadata 不含 secret sentinel。

**Raw Integrity / Cleaning Check**

- Raw modified: NO；Reserialized: NO；Normalized: NO；Cleaned: NO；Fields dropped: NO；
- Store 当前接收 `bytes`，不理解 provider 或 JSON schema；Golden Raw 未修改，runtime smoke 使用自动清理的临时目录。

**Findings / Deviations**

- Findings：filesystem-visible bytes store 足以验证 Phase 1A 资产语义；无 `docs/00–03` baseline conflict；
- Deviations：NONE。

**Open items / Next**

- Live API integration、真实 HTTP status/response metadata、provider-specific request construction 属于 Phase 1B；
- SUCCESS / EMPTY / FAILED / PARTIAL hardening、list/reopen breadth、failure isolation 与 retry decision 属于 Phase 1C；
- final filesystem layout、DB、orchestration、provider router、background job 与 Web 继续 OPEN；
- Next：等待用户明确授权 **Phase 1B — One Real Live Broad Capability Integration**。

### Phase 1B Execution Result

**Status: DONE — 2026-08-31**

**Files / executable contracts**

- `src/amazon_keyword_discovery/ingestion/amazon_autocomplete_acquisition.py`：credential-free request description、`US → amazon.com` provisional mapping、标准库 HTTP fetch 与 Run-owned Raw-first orchestration；
- `tests/test_amazon_autocomplete_acquisition.py`：request construction、market boundary、credential sanitization、exact response persistence/reopen、provider error propagation 与 credential-safe HTTP error。

**Live Evidence**

- Input：Product Seed `Portable Carpet Cleaner`；Research Run market `US`；provider domain `amazon.com`；
- Run ID：`5241c5db-dd76-49ee-9baa-bb6ebbe539be`；Acquisition Unit ID：`e2f6324a-da35-4578-a8e7-a0e162ef8210`；HTTP status：`200`；
- Raw path：`data/runs/5241c5db-dd76-49ee-9baa-bb6ebbe539be/acquisitions/e2f6324a-da35-4578-a8e7-a0e162ef8210/snapshots/d58a0afd-3638-475a-8ced-29a077c754fd/response.body`；该 runtime root 已被 Git ignore；
- Original response body：8,188 bytes；SHA-256：`16c63c439f1d5b3ca09d1c50f192457a42a4e285eb98a16f01f2e6dc30a57d59`；
- acquisition execution context 关闭并以新 Store instance reopen 后，Reader + existing Adapter 成功解析 11 个 occurrences；前三条表达为 `Portable carpet cleaner by price`、`portable carpet cleaner`、`portable carpet cleaner machine`；所有 occurrence provenance 指向保存的 snapshot；
- Run 目录扫描确认 credential 未持久化；未输出或提交 credential-bearing URL。

**Validation**

- targeted pytest：5 passed；full pytest：32 passed；Ruff：PASS；`git diff --check`：PASS；
- ordinary pytest 全部离线执行；真实 API 只在本次独立 live validation 调用一次。

**Raw Integrity / Cleaning Check**

- Raw modified: NO；Reserialized: NO；Normalized: NO；Cleaned: NO；Fields dropped: NO；
- HTTP response body 先以原始 bytes 保存，再由 reopened snapshot 进入 Reader / Adapter；未把 parsed/re-serialized JSON 冒充 Raw。

**Findings / Deviations**

- Findings：Live response 返回 11 个 occurrences，而 Golden Raw 为 10 个，证明运行链路不能依赖固定 suggestion 数量；当前 market mapping 仅验证 `US → amazon.com`，不能推广为全球 market mapping；
- Findings：Phase 1B 能返回并报告真实 HTTP status，但 durable Acquisition Unit lifecycle 仍保持 Phase 1A 的 `CREATED` 基础语义；SUCCESS / EMPTY / FAILED / PARTIAL、failure isolation、list/reopen breadth 与 retry decision 继续属于 Phase 1C；
- Deviations：NONE；未修改 `docs/00–03`，无 baseline conflict。

**Open items / Next**

- final filesystem layout、DB、orchestration、provider router、background job 与 Web 继续 OPEN；
- Next：STOP；等待用户明确授权 **Phase 1C — Acquisition Runtime Hardening**。

### Phase 1C Execution Result

**Status: DONE — PASS — 2026-08-31**

**Files / executable contracts**

- `src/amazon_keyword_discovery/ingestion/research_run_store.py`：一次性 terminal outcome persistence、sanitized failure context、Acquisition Unit / Raw Snapshot listing 与基于当前 units 的 COMPLETE / PARTIAL coverage 推导；
- `src/amazon_keyword_discovery/ingestion/amazon_autocomplete_acquisition.py`：Raw-first 保存后通过 Reader / Adapter 区分 SUCCESS 与 EMPTY；异常持久化为 FAILED 后原异常继续传播；
- `tests/test_acquisition_runtime.py`：SUCCESS + FAILED isolation、合法 EMPTY、PARTIAL、terminal immutability、secret-safe failure record；
- `tests/test_amazon_autocomplete_acquisition.py`：补充 future live path 的 durable outcome assertions。

**Deterministic Runtime Validation**

- SUCCESS unit 与 FAILED unit 可同属一个 Run；成功 Raw 保留，失败 unit 无伪造 Raw，derived Source Coverage 为 PARTIAL；
- 合法 `suggestions=[]` response 先保存原始 body，再持久化为 EMPTY / `record_count=0`，不记为 FAILED；
- PARTIAL 可作为独立 terminal outcome 保存；terminal outcome 不可被第二次静默覆盖；
- 新 Store instance 可 load Run、list Acquisition Units、list Raw Snapshots、读取 status 并定位 Raw；
- failure context 中 secret-like keys 被移除；FAILED 不转换为空 tuple、空 Raw 或空对象。

**Phase 1B Saved Snapshot Reprocessing**

- 未调用 API，重开 Run `5241c5db-dd76-49ee-9baa-bb6ebbe539be`；list 得到 1 个 unit、1 个 snapshot；
- 8,188 bytes 与 SHA-256 `16c63c439f1d5b3ca09d1c50f192457a42a4e285eb98a16f01f2e6dc30a57d59` 保持一致；Reader + Amazon Adapter 重新得到 11 个 occurrences；
- 该 Phase 1B historical unit 仍保留当时写入的 `CREATED`，未进行无痕 migration；Phase 1C 后的新 acquisition 才写入 terminal outcome。

**Validation**

- targeted pytest：15 passed；full pytest：36 passed；Ruff：PASS；`git diff --check`：PASS；
- Phase 1C 未调用 API；ordinary pytest 全部离线执行。

**Raw Integrity / Cleaning Check**

- Raw modified: NO；Reserialized: NO；Normalized: NO；Cleaned: NO；Fields dropped: NO；
- Phase 1B saved Raw 与 Golden Raw 均未修改；Phase 1C tests 仅使用 `tmp_path`。

**Findings / Deviations / Open Items**

- Findings：旧 Phase 1B metadata 缺少 Phase 1C terminal outcome 是可见历史差异；loader 维持向后可读，不篡改旧执行事实；
- Deviations：NONE；未修改 `docs/00–03`，无 baseline conflict；
- Retry policy NOT YET DESIGNED；final state machine、storage、DB、background job、provider router 与 Web 继续 OPEN，均不阻塞 Phase 1 acceptance。

### Phase 1 Final Assessment

**PASS**

Phase 1A / 1B / 1C 已共同证明：Run 可由 Product Seed + Market 创建；真实 live capability 与 Raw 可归属 Run；snapshot 不覆盖且可定位；failure 与 empty 可区分；单 unit failure 可隔离；Run 可 reopen；Raw 可无 API reprocess；runtime Raw 被 Git ignore；secret 不进入 persistence；行为有 deterministic tests；至少一个真实 Broad capability 已验证。

**Next：Phase 2 — Multi-source Evidence Engineering；NOT STARTED。**

## 8. Phase 2 Capability Coverage

### Phase 2A Execution Result

**Status: DONE — 2026-08-31**

**Goal / executable contracts**

Amazon Autocomplete source occurrences 已首次确定性映射为 system-owned Common Evidence，并以 run-owned immutable Evidence batch 保存：

```text
Research Run
→ Acquisition Unit
→ Raw Snapshot
→ AmazonAutocompleteSuggestionOccurrence
→ CommonEvidence
→ persisted Evidence batch
```

**Common Evidence V0 — PHASE 2A HISTORICAL CONTRACT**

该 10-field 合同记录 Phase 2A 当时的真实执行状态；Current contract 已在后续 Review Gate A 演进为 V0.1，见本节后文。

| Field | V0 semantics |
| --- | --- |
| `run_id` | Research Run lineage |
| `acquisition_unit_id` | acquisition logical unit lineage |
| `snapshot_id` | immutable Raw Snapshot lineage |
| `platform` | shared platform name；当前 mapper 为 `AMAZON` |
| `capability` | acquisition capability；当前 mapper 为 `AMAZON_AUTOCOMPLETE` |
| `evidence_type` | shared evidence fact type；当前为 `SEARCH_SUGGESTION` |
| `original_text` | Provider 原始业务表达，不 normalization |
| `query_context` | 可选触发 query；Amazon mapping 提供真实 query，未来无直接 query 的 source 可为 `None` |
| `raw_reference` | 可定位 Raw snapshot reference |
| `source_path` | Raw 内具体 occurrence locator |

Common Evidence V0 没有独立 `evidence_id`；当前 occurrence locator 为 `snapshot_id + source_path`。Persistence 只生成 provisional `batch_id`，不把 text 当 identity，也不宣称 semantic identity。

**Amazon mapping / source-specific boundary**

- `original_text → original_text`；`query → query_context`；`value_path → source_path`；run/acquisition/snapshot IDs 来自 Phase 1 persisted facts；
- fixed shared semantics：`AMAZON` / `AMAZON_AUTOCOMPLETE` / `SEARCH_SUGGESTION`；
- `amazon_domain`、`suggestion_type`、provider engine、thumbnail 与 Amazon/SerpApi links 不进入 Common Evidence；它们继续保留在 Raw 和 source occurrence；
- duplicate text 不 dedup；不同 `source_path` 继续形成不同 Evidence occurrences；
- 未进入 Eligibility、Atomic Expression、Normalization、Semantic Relation 或五类 Concept。

**PROVISIONAL FILESYSTEM EVIDENCE PERSISTENCE**

- physical strategy：`<runtime_root>/<run_id>/evidence/batches/<batch_id>/batch.json`；与 `<run_id>/acquisitions/.../response.body` Raw subtree 分离；
- Common Evidence 是允许由系统序列化的 derived asset；每次 save 产生新 batch identity，existing batch 不覆盖；close/reopen 后可读取；
- 该布局不是 final DB / Object Storage / analysis revision design；`data/runs/` 已被 Git ignore，无需修改 `.gitignore`。

**Offline real snapshot evidence**

- 使用本机 Phase 1B Run `5241c5db-dd76-49ee-9baa-bb6ebbe539be`，Acquisition Unit `e2f6324a-da35-4578-a8e7-a0e162ef8210`，Snapshot `d58a0afd-3638-475a-8ced-29a077c754fd`；
- Reader / Adapter 得到 11 个 occurrences；mapper 得到 11 个 Common Evidence；persist/reopen 后仍为 11；
- Evidence batch：`5241c5db-dd76-49ee-9baa-bb6ebbe539be/evidence/batches/044b2768-7d42-4909-9749-72cf8f228372/batch.json`；
- 前三条为 `Portable carpet cleaner by price`、`portable carpet cleaner`、`portable carpet cleaner machine`，分别定位 `$.suggestions[0].value`、`$.suggestions[1].value`、`$.suggestions[2].value`；
- lineage 可从 Evidence 回到 Run、Acquisition Unit、Snapshot、Raw reference 和具体 source path。

**Validation / Raw Integrity**

- targeted pytest：12 passed；full pytest：48 passed；Ruff：PASS；`git diff --check`：PASS；
- Raw modified: NO；Raw reserialized: NO；Normalized: NO；Cleaned: NO；Raw fields dropped: NO；
- Phase 2A 未调用 API；tests 全部离线 deterministic，Evidence tests 使用 `tmp_path`。

**Findings / Deviations / Open items**

- Findings：`query_context` 不能成为所有 Evidence 永远 required 的假设，因此 V0 明确允许 `None`；
- Findings：`snapshot_id + source_path` 足以保留当前 Raw occurrence identity，无需现在增加 record-level evidence ID；
- Findings：Common Evidence V0 未包含 Amazon-only 字段，但其可用性仍只被一个 capability 验证；Phase 2B 必须用更多真实 capability 修正 shared contract；
- Deviations：NONE；未修改 Phase 1 code、`docs/00–03` 或 Raw，无 baseline conflict；
- Open：final shared schema、evidence identity、batch revision/index、DB/Object Storage、cross-source missingness/quality 均未冻结。

**Next：Phase 2B — remaining Broad capability adapters + cross-source Common Evidence validation；NOT STARTED。**

### Phase 2B-0 Broad Raw Reality Matrix

**Status: DONE — PASS_WITH_GAPS — 2026-08-31**

- 严格只读审计 10 个 V0.1 Broad Golden Raw；全部文件存在、JSON 有效且顶层为 object；未修改 Raw、代码或文档内容；
- Amazon / Google SerpApi Raw 直接携带 query/request context；TT-15、TT-17、YT-10、IG-12 当前 Raw 不直接携带触发 query/market，必须依靠 Acquisition provenance；
- Google Search、Amazon Search、YouTube、Instagram 证明一份 Raw 可以产生多种 source occurrence / Evidence Type；
- ASIN、TikTok `aweme_id`、YouTube content ID、Instagram Reel/comment ID 逼出 shared native identity review；
- Google Trends Timeseries 是 numeric temporal observation，不自然适配 text-centric `original_text`；
- 只有 Google Autocomplete 与 TikTok TT-15 可高置信度作为 Search Suggestion Family 先行施工；其余能力保留对应 review gate；
- 本轮没有实现 adapter，没有调用 API，没有修改 Common Evidence。

### Phase 2B-1 Search Suggestion Family Execution Result

**Status: DONE — PASS — 2026-08-31**

**Goal / executable contracts**

```text
Google / TikTok Product Seed
→ capability-specific live acquisition
→ immutable Raw Snapshot
→ close / reopen
→ source-specific suggestion occurrence
→ CommonEvidence / SEARCH_SUGGESTION
→ immutable Evidence batch
```

- `google_autocomplete_adapter.py` 保留 suggestion text、type、relevance、query、`gl`、`hl`、occurrence index、value path 与 Raw reference；不 normalization / strip / dedup；
- `tiktok_search_suggestions_adapter.py` 只从 TT-15 Raw 保留 text、language、position、score、occurrence index、text path 与 Raw reference；不从 suggestion、文件名或返回内容反推 query/market；
- Google mapper 固定 `GOOGLE / GOOGLE_AUTOCOMPLETE / SEARCH_SUGGESTION`；TikTok mapper 固定 `TIKTOK / TIKTOK_SEARCH_SUGGESTIONS / SEARCH_SUGGESTION`；
- TT-15 `query_context` 只读取 persisted Acquisition Unit `request_context.query`；缺少或为空时 mapper 明确失败；
- 两个 live acquisition 均先保存原始 HTTP bytes，再以新 Store instance reopen Raw，执行 Reader / Adapter / mapper / Evidence persistence；没有 generic provider router。

**Capability result**

| Capability | Adapter | Common Evidence | Offline Golden | Live |
| --- | --- | --- | --- | --- |
| Amazon Autocomplete | DONE | `SEARCH_SUGGESTION` | PASS — 10 Golden occurrences；Phase 2A persisted snapshot validation 11 records | PASS — Phase 1B |
| Google Autocomplete | DONE | `SEARCH_SUGGESTION` | PASS — 15 occurrences / 15 Evidence / persist-reopen | PASS — HTTP 200 / 15 Evidence |
| TikTok TT-15 | DONE | `SEARCH_SUGGESTION` | PASS — 10 occurrences / 10 Evidence / persist-reopen | PASS — HTTP 200 / 10 Evidence |

**Offline Golden validation**

- Google Golden：15 occurrences / 15 Evidence；前三条为 `steam cleaner rental`、`steam cleaner handheld`、`steam cleaner for cars`；source paths 为 `$.suggestions[0..2].value`；
- TT-15 Golden：10 occurrences / 10 Evidence；前三条为 `steam cleaner for car`、`steam cleaner`、`steam cleaners for everything`；source paths 为 `$.suggestions[0..2].text`；
- 两类 Evidence batch 均可 close/reopen，platform、capability、lineage、original text 与 duplicate occurrence semantics 保持不变；Golden Raw bytes 未改写或重序列化。

**Live validation**

- Product Seed / Research Market：`Portable Carpet Cleaner` / `US`；Run `822e318c-5f07-46bf-a6cc-583505f58910`；
- Google：Acquisition Unit `7091ff49-ca39-4c93-8075-efd6540fd2f7`，Snapshot `57dd6b97-5b9f-4398-bc10-3f056f8beacb`，HTTP 200，4,783 bytes，SHA-256 `06eeed70faf1d52f0cbac228c788ebba67559ca8ad7f4d9239f02516abc688a7`，15 occurrences / Evidence；前三条为 `portable carpet cleaner for cars`、`portable carpet cleaner rental`、`portable carpet cleaner machine`；
- TikTok：Acquisition Unit `4afd4418-75ab-4981-a2a3-089b5457b5c4`，Snapshot `9edc01f7-8f4f-4870-ada0-891e2fccddd0`，HTTP 200，1,005 bytes，SHA-256 `29f7154fb9e5befae37e9060966ca747144808e3f43258edfb8b2137fa599d34`，10 occurrences / Evidence；前三条为 `Portable Carpet Cleaner`、`portable carpet cleaner simplus`、`portable carpet cleaner temu`；
- Google request 使用已验证的 `gl=us` / `hl=en` localization；TT-15 没有发送 `region`，Run `US` 只保存为 `research_market`，不宣称 Provider 保证 US market。

**Cross-source Common Evidence / V0 stress result**

- Amazon + Google + TikTok 均可自然使用 system-owned `SEARCH_SUGGESTION`；shared downstream 只依赖 Common Evidence，不访问 Amazon domain、Google relevance 或 TikTok score/position；
- Common Evidence V0 change：**NONE**；本轮没有加入 `source_entity_id`、`resource_type`、metric payload 或 parent relation；
- `query_context` optional 设计被 TT-15 现实进一步支持：query 不是 TT-15 Raw occurrence 的固有字段；在本轮 product-seeded acquisition 中，它由 request provenance 补齐，而不是从 Raw 编造；
- Google relevance、TikTok score/position/language 均保持 source-specific，没有错误提升为 shared demand semantics。

**Validation / Raw integrity**

- targeted pytest：35 passed；full pytest：83 passed；Ruff：PASS；`git diff --check`：PASS；ordinary pytest 完全离线；
- live 每个 capability 仅调用一次；runtime Raw / Evidence 写入 Git-ignored `data/runs/`；credential 未进入 request context、Raw metadata、Evidence、日志或文档；
- Raw modified: NO；Reserialized: NO；Normalized: NO；Cleaned: NO；Fields dropped: NO。

**Findings / Deviations / Open items**

- Findings：TT-15 live 首条 suggestion 保留 Provider 原始大小写，证明 no-normalization boundary 实际生效；
- Findings：Research Market 与 Provider market control 必须独立表达；TT-15 当前没有可靠 provider region control；
- Findings：相同 `SEARCH_SUGGESTION` shared semantics 不要求 provider-specific rank/score 字段进入 Common Evidence；
- Deviations：NONE；Common Evidence V0、Phase 1 runtime、`docs/00–04`、README 与 Golden Raw 均未修改；
- Open：`source_entity_id`、`resource_type`、native entity vs occurrence identity 进入 Review Gate A；本轮不进入 Phase 2B-2。

**Next：Review Gate A；NOT STARTED。**

### Review Gate A — Common Evidence V0.1 Contract Update

**Status: DONE — PASS — 2026-08-31**

**Accepted decisions**

| Decision | V0.1 contract |
| --- | --- |
| `source_entity_id` | Optional external platform/source native entity ID；没有 native ID 的 suggestion 明确为 `None` / serialized `null` |
| `source_resource_type` | Required non-empty string describing the source object；当前 Search Suggestion Family 统一为 `SUGGESTION` |
| Native Entity Identity | `platform + source_entity_id` |
| Snapshot Occurrence Identity | `snapshot_id + source_path` |

`source_resource_type` 与 `evidence_type` 保持分离：当前 suggestion 为 `source_resource_type=SUGGESTION`、`evidence_type=SEARCH_SUGGESTION`。平台差异继续由 `platform` 与 `capability` 表达，不建立 Amazon/Google/TikTok-specific suggestion type。

**Common Evidence V0.1 fields**

```text
run_id
acquisition_unit_id
snapshot_id
platform
capability
source_resource_type
source_entity_id
evidence_type
original_text
query_context
raw_reference
source_path
```

**Two identity layers**

- 同一 `platform + source_entity_id` 可以在不同 `snapshot_id + source_path` 中出现；模型保留为多个 Evidence occurrences，不自动合并；
- `original_text`、hash、source path 与 snapshot ID 均不会伪装成 native entity ID；
- 本轮没有 semantic dedup、cross-run merge、global entity ID 或 entity registry。

**Search Suggestion Family compatibility**

- Amazon Autocomplete、Google Autocomplete、TikTok TT-15 mapper 均输出 `source_resource_type=SUGGESTION`、`source_entity_id=None`、`evidence_type=SEARCH_SUGGESTION`；
- 原 platform、capability、original text、query context、Raw lineage 与 duplicate occurrence 行为保持；
- Evidence persistence / reopen 与 Phase 1 lineage 未被破坏。

**Persistence compatibility**

- 新 Evidence batch 写入轻量 `common_evidence_version=0.1`；suggestion 的 `source_entity_id` 明确序列化为 JSON `null`；
- loader 遇到没有 version 且同时缺少两个 V0.1 identity fields 的历史 `SEARCH_SUGGESTION` batch 时，只在内存中补为 `SUGGESTION + None`，并把 batch 标识为 `0-legacy-compatible`；
- legacy compatibility 明确限制在当前已知 V0 `SEARCH_SUGGESTION` artifact；未知 legacy evidence type 或 partial V0.1 fields 明确失败，不猜测；
- 没有迁移、重写或偷写历史 artifact。实际 Phase 2A 11-record batch 与 Phase 2B-1 Google/TikTok 15/10-record batches 均成功读取，读取前后 SHA-256 不变。

**Validation / Findings / Deviations**

- targeted pytest：30 passed；full pytest：87 passed；Ruff：PASS；`git diff --check`：PASS；ordinary pytest 完全离线；
- Findings：现有 V0 runtime batch 没有 schema/version 字段，因此为满足“legacy missing”与“new explicit None”可区分，只增加一个 batch-level lightweight version marker，没有建立 migration/version framework；
- Findings：`source_resource_type` 在 model boundary 验证为 required non-empty string；optional `source_entity_id` 只接受 `None` 或 non-empty string；
- Deviations：NONE；未修改 `docs/00–04`、Phase 1 runtime、Raw 或历史 Evidence artifact；未调用 API；
- 未引入 global entity ID、semantic dedup、metric model、parent relation、published time、creator identity、DB 或 Web。

**Next：Phase 2B-2 — Discovery / Content Family；NOT STARTED。**

`Current Status` 表示 `docs/02` 中 acquisition capability 的当前验证状态；`Adapter Status` 表示当前 production code reality。两者不能互相替代：API capability 已 VERIFIED，不代表 Adapter 已实现。

| Capability | Role | Current Status | Adapter Status | Known Caveat |
| --- | --- | --- | --- | --- |
| Amazon Search | Product Seed-driven 商品与相关表达发现 | VERIFIED | NOT IMPLEMENTED | 不证明结果全集、稳定排名或绝对需求量 |
| Amazon Autocomplete | Product Seed-driven 搜索建议 | VERIFIED | **ADAPTER + COMMON EVIDENCE + LIVE IMPLEMENTED** | Golden Raw 有 10 个 suggestion occurrences；Phase 1B live 已验证 |
| Google Search | 搜索、questions、商品卡与跨 Web 表达 | VERIFIED | NOT IMPLEMENTED | questions 必须避免在 Adapter / extraction 中遗漏；不证明完整市场覆盖 |
| Google Autocomplete | 搜索建议表达 | VERIFIED | **ADAPTER + COMMON EVIDENCE + LIVE IMPLEMENTED** | relevance 保持 source-specific；不证明结果全集、稳定排序或绝对需求量 |
| Google Trends Related Queries | Product Seed 相关 Top / Rising queries | VERIFIED | NOT IMPLEMENTED | 提供相对趋势上下文，不等于绝对市场需求 |
| Google Trends Timeseries | Product Seed 相对趋势时间序列 | VERIFIED | NOT IMPLEMENTED | 时间序列是相对趋势语义，不能被当作不同尺度 metric 直接混加 |
| TikTok TT-15 | Search Suggestions / 平台搜索建议 | VERIFIED | **ADAPTER + COMMON EVIDENCE + LIVE IMPLEMENTED** | Raw 不含 query；query 来自 acquisition provenance；无可靠 provider market control；score/position 不进入 Common demand semantics |
| TikTok TT-17 | Search by Keyword / 内容发现 | VERIFIED | NOT IMPLEMENTED | Discovery continuation / page 2 仍是 backlog；不证明完整平台覆盖 |
| YouTube YT-10 | Product Seed-driven 视频 / Shorts 发现 | VERIFIED | NOT IMPLEMENTED | Discovery continuation / page 2 仍是 backlog；不证明完整平台覆盖 |
| Instagram IG-12 | Search Reels / captions / embedded comments | **PARTIAL** | NOT IMPLEMENTED | US market/region 控制未确认；Google-indexed，不代表完整 native search；views 字段差异仍待处理 |

Phase 2 完成度按 capability coverage、shared Evidence contract 和 cross-source validation 衡量，不按 Raw 文件数量或 parser 文件数量衡量。

## 9. Golden Dataset Role

> **28 Raw = Golden Validation Universe，不是 28 个 production parser tasks。**

| Golden role | Count | Execution meaning |
| --- | ---: | --- |
| `BROAD_REQUIRED` | 10 | 当前 V0.1 Broad 主链优先验证资产 |
| `ENRICHMENT_OR_HISTORICAL` | 17 | 后续按业务增益接入，不因 Raw 已存在就强制进入当前主链 |
| `OUT_OF_CURRENT_PROFILE` | 1 | 验证或上下文资产；不强制进入主链 |
| **Total** | **28** | Steam Cleaner Golden Validation Universe |

Golden Dataset 用于：

- adapter regression；
- provenance / lineage；
- missingness / data quality；
- identity / occurrence / dedup 边界；
- cross-source contract validation；
- downstream expression / concept validation；
- 后续 analysis revision 回归比较。

Golden Raw 不是正式工具的固定输入，不是完整市场或 schema 永久保证，也不冻结 production persistence architecture。实现单位由 capability/schema 决定，而不是由 28 份文件逐一决定。

## 10. Execution Ledger

| Date | Phase | Event | Validation / Result | Deviation / Learning | Next |
| --- | --- | --- | --- | --- | --- |
| 2026-08-30 | Phase 0 | Documentation Re-baseline completed | Checkpoint `cfaab8b206aaf9bdae5437d5b3bedd1b3a12400f`；`docs/00–04` 形成当前 authority / guide 基线 | NONE | Current Code Reality Audit |
| 2026-08-31 | Phase 0 | Current Code Reality Audit completed | 确认真实 executable 起点，未把旧设计或 Raw 文件存在误认为实现 | NONE | Establish first ingestion boundaries |
| 2026-08-31 | Phase 0 | Deterministic Raw Reader implemented | Commit `0bb1770`；4 reader tests included；本轮 full suite 复验包含这些 tests | Reader boundary 成为正式代码，不是一次性 Demo | Implement first capability adapter |
| 2026-08-31 | Phase 0 / Phase 2 seed | Amazon Autocomplete Source Adapter implemented | Commit `fa72c96`；本轮复验：16 targeted pytest PASS、21 full pytest PASS、Ruff PASS；Golden Raw 解析对象为 10 suggestion occurrences | Source Adapter boundary 已验证；Common Evidence mapping 仍未实现 | Preserve as Phase 2 seed module |
| 2026-08-31 | Roadmap | Execution route changed | 从 “Amazon walking skeleton first” 调整为 “Data foundation → Multi-source Evidence → Evidence → Concept → Productization” | 主要 Broad API/capability 已基本确认；工程目标是可重复、多源、可换 Product Seed/Market 的研究系统，不是单源教学 Demo | Enter Phase 1 |
| 2026-08-31 | Phase 1 | Phase 1 execution entry established | Current NEXT 已改为 Research Run + Raw Asset Foundation；尚未实现 | Research Run persistence 和 Live acquisition 均保持 NOT IMPLEMENTED | Design and implement Phase 1 foundation |
| 2026-08-31 | Phase 1A | Research Run + Raw Snapshot Foundation implemented | Provisional filesystem store；6 targeted / 27 full tests PASS；Golden Raw bytes/hash preserved；reopen + Adapter reprocessing verified | NONE；final storage architecture remains OPEN | STOP；await explicit Phase 1B authorization |
| 2026-08-31 | Phase 1B | Amazon Autocomplete live acquisition integrated | `Portable Carpet Cleaner` / `US` live HTTP 200；8,188-byte Raw persisted；reopen + Reader / Adapter produced 11 occurrences；5 targeted / 32 full tests PASS；Ruff PASS | Live count differs from Golden；market mapping only verified for `US → amazon.com`；durable status hardening remains Phase 1C | STOP；await explicit Phase 1C authorization |
| 2026-08-31 | Phase 1C | Acquisition runtime semantics hardened；Phase 1 PASS | SUCCESS / EMPTY / FAILED / PARTIAL、failure isolation、list/reopen、coverage、offline Phase 1B Raw reprocessing；15 targeted / 36 full tests PASS；Ruff PASS | Historical Phase 1B unit remains `CREATED`；retry policy NOT YET DESIGNED；no baseline conflict | STOP；Phase 2 is NEXT but not started |
| 2026-08-31 | Phase 2A | Common Evidence V0 + Amazon Autocomplete mapping implemented | 10-field provisional shared contract；immutable run-owned Evidence batch；Phase 1B snapshot produced and reopened 11 Evidence records；12 targeted / 48 full tests PASS；Ruff PASS | `query_context` optional；no record-level evidence ID；contract validated by one capability only | STOP；Phase 2B is NEXT but not started |
| 2026-08-31 | Phase 2B-0 | Broad Raw Reality Matrix completed | 10 Broad Golden Raw valid；record unit、identity、metrics、pagination、missingness、multi-resource behavior 与 Common V0 fit 已逐项审计；PASS_WITH_GAPS | Timeseries 不适配 text-only contract；native identity / multi-resource / metric semantics 需要后续 gates | Phase 2B-1 Search Suggestion Family |
| 2026-08-31 | Phase 2B-1 | Cross-source Search Suggestion ingestion implemented | Google Autocomplete + TT-15 Adapter / Mapper / Raw-first live / Evidence persistence；35 targeted / 83 full tests PASS；Ruff PASS；两次 live HTTP 200 | Common Evidence V0 无需修改；TT-15 query 来自 acquisition provenance；Research Market 不等于 Provider market control | STOP；Review Gate A is NEXT |
| 2026-08-31 | Review Gate A | Common Evidence V0 evolved to V0.1 | Optional `source_entity_id` + required `source_resource_type`；native entity vs snapshot occurrence identity separated；30 targeted / 87 full tests PASS；Ruff PASS | Lightweight batch version distinguishes V0.1 from legacy-compatible V0；three historical batches read without rewrite | STOP；Phase 2B-2 is NEXT |

## 11. Deviation / Roadmap Change Record

### RC-001 — Replace Amazon-first Walking Skeleton with Data-foundation-first Route

| Field | Record |
| --- | --- |
| Date | 2026-08-31 |
| Trigger | Q3 已基本确认 V0.1 主要 Broad API/capability；Raw Reader 和 Amazon Autocomplete Source Adapter 已完成边界学习与验证 |
| Planned | 先沿 Amazon Autocomplete 单源完成 Raw → Common Evidence → Concept Table，再用 Google 与其他 source 扩展和攻击 shared contract |
| Actual | 当前更需要先形成可重复 Research Run、Raw asset persistence、多源 adapter coverage 与 Common Evidence，再统一进入 Evidence → Concept |
| Reason | 正式工具必须能更换 Product Seed / Market，重复采集、保存、解析和分析；继续把 Amazon 单源作为端到端教学 Demo 会推迟真正的数据资产底座与多源现实验证 |
| Impact | 旧 P2/P3/P4 线性顺序被替换；Research Run / Raw Asset Foundation 提前为 Phase 1；Amazon Adapter 保留为 Phase 2 seed module；Common Evidence 延后到多源 Evidence Engineering 中系统性建立 |
| Decision | 采用 Phase 0–4 路线：Re-baseline & Code Reality → Data Acquisition & Raw Asset Foundation → Multi-source Evidence Engineering → Evidence → Business Knowledge → Productization |
| Authority impact | Execution route only；不修改、不重新解释 `docs/00–03` authority |
| Next | Phase 1 design/implementation entry — Research Run + Raw Asset Foundation |

该变化是显式 Roadmap Change，不是对旧表的静默改写。旧 `05` 只保留历史价值，不继续约束当前 P2/P3/P4 顺序。

## 12. Execution Record Contract

后续每个执行单元开始前应写清 Input、Planned Work、Not In Scope 和 Acceptance Criteria；执行后必须补充实际结果、发现、偏差、决策和下一步。

```markdown
## <Execution Unit>

### Status
NEXT / CURRENT / DONE / PARTIAL / BLOCKED

### Goal
<要建立或验证的边界>

### Input
<真实输入、版本、路径或前置合同>

### Planned Work
- <planned item>

### Not In Scope
- <explicit exclusion>

### Acceptance Criteria
1. <deterministic, inspectable criterion>

### Execution Result
<NOT YET EXECUTED，或真实产物、命令和测试结果摘要>

### Findings
- <真实观察，包括 unexpected data shape>

### Deviations
- <NONE，或 planned vs actual、reason、impact>

### Decisions / Learning
- <evidence-backed decision；注明是否需要 baseline review>

### Next
<明确下一动作、owner/blocker（如适用）>
```

## 13. Change Discipline

1. 本文是 living execution ledger，可以频繁更新路线、进度、结果、偏差与 next action。
2. `docs/00–03` 冲突时以 `docs/00–03` 为准；如果执行结果可能推翻 baseline，先在本文记录 Finding / Deviation，再单独 review baseline change。
3. `docs/04` 继续承担理论和教学职责，不替代 authority，也不以示意冻结实现。
4. PLANNED 不等于 implemented；Raw 存在不等于 capability 已接入；API capability VERIFIED 不等于 Adapter DONE；未运行的测试不得写 PASS。
5. 所有 DONE 必须指向可核验产物或结果；所有 BLOCKED 必须写明 blocker 和解除条件。
6. 物理文件系统、数据库、ORM、Web、job framework 与算法选型，在证据不足时保持 candidate / open，不在 `05` 中偷冻结。
7. 新路线不得静默覆盖历史；必须进入 Execution Ledger 和 Deviation / Roadmap Change Record。

## 14. Current Next Action

> **Phase 2B-2 — Discovery / Content Family；NOT STARTED**

Review Gate A 已完成。Common Evidence V0.1 可以同时表达 native entity identity 与 snapshot occurrence identity；Amazon、Google、TikTok Search Suggestion Family 已全部回归通过。

本轮到 Review Gate A commit 和报告后停止。Phase 2B-2 尚未开始；Google Trends、Semantic、Concept、Web、DB 均未进入实现。
