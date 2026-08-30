# Solution C MVP - System Capability Design V0.1

> **Status:** C2 REVIEWED / CURRENT AUTHORITATIVE BASELINE
>
> **Authority:** Logical system capabilities and their collaboration for Solution C MVP V0.1
>
> **Upstream authority:** 01_BUSINESS_AND_PRODUCT_BASELINE.md
>
> **Downstream contracts:** 03_DATA_AND_PROCESSING_CONTRACTS.md, 04_WEB_OPERATOR_WORKBENCH_SPEC.md, 05_VALIDATION_AND_ACCEPTANCE_PLAN.md

---

## 1. Purpose and Design Boundary

This document defines the logical capabilities required to complete a repeatable Solution C Research Run. It answers what the system must be able to do, which capability owns each responsibility, and how the capabilities collaborate.

> **SYSTEM DESIGN != SOFTWARE ARCHITECTURE**

The names in this document are logical responsibilities. They are not services, modules, packages, processes, database tables, routes, screens, or deployment units. One later software component may fulfill several capabilities, or one capability may require several components. That decision belongs to the future Software Architecture phase.

This document does not select or design:

- Python package layout or runtime classes;
- database or file schemas;
- HTTP or event APIs;
- Streamlit, React, Vue, FastAPI, or any other framework;
- frontend/backend boundaries;
- queues, workers, retries, deployment, or infrastructure;
- a generic Provider Registry, Acquisition Router, Workflow Engine, or Task Runtime;
- Yingdao, Deep Research, Future Track B, or Ecommerce AI OS integration.

## 2. Logical System Boundary

Solution C V0.1 begins when an operator submits Product Seed + Market through the Web and ends when the resulting Concepts, evidence, coverage, and review decisions can be reopened as a saved result.

~~~mermaid
flowchart LR
    O["Operator"]
    RI["Research Input"]
    RR["Research Run"]
    BA["Broad Acquisition"]
    RP["Raw Preservation"]
    SP["Solution C Processing"]
    RA["Result Assembly"]
    WW["Web Workbench"]
    HR["Human Review"]
    RH["Research History / Saved Result"]

    O --> RI --> RR
    RR --> BA --> RP --> SP --> RA --> WW
    WW --> HR --> RH
    RH --> WW
~~~

The logical capabilities frozen for V0.1 are:

| Capability | Primary responsibility |
| --- | --- |
| Research Input | Accept and validate the minimum business input |
| Research Run | Provide the identity and three-dimensional lifecycle context for one analysis |
| Broad Acquisition | Execute the fixed Broad evidence profile and report source-family outcomes |
| Raw Preservation | Preserve independently acquired Provider Raw without later overwrite |
| Solution C Processing | Transform preserved Raw into traceable Candidate Concepts under D1-D6 |
| Result Assembly | Join Concepts, evidence, source coverage, run context, and reviewable result metadata |
| Web Workbench | Expose start, progress, result, evidence, review, and history interactions |
| Human Review | Preserve operator decisions without erasing the machine proposal or evidence |
| Research History / Saved Result | Retain and reopen prior run results independently |

## 3. Research Input Capability

### 3.1 Responsibility

Research Input accepts:

~~~text
Product Seed + Market
~~~

It must:

- require a non-empty Product Seed;
- require a supported Market value;
- preserve the operator-entered input as the identity context of the new run;
- create a new Research Run for every accepted Analyze action;
- reject unusable input before acquisition begins;
- keep Provider, endpoint, page, model, weights, and Broad/Deep configuration outside the operator input.

### 3.2 Boundary

Research Input does not:

- decide whether the product is a good opportunity;
- normalize the Product Seed into a universal taxonomy;
- reuse or overwrite a prior Research Run merely because Product Seed and Market match;
- accept developer-prepared Raw as the normal new-product workflow;
- expose the fixed Broad source profile as an operator setting.

## 4. Research Run Capability

### 4.1 Meaning and identity

One Analyze action creates one new Research Run. The Run is the stable logical boundary that ties together:

- Run ID;
- original Product Seed;
- Market;
- start and completion time;
- run phase;
- source-family acquisition outcomes;
- source coverage;
- preserved Raw reference;
- processing/result reference;
- human review state.

A Run is not an Ecommerce AI OS task and does not imply any specific persistence implementation.

### 4.2 Three independent dimensions

V0.1 must not compress execution, coverage, and review into one universal status. They answer different questions and remain independent.

#### Run Phase

| Value | Meaning |
| --- | --- |
| CREATED | Input was accepted and the Run exists; acquisition has not yet begun |
| ACQUIRING | One or more Broad source families are being acquired or finalized |
| PROCESSING | Preserved Broad Evidence is being transformed and assembled |
| RESULT_READY | A valid operator result exists, whether coverage is complete or partial |
| FAILED | No valid operator result can be produced for this Run |

