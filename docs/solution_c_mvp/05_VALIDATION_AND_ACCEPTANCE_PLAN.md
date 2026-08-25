# Solution C MVP - Validation and Acceptance Plan V0.1

> **Status:** C5 REVIEWED / CURRENT AUTHORITATIVE BASELINE
>
> **Authority:** Solution C validation sequence, evidence to collect, hard PASS Gates, and V0.1 business acceptance
>
> **Upstream authorities:** 01_BUSINESS_AND_PRODUCT_BASELINE.md through 04_WEB_OPERATOR_WORKBENCH_SPEC.md
>
> **Golden Seed:** Steam Cleaner / US

---

## 1. Purpose and Acceptance Boundary

This document defines how Solution C is proven:

- useful to target operators;
- repeatable beyond one prepared dataset;
- end-to-end from Web input through Broad Acquisition and processing;
- transparent about partial evidence;
- explainable from Concept back to Raw;
- human-correctable;
- recoverable through saved Research History;
- independent of Deep Research and Ecommerce AI OS.

Successful code execution or passing engineering tests alone is not V0.1 acceptance. V0.1 acceptance requires all hard PASS Gates in Section 11, including target-operator business acceptance.

This plan does not define software architecture, implementation tasks, D1-D6 algorithms, a technical test framework, or deployment.

## 2. Validation Principles

1. **Business baseline before automation.** Human-reviewed Golden meaning is established before comparing machine output.
2. **One known seed plus one genuinely new seed.** Steam Cleaner establishes quality; a different product proves generalization.
3. **Acquisition and processing are tested separately, then together.** Existing Raw is valid for WS1 but cannot prove product repeatability.
4. **No hard-coded success.** New-product Raw and Concepts must arise from the Run.
5. **Traceability is tested as a chain.** A label without evidence is not accepted.
6. **Partial evidence is an expected state.** It must be validated explicitly.
7. **Operator actions are observed.** Review effort and correction patterns are product evidence.
8. **No invented thresholds.** V0.1 records baseline measures before setting numeric acceptance targets.
9. **History is part of the product.** A result that cannot be reopened is not repeatable/recoverable.
10. **Scope boundaries are PASS conditions.** Deep, Yingdao, universal scoring, and Ecommerce AI OS are not hidden dependencies.

## 3. Validation Sequence

~~~mermaid
flowchart LR
    R0["Round 0<br/>Golden Business Baseline"]
    W1["WS1<br/>Existing Raw -> D1-D6 -> Web"]
    W2["WS2<br/>Steam Cleaner Web E2E"]
    W3["WS3<br/>New Product Generalization"]
    W4["WS4<br/>Target Operator Self-service"]
    A["V0.1 Acceptance"]

    R0 --> W1 --> W2 --> W3 --> W4 --> A
~~~

The walking slices are cumulative evidence. A later slice does not erase an unresolved failure in an earlier required gate.

## 4. Round 0 - Steam Cleaner Golden Business Baseline

### 4.1 Objective

Create a human-reviewed reference for what useful Steam Cleaner Concepts mean before judging machine-assisted output.

### 4.2 Inputs

Round 0 uses the existing Steam Cleaner evidence and Phase 1 source semantics. It does not require new acquisition.

### 4.3 Golden Concept Map

The Golden Concept Map records:

~~~text
Phrase
-> Candidate Concept
-> Concept Type
+ relation judgment
+ human action
~~~

At minimum, each reference row contains:

| Field | Purpose |
| --- | --- |
| Original Phrase | Preserve actual market wording |
| Evidence Type | Distinguish Query/Product/Content/Voice/Trend context |
| Source | Preserve platform family |
| Candidate Concept | Proposed canonical market direction |
| Relation | SAME_CONCEPT / PARENT_CHILD / RELATED / DISTINCT / UNCERTAIN |
| Concept Type | One of the five V0.1 types |
| Human Action | Approve, rename, change type, reject, or return for review |
| Evidence reference | Preserve trace to the existing Raw observation |

The Golden map should deliberately include:

- clear same-Concept variants;
- parent/child or related expressions that must not be over-merged;
- multi-Concept phrases;
- seed-context-only expressions;
- generic/CTA noise;
- ambiguous type cases;
- examples across all five Concept Types and multiple platform families.

### 4.4 Round 0 PASS

Round 0 passes when Business/Product stakeholders can use the map as the shared reference for:

- expected atomic Concept meaning;
- conservative grouping;
- five-type classification;
- what should be suppressed versus retained;
- what evidence must remain visible.

