# Solution C MVP - Web Operator Workbench Specification V0.1

> **Status:** C4 REVIEWED / CURRENT AUTHORITATIVE BASELINE
>
> **Authority:** Operator journeys, interaction behavior, displayed information, review actions, partial-failure disclosure, and history reopening
>
> **Primary Surface:** WEB
>
> **D7 decision:** REPEATABLE_WEB_OPERATOR_TOOL
>
> **Upstream authorities:** 01_BUSINESS_AND_PRODUCT_BASELINE.md, 02_SYSTEM_CAPABILITY_DESIGN.md, 03_DATA_AND_PROCESSING_CONTRACTS.md

---

## 1. Purpose and Interaction Boundary

This document defines how a target operator uses Solution C V0.1 through the Web. It owns operator-visible behavior, not software implementation.

The Workbench must make four journeys possible:

1. New Research;
2. Watch Run;
3. Review Concepts;
4. Reopen History.

It does not choose:

- frontend or backend technology;
- Streamlit, React, Vue, FastAPI, or any framework;
- page/component implementation;
- database or persistence technology;
- HTTP API or route design;
- authentication, multi-tenancy, or deployment topology.

The Workbench is an internal operator product, not a BI dashboard and not a Provider console.

## 2. Interaction Principles

1. **Minimum input stays simple.** The operator supplies Product Seed + Market.
2. **Progress uses operator language.** The operator sees source and processing progress, not infrastructure internals.
3. **Coverage is never implied.** Available, empty, failed, and missing source contexts remain visible.
4. **Concepts are explainable.** A Concept can be traced from summary to representative evidence and provenance.
5. **Review is non-destructive.** Operator corrections do not erase machine proposals or evidence.
6. **Every Analyze is a new Run.** Repeated research never overwrites history.
7. **The Web is primary.** Export is optional and does not replace the Workbench.
8. **No false score.** No universal opportunity, market, demand, popularity, or GO/NO-GO score is displayed.

## 3. Journey 1 - New Research

### 3.1 Entry view

The New Research view exposes only:

| Input/action | Requirement |
| --- | --- |
| Product Seed | Required free-form business input |
| Market | Required; US may be the initial default |
| Analyze | Creates and starts a new Research Run |

The primary action remains understandable as:

~~~text
Analyze this product in this market
~~~

### 3.2 Inputs not exposed

The view must not expose:

- Provider or API;
- endpoint/capability selection;
- page, cursor, page size, or collection depth;
- model, prompt, embedding, or clustering choice;
- source or evidence weights;
- Broad/Deep switch;
- Yingdao;
- Raw path;
- retry strategy;
- software or infrastructure settings.

The fixed BROAD_PROFILE_V0_1 is system behavior, not operator configuration.

### 3.3 Submit behavior

When Analyze is accepted:

- a new Run ID is created;
- the submitted Product Seed and Market are shown as the current Run context;
- the operator moves into Watch Run;
- Analyze does not search for and overwrite a matching prior Run;
- invalid or missing input is explained before a Run starts.

Analyzing the same Product Seed again creates a new Run.

## 4. Journey 2 - Watch Run

### 4.1 Required progress context

Watch Run shows:

- Product Seed;
- Market;
- Run ID or another stable operator-visible reference;
- started time;
- Run Phase;
- five platform-family acquisition states;
- current operator-meaningful processing stage when applicable.

### 4.2 Run Phase presentation

The UI reflects the authoritative phases:

| Run Phase | Operator meaning |
| --- | --- |
| CREATED | Research has been accepted and is preparing to start |
| ACQUIRING | Broad evidence is being collected |
| PROCESSING | Available evidence is being prepared and converted into Concepts |
| RESULT_READY | A usable result is available |
| FAILED | This Run cannot produce a usable result |

The UI must not mix Run Phase, Source Coverage, and Human Review into one ambiguous status.

### 4.3 Source progress

Amazon, Google, TikTok, Instagram, and YouTube each show one acquisition state:

| State | Operator presentation requirement |
| --- | --- |
| NOT_STARTED | Clearly pending |
| RUNNING | Clearly in progress |
| SUCCEEDED_WITH_DATA | Completed the required family profile with usable evidence |
| SUCCEEDED_EMPTY | Completed the required family profile but no usable evidence was returned |
| PARTIAL_WITH_DATA | Partially available: some required source capabilities were unavailable, but usable evidence was collected |
| FAILED | Unavailable/failed for this Run |

Endpoint or capability details may appear only as secondary explanation when useful. The primary progress unit is platform family, and endpoint failure details must not become operator configuration.

### 4.4 Processing progress

During PROCESSING, progress is expressed in operator-meaningful stages such as:

1. Preparing collected evidence;
2. Finding recurring expressions;
3. Forming candidate Concepts;
4. Classifying Concepts;
5. Assembling evidence-backed results.

These labels explain work without exposing packages, queues, functions, models, or internal technical steps.

Progress must not promise an exact completion percentage unless the system can justify it.

### 4.5 Leaving and returning

If the operator leaves the current Run view, the Run remains independently identified. It can later be found through Recent Runs. This requirement does not prescribe background processing technology.

## 5. Result Overview

For RESULT_READY, the result overview shows at least:

| Field | Meaning |
| --- | --- |
| Product | Original Product Seed |
| Market | Run market context |
| Run time | Started/completed time or completed time with duration where available |
| Run Phase | RESULT_READY |
| Source Coverage | COMPLETE or PARTIAL |
| Concept count | Number of Candidate/Accepted Concepts presented in the current result |
| Available Sources | Platform families that fully completed their required profile with processable evidence |
| Partially Available Sources | `PARTIAL_WITH_DATA` families with usable evidence and an incomplete profile contract |
| Empty Sources | Platform families that completed with no processable evidence, when any |
| Missing/Failed Sources | Platform families not represented because acquisition failed/unavailable |
| Human Review | UNREVIEWED, IN_REVIEW, or REVIEWED |

Coverage must be visible near the result identity, not hidden only inside an evidence detail.

The result organizes Concepts under the five V0.1 types:

- USE_CASE;
- SELLING_POINT;
- PAIN_POINT;
- PRODUCT_FORM;
- USER_QUESTION.

The design may use a combined table with type filtering or five type views, provided all five are understandable and no type is silently omitted.

## 6. Concept Summary

Each Concept summary shows at least:

| Field | Required behavior |
| --- | --- |
| Concept | Current display label; original Candidate Label remains available after rename |
| Type | Suggested or operator-confirmed Primary Type with correction history available |
| Evidence Units | Distinct Evidence Unit Count |
| Source Coverage | Count of supporting platform families |
| Per-source Support | Evidence Unit support for Amazon, Google, TikTok, Instagram, and YouTube |
| Representative Expressions | Traceable original expressions |
| Trend | Source-specific Trend Context when available; absence is not zero |
| Review State | Current Concept review decision/state |

Raw Occurrence Count may be displayed as a secondary fact or detail. It must not displace Evidence Unit Count as the primary recurrence measure.

Default ordering follows D6:

1. Evidence Unit Count descending;
2. Source Coverage descending;
3. Raw Occurrence Count descending.

The UI may allow transparent sorting/filtering, but it must not relabel this order as market opportunity rank.

## 7. Concept Detail and Evidence Drill-down

Concept Detail answers:

> Why did this Concept appear?

It displays:

- current Concept label;
- original Candidate Label when renamed;
- current Primary Type;
- Suggested Type when changed;
- Representative Expressions;
- Per-source Support;
- Representative Evidence;
- Evidence Type/subtype;
- Source/platform family;
- original wording;
- provenance reference sufficient to locate the Raw observation;
- source-specific Trend Context when attached;
- current Human Review decision.

Evidence detail must preserve authorship/source distinctions. A Product Expression, Content Expression, Product Review, and Consumer Comment must not all be labeled merely “text.”