#### Source Coverage

| Value | Meaning |
| --- | --- |
| COMPLETE | All five required platform families fully satisfied their profile contracts with `SUCCEEDED_WITH_DATA` or `SUCCEEDED_EMPTY`; no family is `PARTIAL_WITH_DATA` or `FAILED` |
| PARTIAL | At least one required platform family is `PARTIAL_WITH_DATA` or `FAILED`, while the actually acquired processable Broad Evidence remains sufficient to produce a valid result |

Source Coverage is calculated by **platform family**:

~~~text
Amazon / Google / TikTok / Instagram / YouTube
~~~

It is not calculated by endpoint count. Multiple endpoints within Google or TikTok do not create multiple coverage families.

#### Human Review

| Value | Meaning |
| --- | --- |
| UNREVIEWED | A result may exist, but operator review has not started |
| IN_REVIEW | At least one Concept review action has been recorded and `COMPLETE REVIEW` has not been invoked |
| REVIEWED | The operator explicitly invoked `COMPLETE REVIEW` after review activity and completed the intended review for this Run |

RESULT_READY + UNREVIEWED, RESULT_READY + IN_REVIEW, and RESULT_READY + REVIEWED are all valid combinations.

### 4.3 Run phase rules

The normal phase progression is:

~~~text
CREATED -> ACQUIRING -> PROCESSING -> RESULT_READY
~~~

FAILED is a terminal outcome for that specific Run. A Run may fail from acquisition or processing according to Section 11.

Phase changes must never rewrite the independent Source Coverage or Human Review dimensions into one label such as COMPLETED_WITH_PARTIAL_SOURCES_AND_REVIEWED.

## 5. Broad Acquisition Capability

### 5.1 Responsibility

Broad Acquisition obtains the bounded multi-source evidence required for a new Product Seed. It must:

- execute the fixed BROAD_PROFILE_V0_1;
- associate all acquisition outcomes and Raw with the current Run;
- track each required platform family independently;
- distinguish a successful empty response from a failure;
- preserve successful evidence even when another source fails;
- provide enough outcome detail for progress, coverage, and missing-source disclosure.

### 5.2 Frozen BROAD_PROFILE_V0_1

| Platform family | Fixed V0.1 capabilities |
| --- | --- |
| Amazon | Search; Autocomplete |
| Google | Search; Autocomplete; Trends Related Queries; Trends Timeseries |
| TikTok | TT-15 Suggestions; TT-17 Keyword Search |
| Instagram | IG-12 Search Reels |
| YouTube | YT-10 Search |

This profile is frozen for V0.1 system behavior. The operator cannot configure:

- which platform families run;
- individual capabilities or endpoints;
- Provider choice;
- API parameters;
- page depth or cursor;
- source priority or source weights;
- Broad versus Deep mode.

The profile is a bounded system contract, not a generic routing platform.

### 5.3 Per-platform acquisition state

Each of the five platform families has one visible logical acquisition state:

| Value | Meaning |
| --- | --- |
| NOT_STARTED | No acquisition attempt for this family has begun |
| RUNNING | One or more required capabilities for the family are in progress |
| SUCCEEDED_WITH_DATA | The family fully satisfied its required profile contract and yielded processable Broad Evidence |
| SUCCEEDED_EMPTY | The family fully satisfied its required profile contract but yielded no processable Broad Evidence |
| PARTIAL_WITH_DATA | At least one required capability failed or did not fully satisfy the family profile contract, but the family still yielded processable Broad Evidence |
| FAILED | The family could not provide valid Broad Evidence usable by the current Run or could not meet the minimum processable acquisition outcome |

Endpoint-level facts may be retained for explanation and diagnosis, but the Research Run reports the platform-family state. If a required capability within a family fails while another capability yields processable evidence, the family state is `PARTIAL_WITH_DATA`, not full success. This does not expose endpoint selection or endpoint state as operator configuration.

Evidence from a `PARTIAL_WITH_DATA` family is valid input to Solution C Processing. The incomplete family contract must reduce Run Source Coverage to `PARTIAL`, but it must not cause already acquired processable Evidence to be discarded.

### 5.4 Broad-only boundary

Broad Acquisition does not perform:

- Amazon Product/Reviews enrichment;
- TikTok transcript/comment enrichment;
- Instagram transcript/dedicated-comment enrichment;
- YouTube detail/transcript/comment enrichment;
- page exhaustion or saturation research;
- Yingdao, browser automation, or Deep Research;
- Temu downstream supply or saturation investigation.

Existing Steam Cleaner enrichment evidence may remain useful as historical/validation evidence, but is not a dependency of a V0.1 Run.