Round 0 is a Golden Business Baseline, not a hard-coded result fixture for other products and not a claim of complete Steam Cleaner market truth.

## 5. Walking Slice 1 - Existing Steam Cleaner Raw to Web

### 5.1 Flow

~~~text
Existing Steam Cleaner Raw
-> Prepared Evidence
-> D1-D6
-> Candidate Concepts
-> Web Result
-> Human Review
~~~

### 5.2 What WS1 validates

WS1 validates:

- Raw versus Prepared separation;
- evidence class and missingness preservation;
- Evidence Unit identity and counting;
- Source Coverage by platform family;
- D2 Phrase Candidate generation;
- D3 seed-aware suppression;
- D4 conservative Candidate Concept mapping;
- D5 five-type suggestion and Human Review;
- D6 transparent recurrence presentation;
- same-span overlapping/nested n-gram de-duplication at Concept Raw Occurrence;
- Concept-to-Raw traceability;
- Web result, detail, and evidence drill-down;
- KEEP / REJECT / RENAME / CHANGE TYPE;
- preservation of Original Candidate Label and Suggested Type.

### 5.3 What WS1 does not validate

WS1 does not validate Broad Acquisition, new-product generalization, acquisition reliability, or end-to-end operator self-service. Therefore WS1 PASS is not MVP completion.

### 5.4 Required checks

1. Capture Raw integrity/reference before processing.
2. Produce Prepared Evidence without modifying Raw.
3. Select identity-duplicate and same-text/different-entity examples and verify correct Evidence Unit counting.
4. Select one same-span overlapping n-gram example and verify it contributes one Concept Raw occurrence.
5. Compare Steam Cleaner Candidate Concepts to the Golden Concept Map.
6. Open representative Concepts from each type and follow the complete trace.
7. Perform all four required review actions.
8. Reopen the result and verify decisions plus original machine fields remain.
9. Confirm no universal score or source weighting appears.

### 5.5 WS1 PASS

WS1 passes when the Web presents a usable Steam Cleaner result from existing Raw, every sampled Concept trace is valid, D1-D6 invariants hold, all four review actions persist non-destructively, and Raw remains unchanged.

## 6. Walking Slice 2 - Steam Cleaner Web End-to-End

### 6.1 Flow

~~~text
Web input: Steam Cleaner + US
-> new Research Run
-> BROAD_PROFILE_V0_1 Acquisition
-> independent Raw Preservation
-> D1-D6
-> Result Assembly
-> Web Result
~~~

### 6.2 Objective

Prove that the Golden Seed works through the complete product loop without using the existing Steam Cleaner Raw as a substitute for acquisition.

### 6.3 Required checks

- Product Seed + Market are the only required operator inputs.
- One Analyze action creates a new Run.
- Amazon, Google, TikTok, Instagram, and YouTube show platform-family acquisition states.
- The fixed BROAD_PROFILE_V0_1 executes without operator source configuration.
- New Raw is independently associated with this Run.
- Run Phase progresses through the defined lifecycle.
- A valid full-coverage Run becomes RESULT_READY + COMPLETE.
- A controlled family-partial scenario produces at least one `PARTIAL_WITH_DATA` platform family while preserving usable evidence from that family.
- The `PARTIAL_WITH_DATA` evidence enters Processing and can contribute to a valid `RESULT_READY + PARTIAL` result.
- The Web identifies that family as partially available and does not interpret its missing required capability as zero evidence.
- Partial result identifies Available, Partially Available, Empty, and Missing/Failed Sources honestly.
- A no-processable-evidence or no-valid-result scenario becomes FAILED rather than an empty research result.
- Failed Run offers Run Again and remains in history.
- The completed result can be reopened.

### 6.4 WS2 PASS

WS2 passes when Steam Cleaner completes Web end-to-end through new Broad Acquisition and Raw preservation, produces an evidence-backed result, handles required partial/failure behavior, and reopens as the same saved Run.

## 7. Walking Slice 3 - New Product Generalization

### 7.1 Product selection rule

Choose one Product Seed whose market language, use cases, product forms, and likely questions are materially different from Steam Cleaner.

The product must not be a trivial naming variant or adjacent steam-cleaning product selected merely to reuse the Golden map.

### 7.2 Prohibitions

For this Product Seed, developers must not:

- pre-collect or manually prepare Raw before the operator Run;
- hard-code Concepts, labels, mappings, types, or expected phrases;
- copy the Steam Cleaner Golden Concept Map as output;
- bypass BROAD_PROFILE_V0_1;
- manually repair the result during the Run in a way unavailable to an operator.

### 7.3 Flow

~~~text
Web input: New Product Seed + Market
-> new Broad Acquisition
-> new independent Raw
-> D1-D6
-> Web Result
-> evidence inspection
-> Human Review
~~~

### 7.4 What WS3 validates

- new-product acquisition from the minimum input;
- generality of the evidence and processing contracts;
- Seed Context behavior outside Steam Cleaner;
- taxonomy fitness on different market language;
- absence of product-specific hard-coding;
- repeatability across consecutive Runs;
- explainability and partial-evidence behavior on a new corpus.

### 7.5 WS3 PASS

WS3 passes when a materially different Product Seed completes end-to-end with no developer-prepared Raw or hard-coded Concepts and produces a reviewable, traceable Web result useful enough for operator evaluation.

## 8. Walking Slice 4 - Target Operator Self-service

### 8.1 Objective

Validate the actual product with a real target Amazon or Temu operator, not only a developer or document author.

### 8.2 Operator journey

Without developer operation of the Run, the target operator must:

1. open New Research;
2. enter Product Seed + Market;
3. select Analyze;
4. understand Run and source progress;
5. understand complete or partial coverage;
6. inspect Concepts across the five types;
7. open evidence and understand why a Concept appeared;
8. perform KEEP, REJECT, RENAME, and CHANGE TYPE, including at least one Concept review action;
9. invoke COMPLETE REVIEW and observe Human Review = REVIEWED;
10. leave the result;
11. find it in Recent Runs;
12. reopen it with REVIEWED state and Concept decisions preserved;
13. identify a meaningful next business action or explain why the result lacks value.

### 8.3 Allowed assistance

The operator may receive a brief explanation of the product purpose and the five Concept Types. A developer must not click through the workflow, manipulate Raw, repair Concepts, or retrieve the saved result on the operator's behalf.

### 8.4 Required business interview

Record:

- which Concepts were useful;
- which were irrelevant, duplicate, too broad, or too narrow;
- which important Concepts were missing;
- whether evidence was sufficient for trust;
- whether the five types were understandable;
- whether partial coverage was understood;
- what next action the operator took or would take;
- whether the result materially reduced manual research work;
- how much correction felt acceptable;
- whether the operator would use the tool again.

### 8.5 WS4 PASS

WS4 passes only when the operator completes the full self-service and reopen journey, persists `COMPLETE REVIEW -> REVIEWED` with the Concept decisions, and explicitly accepts that the result provides practical business value for a meaningful next step.

## 9. Measures to Record

V0.1 records the following measures but does not set guessed numeric thresholds before baseline observations exist:

| Measure | Definition |
| --- | --- |
| Keep Rate | Kept Concepts / reviewed Concepts |
| Reject Rate | Rejected Concepts / reviewed Concepts |
| Rename Rate | Renamed Concepts / reviewed Concepts |
| Type Correction Rate | Concepts with operator-changed type / reviewed Concepts |
| Missing Concept Count | Important operator-identified Concepts absent from the result |
| Review Time | Time required for the intended Concept review |
| End-to-end Time | Analyze to usable result |
| Source Success Summary | Platform-family outcomes for Amazon/Google/TikTok/Instagram/YouTube |
| Self-service Success | Whether the target operator completed the Run without developer operation |
| Reopen Success | Whether the operator found and reopened the prior result with state preserved |

Also record Product Seed, Market, Run ID, operator role, date, Concept count, review notes, next action, and free-form feedback.

The first baseline should be used to propose later thresholds. A metric is evidence for improvement; it is not a hidden universal product score.

## 10. Cross-contract Validation Matrix