The Workbench is not required to render an entire Provider JSON response. It must expose enough provenance for inspection while avoiding credentials, signed URLs, or sensitive Provider details.

## 8. Journey 3 - Review Concepts

### 8.1 Required first-version actions

The initial V0.1 Workbench formally supports:

| Action | Interaction result |
| --- | --- |
| KEEP | Marks the Concept accepted/useful |
| REJECT | Marks it rejected; Evidence and Candidate remain available |
| RENAME | Records a new operator label and retains the original Candidate Label |
| CHANGE TYPE | Records a confirmed type and retains the Suggested Type |

The operator must be able to see the saved outcome after the action and after reopening the Run.

### 8.2 Run-level COMPLETE REVIEW

In addition to Concept actions, the Workbench provides one independent Run-level action:

~~~text
COMPLETE REVIEW
~~~

It means "finish this Run's intended review" and transitions `IN_REVIEW -> REVIEWED`. At least one Concept review activity must occur before this action in the minimum V0.1 flow.

`COMPLETE REVIEW` does not mean "accept all Concepts." It does not modify Candidate Concepts, delete Evidence, rewrite labels or types, imply GO/NO-GO, or imply market approval.

### 8.3 Non-destructive behavior

- REJECT changes Review State; it does not delete Evidence or hide the machine proposal from audit/detail.
- RENAME changes the accepted/display label; it does not rewrite the original Candidate Label.
- CHANGE TYPE changes the human-confirmed Primary Type; it does not erase Suggested Type.
- KEEP does not imply a universal business recommendation or GO/NO-GO decision.

### 8.4 Later actions

MERGE, SPLIT, and NEEDS_FOLLOW_UP remain later V0.1 enhancements. Their absence does not block Walking Slice 1 or the first operator validation, but the interaction should not prevent them from being added after evidence justifies the need.

### 8.5 Run review state

The Run-level Human Review dimension remains independent:

- UNREVIEWED before review begins;
- IN_REVIEW after review activity starts;
- REVIEWED after the operator invokes `COMPLETE REVIEW`.

The UI must not treat RESULT_READY as equivalent to REVIEWED.

## 9. Partial-source Result Presentation

When a valid result is produced with missing/failed platform families:

~~~text
Run Phase       = RESULT_READY
Source Coverage = PARTIAL
~~~

The Workbench must:

- visibly label the result as partial;
- name every fully available source family;
- name every `PARTIAL_WITH_DATA` source family;
- name every missing/failed source family;
- distinguish `SUCCEEDED_EMPTY`, `PARTIAL_WITH_DATA`, and `FAILED`;
- present `PARTIAL_WITH_DATA` as usable but incomplete, never as zero evidence or full success;
- explain that Concept counts cover the collected corpus only;
- avoid suggesting that missing sources have zero support;
- retain access to the usable Concepts and evidence from successful sources.

A transient progress notice is insufficient. The partial-coverage disclosure remains visible on the saved result and when reopened.

## 10. Failed Run Presentation

When Run Phase = FAILED:

- the UI clearly states that no usable research result is available for this Run;
- it shows the Product Seed, Market, Run time, and source outcome summary;
- it does not show an empty Concept table that could be mistaken for “no market Concepts”;
- it offers Run Again;
- it preserves the failed Run in Recent Runs.

Run Again creates a new Run with a new identity. It does not modify, reset, or overwrite the failed Run.

## 11. Journey 4 - Reopen History

### 11.1 Recent Runs

Recent Runs shows enough context to distinguish prior research:

| Field | Requirement |
| --- | --- |
| Product Seed | Required |
| Market | Required |
| Run time | Required |
| Run Phase | Required |
| Source Coverage | Shown for result-bearing Runs |
| Human Review | Shown when a result exists |

Failed Runs remain visible as attempts. Multiple Runs for the same Product Seed remain separate entries.

### 11.2 Reopen Result