## 6. Raw Preservation Capability

Raw Preservation owns the immutable handoff between acquisition and processing.

For every attempted source family, it must preserve:

- Provider-returned Raw when a response exists;
- the Run and acquisition context that produced it;
- enough reference information to locate the original response later;
- collection time and source/capability context;
- successful-empty and failed acquisition facts even when no positive Raw body exists.

Processing must read from preserved Raw and must not overwrite, rewrite, or silently replace it.

Each Run has an independent Raw reference. A later Run for the same Product Seed must not overwrite the earlier Run's Raw. Reprocessing may create a new result interpretation, but it must not alter the historical Raw observation.

This capability requirement does not choose a directory, object store, database, retention period, or serialization format.

## 7. Solution C Processing Capability

Solution C Processing consumes the preserved, processable Broad Evidence for one Run and applies the authoritative D1-D6 contracts in 03_DATA_AND_PROCESSING_CONTRACTS.md.

It must be able to:

- form Prepared Evidence without mutating Raw;
- preserve evidence class, source-native identity, missingness, and provenance;
- count recurrence over distinct Evidence Units;
- generate Phrase Candidates;
- apply seed-aware Candidate suppression;
- form Candidate Concepts and suggested types;
- aggregate transparent recurrence and per-source support;
- maintain the trace from every Candidate Concept back to Raw Evidence;
- report whether a valid result can be formed from the available corpus.

It does not:

- acquire additional Deep evidence;
- make final human acceptance decisions;
- create a universal score;
- hide incomplete source coverage;
- decide operator-specific Amazon or Temu actions.

## 8. Result Assembly Capability

Result Assembly produces the coherent result consumed by the Web Workbench and History capabilities.

The assembled result must include:

- Product Seed, Market, Run ID, and run time context;
- Run Phase, Source Coverage, and source-family outcomes;
- available and missing/failed source families;
- Candidate Concepts grouped under the five V0.1 types;
- Concept recurrence facts, source support, representative expressions, and trend context when available;
- Concept-to-evidence trace information;
- original machine Candidate label and suggested type;
- current human review state and decisions.

Result Assembly does not invent missing evidence, treat SUCCEEDED_EMPTY as FAILED, or transform source-specific metrics into a universal score.

## 9. Web Workbench Capability

The Web Workbench is the primary system exposure for operators. It must support four logical journeys:

1. New Research;
2. Watch Run;
3. Review Concepts;
4. Reopen History.

It must expose only capabilities that exist in this design:

- submit Product Seed and Market;
- observe Run Phase and source-family acquisition states;
- inspect result coverage and missing sources;
- browse Candidate Concepts and traceable evidence;
- record supported Human Review actions;
- list and reopen saved prior results;
- create a new Run Again attempt without mutating the old Run.
- optionally export the assembled result without making export the primary product surface.

Detailed fields and interaction behavior are authoritative in 04_WEB_OPERATOR_WORKBENCH_SPEC.md.

## 10. Human Review Capability

Human Review records operator judgment over machine-proposed Candidate Concepts.

The first V0.1 capability must support:

| Action | Logical effect |
| --- | --- |
| KEEP | Accept the Candidate Concept for operator use |
| REJECT | Mark it rejected without deleting its evidence or machine proposal |
| RENAME | Set an operator label while retaining the original Candidate Label |
| CHANGE TYPE | Set an operator-confirmed type while retaining the Suggested Type |

The independent Run-level action is:

| Action | Logical effect |
| --- | --- |
| COMPLETE REVIEW | Explicitly declare the intended review for this Run complete and transition `IN_REVIEW -> REVIEWED` |

Any Concept review activity transitions `UNREVIEWED -> IN_REVIEW`. Under the minimum V0.1 flow, `COMPLETE REVIEW` is available only after Concept review activity has begun.

`COMPLETE REVIEW` does not modify a Candidate Concept, accept all remaining Concepts, delete Evidence, rewrite a label or type, imply GO/NO-GO, or imply market approval. It changes only the Run-level Human Review dimension.

MERGE, SPLIT, and NEEDS_FOLLOW_UP remain compatible future review extensions but do not block the initial walking slice.

Human Review must:

- preserve the original Candidate Concept and its evidence;
- distinguish machine suggestion from operator decision;
- update the independent Run-level Human Review dimension;
- remain associated with the Run in which the Candidate was produced.

Review does not alter Raw Evidence or retroactively change a previous Run.

## 11. Partial Source Failure and Run Failure

### 11.1 Partial source behavior

A single platform-family failure does not automatically fail the Run.

If at least one source family is `PARTIAL_WITH_DATA` or `FAILED`, but the actually acquired evidence is processable and D1-D6 can form a valid result:

~~~text
Run Phase       = RESULT_READY
Source Coverage = PARTIAL
~~~

The result must identify fully available, partially available, successful-empty, and failed source families. `PARTIAL_WITH_DATA` evidence remains available to Processing and must not be represented as zero evidence or full success.

### 11.2 Full Run failure

The Run becomes FAILED only when:

- no processable Broad Evidence remains after acquisition; or
- Solution C Processing cannot form a valid operator result from the available evidence.

A failed Run retains its identity, input, time context, source outcomes, and any preserved Raw. It does not expose a misleading Concept result.

Run Again creates a new Run. It does not restart by overwriting the failed Run.

## 12. Research History and Saved Result Capability

Research History provides recoverability and repeatability.

It must:

- retain each Run independently;
- list recent Runs with Product Seed, Market, time, Run Phase, and Source Coverage where applicable;
- reopen a previously assembled result with its Concepts, evidence, coverage, and saved review decisions;
- retain failed Runs as historical attempts with their outcome context;
- create a new Run when the same Product Seed is analyzed again;
- ensure the new Run does not overwrite or mutate an older Run.

V0.1 does not require cross-run comparison, user accounts, RBAC, multi-tenancy, or a generalized research repository.

## 13. Capability Collaboration by Journey

| Journey | Capabilities involved | Required outcome |
| --- | --- | --- |
| New Research | Research Input -> Research Run -> Broad Acquisition | A distinct Run is created and fixed-profile acquisition begins |
| Watch Run | Research Run + Broad Acquisition + Web Workbench | Operator sees phase and five source-family states without implementation jargon |
| Produce Result | Raw Preservation -> Solution C Processing -> Result Assembly | Valid Concepts and trace information are assembled without mutating Raw |
| Review Concepts | Web Workbench -> Human Review -> Saved Result | Decisions are saved while machine proposal and evidence remain intact |
| Reopen History | Research History -> Saved Result -> Web Workbench | Prior result and review state are recoverable |
| Run Again | Web Workbench -> Research Input -> new Research Run | New execution exists; prior Run remains unchanged |

## 14. Product Requirement Coverage

| Product requirement from 01 | Carrying capability or rule |
| --- | --- |
| Product Seed + Market minimum input | Research Input |
| Repeatable new-product research | Research Run + Broad Acquisition |
| Broad-only V0.1 | Fixed Broad Acquisition boundary |
| Raw not developer-prepared for new products | Broad Acquisition + Raw Preservation |
| Evidence-backed Concepts | Processing + Result Assembly |
| Five-type output | Processing + Result Assembly |
| Human-in-the-loop | Human Review |
| Explainability | Raw Preservation + Processing trace + Result Assembly |
| No Universal Score | Processing and Result Assembly prohibition |
| Web Primary Surface | Web Workbench |
| Repeatability / Recoverability | Research Run + Research History / Saved Result |
| Partial-evidence Transparency | Per-source state + independent Source Coverage |
| Amazon/Temu context separate from evidence | Result remains platform-neutral; no operator-context weighting |
| Deep/Yingdao/OS non-dependency | Explicit system boundary |

## 15. Logical Invariants

1. One Analyze action creates one new Research Run.
2. Run Phase, Source Coverage, and Human Review remain separate dimensions.
3. Source Coverage counts five platform families, not endpoints.
4. SUCCEEDED_EMPTY is not FAILED.
5. PARTIAL_WITH_DATA is neither full success nor zero evidence; its processable Evidence remains valid input.
6. One partial or failed source family does not automatically fail the Run.
7. RESULT_READY + PARTIAL is a valid outcome.
8. A Run fails only when no processable evidence remains or no valid result can be formed.
9. Processing never overwrites Raw.
10. Review never erases the original machine Candidate or Evidence.
11. COMPLETE REVIEW changes only the Run-level Human Review dimension.
12. Re-running the same Product Seed creates a new Run and preserves the old one.
13. The Web does not expose or request a capability absent from this design.
14. No logical capability implies a software technology choice.

## 16. Responsibility Handoff

- 03_DATA_AND_PROCESSING_CONTRACTS.md defines Raw/Prepared semantics, D1-D6, coverage counting, reviewable Concept states, missingness, and end-to-end traceability.
- 04_WEB_OPERATOR_WORKBENCH_SPEC.md defines the operator journeys, displayed fields, interactions, and failure/partial-result presentation.
- 05_VALIDATION_AND_ACCEPTANCE_PLAN.md proves Run lifecycle, partial-source behavior, saved history, processing traceability, and target-operator acceptance.
- Future Software Architecture may map these capabilities to software only after C6 passes. It must not reinterpret the business or logical contracts silently.