| Contract to prove | Round/slice |
| --- | --- |
| Product Seed + Market, useful Concepts, Human Review, Web, recoverability | WS2-WS4 |
| Broad-only fixed profile and source-family states | WS2-WS3 |
| Run Phase / Source Coverage / Human Review independence | WS2 and WS4 |
| RESULT_READY + PARTIAL | WS2 controlled partial-source scenario |
| PARTIAL_WITH_DATA family semantics and processable evidence retention | WS2 controlled family-partial scenario |
| FAILED only with no processable evidence or no valid result | WS2 failure scenario |
| Previous Run preservation and Run Again | WS2 and WS4 |
| Raw not overwritten by processing | WS1 and WS2 |
| Evidence Unit identity rules | WS1 |
| Platform-family Source Coverage | WS1 and WS2 |
| D1-D6 processing behavior | Round 0 + WS1 + WS3 |
| Candidate versus Accepted Concept | WS1 and WS4 |
| Accepted Concept full trace to Raw | WS1-WS4 sampled Concepts |
| Four required review actions | WS1 and WS4 |
| COMPLETE REVIEW transition and persistence | WS4 |
| New Research journey | WS2-WS4 |
| Watch Run journey | WS2-WS4 |
| Review Concepts journey | WS1 and WS4 |
| Reopen History journey | WS2 and WS4 |
| No Universal Score | Every slice result inspection |
| Deep/Yingdao/OS non-dependency | WS2-WS4 environment/dependency review |

## 11. V0.1 Hard PASS Gates

All gates are required.

| Gate | PASS evidence |
| --- | --- |
| Steam Cleaner Web E2E | Steam Cleaner + US completes Web -> acquisition -> Raw -> D1-D6 -> result |
| New Product no-prepared-Raw E2E | Materially different Product Seed completes with no prebuilt Raw or hard-coded Concepts |
| Operator Self-service | Real target operator completes the Run without developer operation, invokes COMPLETE REVIEW after Concept review activity, and observes REVIEWED after reopening |
| Previous Run Reopen | Earlier result reopens with coverage, Concepts, evidence, and review decisions preserved |
| Concept Evidence Trace | Sampled Accepted Concepts trace Accepted -> Candidate -> Phrase -> Evidence Unit -> Raw |
| KEEP / REJECT / RENAME / TYPE | All four Concept actions save; reject keeps Evidence, rename/type retain machine originals; COMPLETE REVIEW persists the Run-level REVIEWED state |
| Partial Source Display | RESULT_READY + PARTIAL visibly distinguishes available, PARTIAL_WITH_DATA, empty, and failed sources without treating partial Evidence as zero or full success |
| Raw not overwritten | Before/after integrity/reference check confirms processing did not modify Raw |
| No Universal Score | No universal score, source weighting, or misleading demand interpretation exists |
| Deep / OS non-dependency | E2E requires no Deep, Yingdao, Future Track B, or Ecommerce AI OS runtime |
| Target Operator Business Acceptance | Target operator confirms practical value for a meaningful next action |

Any failed hard gate blocks the V0.1 acceptance verdict. A limitation may be recorded without blocking only if it is outside these gates and does not contradict 01-04.

## 12. Product Success Coverage

| Product Success requirement from 01 | Acceptance evidence |
| --- | --- |
| Self-service starting point | WS4 completion |
| Repeatable use | WS2 + WS3 consecutive distinct-product Runs |
| Useful Concept output | Round 0 comparison + target-operator acceptance |
| Reviewable results | WS1/WS4 four actions |
| Explainable results | sampled end-to-end Concept traces |
| Transparent evidence limits | controlled partial-source result |
| Recoverable research | Reopen Success |
| No false certainty | No Universal Score gate |
| Operator-recognized value | WS4 interview and next action |
| Boundary integrity | Deep/OS non-dependency gate |

## 13. Acceptance Verdicts

The final validation record uses one of:

| Verdict | Meaning |
| --- | --- |
| PASS | Every hard gate passed and target operator accepted practical value |
| FAIL | One or more hard gates failed |
| NOT YET EVALUATED | Required walking slices have not all been executed |

There is no PARTIAL PASS for V0.1 hard gates. Individual Runs may have PARTIAL Source Coverage, but the product acceptance verdict remains PASS or FAIL after evaluation.

## 14. Open Validation Questions That Do Not Block Architecture

The following may remain open before Software Architecture if the contracts above are testable:

- the eventual numeric targets for Keep/Reject/Rename/Type Correction rates;
- target End-to-end Time or Review Time SLA;
- which materially different new Product Seed should be used in WS3;
- whether MERGE/SPLIT should be promoted after early operator evidence;
- whether optional CSV/XLSX export adds enough value;
- whether future cross-run comparison is needed.

These are evidence-gathering questions, not permission to change the frozen V0.1 scope.

## 15. Validation Non-goals

This plan does not validate:

- Deep Research value;
- Yingdao acquisition;
- Temu downstream supply/homogeneity analysis;
- Amazon listing or keyword automation;
- Ecommerce AI OS integration;
- production scale, multi-tenancy, or enterprise administration;
- a universal market or opportunity score;
- software-framework superiority.