Reopening a prior RESULT_READY Run restores:

- result overview;
- available/missing source disclosure;
- Concepts and evidence;
- saved KEEP/REJECT/RENAME/CHANGE TYPE outcomes;
- original Candidate Labels and Suggested Types where corrected.

A Run saved as `REVIEWED` reopens as `REVIEWED`. Whether a later Concept modification transitions it back to `IN_REVIEW` is a `SOFTWARE/INTERACTION FOLLOW-UP DECISION` and is not required before 06 Software Architecture; this specification does not guess that behavior.

Reopen is inspection/review continuation, not automatic re-acquisition or reprocessing.

### 11.3 Analyze Again

From a reopened result, the operator may start a new analysis using the same Product Seed and Market. The new analysis creates a new Run and leaves the prior result unchanged.

V0.1 does not require cross-run diffing or result comparison.

## 12. Empty and Missing Interaction States

The UI preserves the data meanings defined in 03:

- MISSING_FIELD is not zero;
- EMPTY_VALUE is not acquisition failure;
- NOT_RETURNED_BY_ENDPOINT is not evidence of market absence;
- NOT_APPLICABLE is not an error;
- NOT_YET_REQUESTED is not a Provider failure;
- PARTIAL_OBSERVATION is visibly qualified when presented.

If a Concept has no Trend Context, the UI uses an honest unavailable/not present state rather than 0. If a source family failed, its Per-source Support is unavailable due to missing coverage, not zero support.

## 13. Optional Export

CSV and XLSX are optional exports.

If provided, export should preserve at least:

- Run identity and Product Seed/Market;
- Source Coverage and missing-source summary;
- Concept label/type and review state;
- Evidence Unit Count, Source Coverage, Per-source Support, Raw Occurrence Count;
- Representative Expressions;
- Trend Context when available;
- enough evidence/provenance reference for traceability.

Export is not a PASS prerequisite unless separately authorized, and it does not replace Web review or history.

## 14. Field-to-data Contract Map

| Web field | Authoritative data meaning |
| --- | --- |
| Run Phase | 02 Run Phase |
| Coverage | 02 Run-level Source Coverage |
| Source state | 02 per-platform acquisition state |
| Concept | 03 Candidate/Accepted Concept label |
| Type | 03 Suggested Type or accepted Primary Type |
| Evidence Units | 03 distinct Evidence Unit Count |
| Concept Source Coverage | 03 supporting platform-family count |
| Per-source Support | 03 per-platform Evidence Unit Count |
| Raw Occurrence | 03 de-duplicated Concept-level occurrence rule |
| Trend | 03 source-specific Trend Context |
| Review State | 02/03 Human Review state and action |
| Original wording | 03 Prepared Evidence original wording |
| Provenance reference | 03 Concept-to-Raw trace |

No Web field may invent a new score or collapse distinct missingness meanings for display convenience.

## 15. Journey Acceptance Summary

| Journey | Completion condition |
| --- | --- |
| New Research | Valid Product Seed + Market creates a distinct Run |
| Watch Run | Operator can understand phase, five source states, and processing stage |
| Review Concepts | Operator can inspect evidence, save KEEP/REJECT/RENAME/CHANGE TYPE, and invoke COMPLETE REVIEW after review activity |
| Reopen History | Prior result, coverage, evidence, and review decisions reopen unchanged |

Detailed validation belongs to 05_VALIDATION_AND_ACCEPTANCE_PLAN.md.

## 16. Interaction Non-goals

V0.1 does not require:

- Provider/API administration;
- configurable source profiles;
- Broad/Deep selection;
- an opportunity-score dashboard;
- autonomous product recommendation;
- complete Raw JSON browsing;
- MERGE/SPLIT in the first walking slice;
- cross-run comparison;
- collaboration, comments, RBAC, or multi-tenancy;
- mobile-native application;
- Ecommerce AI OS, Yingdao, or Deep Research interactions;
- a chosen software technology stack.
