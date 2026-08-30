# Solution C MVP - Business and Product Baseline V0.1

> **Status:** `C1 REVIEWED / APPROVED BASELINE`
>
> **Authority:** Business and Product truth for Solution C MVP V0.1
>
> **Scope:** Business/Product only
>
> **Historical migration source:** `docs/13_SOLUTION_C_OPERATOR_MVP.md`
>
> **Related documents:**
>
> - `02_SYSTEM_CAPABILITY_DESIGN.md`
> - `03_DATA_AND_PROCESSING_CONTRACTS.md`
> - `04_WEB_OPERATOR_WORKBENCH_SPEC.md`
> - `05_VALIDATION_AND_ACCEPTANCE_PLAN.md`

---

## 1. Purpose and Authority

This document defines the approved **Business and Product baseline** for Solution C MVP V0.1.

It answers:

- Why does Solution C exist?
- Who is it for?
- What business problem does it solve?
- What does the operator provide?
- What business result does the operator receive?
- What is inside and outside V0.1?
- What product principles must remain true regardless of implementation choices?
- How do Amazon, Temu, Yingdao Deep Research, Future Track B, and Ecommerce AI OS relate to the current product?
- What does product success mean?

This document owns:

- the business problem;
- the target operator;
- the repeatable product definition;
- the minimum business input;
- the operator-facing business output;
- the V0.1 product scope;
- the product-level Concept Taxonomy;
- the Broad-only V0.1 boundary;
- product principles for human review, explainability, evidence transparency, repeatability, and recoverability;
- operator contexts;
- external product boundaries;
- business and product non-goals;
- the Product Success Definition;
- open Business/Product questions.

This document does **not** own:

- logical system capability design;
- Research Run lifecycle or state design;
- acquisition capability, Provider, endpoint, or source-profile design;
- Raw preservation mechanics;
- D1-D6 processing rules or contracts;
- provenance data structures;
- recurrence calculation semantics;
- validation procedures or Walking Slice details;
- page, component, control, or interaction design;
- database, persistence, package, service, API, or deployment architecture;
- frontend, backend, model, framework, or other implementation technology;
- Current State or Current Next tracking.

Those responsibilities are handed off to the corresponding Solution C documents in Section 28.

---

## 2. Business Problem

Ecommerce operators researching a candidate product face fragmented market information spread across commerce, search, social content, public consumer feedback, and other evidence surfaces.

The business problem is not simply:

> collect more data.

The business problem is:

> **turn broad market evidence into a compact set of market directions that an operator can understand, review, and use.**

Operators generally do not need to begin with Provider-specific Raw data or manually reconcile a large collection of unrelated records.

They need practical answers such as:

- What usage scenarios repeatedly appear around this product?
- What selling points repeatedly appear?
- What pain points repeatedly appear?
- What product forms repeatedly appear?
- What questions or uncertainties repeatedly appear?
- What market expressions support each direction?
- How broadly does each direction recur in the observed evidence?
- Which directions deserve further operator attention?

Solution C V0.1 therefore focuses on:

> **classified, recurring, evidence-backed market Concepts**

It does not attempt to become a fully autonomous market-research or product-decision system.

---

## 3. Target Operator

Solution C is an:

> **internal ecommerce operator tool**

The target users are operators performing product-market research.

Initial operator contexts include:

- Amazon operators;
- Temu operators.

Other ecommerce operator contexts may be considered later if the common Solution C output proves reusable.

The product does not assume that all operator groups perform the same downstream action. It first provides a common market-discovery result; each operator group may then interpret and apply that result within its own workflow.

---

## 4. Product Definition

Solution C V0.1 is:

> **a repeatable internal Broad Market Concept Discovery Web tool**

Its purpose is to let an operator repeatedly start from a candidate product and obtain a compact, classified, reviewable, and evidence-backed market view.

At the product level, the intended loop is:

```text
Operator
-> Product Seed + Market
-> Broad Market Research
-> Classified Market Concepts
-> Supporting Evidence
-> Human Review
-> Downstream Operator Work
```

Solution C is not a one-time report generator.

It is not limited to one pre-collected Steam Cleaner dataset.

`Steam Cleaner` is the first Golden Seed used to establish, learn, and validate the product baseline. It is not the only product the tool is expected to support.

A successful Solution C MVP must support repeated use across additional Product Seeds without requiring developers to manually prepare a custom product-specific result for each one.

---

## 5. Minimum Product Input

Solution C V0.1 requires two minimum business inputs:

```text
Product Seed + Market
```

### 5.1 Product Seed

A Product Seed is a human-supplied candidate product or product expression that starts the research.

Example:

```text
Steam Cleaner
```

A Product Seed is not assumed to be:

- a canonical market taxonomy;
- a proven demand category;
- an approved product opportunity;
- a final keyword;
- a product recommendation.

### 5.2 Market

Market identifies the market context in which the operator wants the research to be interpreted.

The initial Golden Seed context is:

```text
Product Seed: Steam Cleaner
Market: US
```

V0.1 does not require the operator to provide or configure implementation details such as:

- Provider;
- endpoint;
- pagination;
- crawling depth;
- credentials;
- source weighting;
- ranking weights;
- semantic model;
- Broad/Deep mode;
- acquisition technology.

These are not Business/Product inputs.

---

## 6. Business Output

The primary business output is a set of:

> **classified, reviewable, explainable, evidence-backed market Concepts**

At product level, a Concept result must communicate:

- what the market direction means;
- which Concept Type it belongs to;
- which representative market expressions support it;
- what recurrence or breadth is visible in the observed evidence;
- which evidence-source context is present;
- enough representative evidence for an operator to understand why it appeared;
- its human review outcome when applicable.

The exact field definitions, calculation rules, processing semantics, and provenance structures are not defined here. They belong to `03_DATA_AND_PROCESSING_CONTRACTS.md`.

The Business/Product requirement is:

> **the operator can understand what a Concept means, why it appeared, and whether it is useful enough to keep.**

---

## 7. V0.1 Concept Taxonomy

Solution C V0.1 uses five operator-facing Concept Types:

```text
USE_CASE
SELLING_POINT
PAIN_POINT
PRODUCT_FORM
USER_QUESTION
```

Together they form the current:

> **MVP Output Taxonomy**

They are not the final ontology of a future market-research platform.

### 7.1 USE_CASE — 使用场景

Answers:

> Where is the product used, or what task is it used for?

Illustrative examples:

```text
Car Cleaning
Couch Cleaning
Tile and Grout Cleaning
Kitchen Cleaning
```

### 7.2 SELLING_POINT — 卖点

Answers:

> Why might the product be useful or attractive?

Illustrative examples:

```text
Chemical-Free
High Pressure
Fast Heating
Easy to Carry
```

### 7.3 PAIN_POINT — 痛点

Answers:

> What problem, inconvenience, dissatisfaction, or difficulty is being addressed?

Illustrative examples:

```text
Stubborn Grease
Odor
Hard-to-Reach Areas
Water Leakage
```

### 7.4 PRODUCT_FORM — 产品形态

Answers:

> What recurring physical form, configuration, or product structure appears?

Illustrative examples:

```text
Handheld
Portable
Multi-Attachment
Large Tank
```

### 7.5 USER_QUESTION — 用户问题

Answers:

> What is the user asking, checking, worrying about, or trying to confirm?

Illustrative examples:

```text
Leather Safety
Couch Suitability
Heating Time Question
Does It Remove Stains?
```

---

## 8. Taxonomy Boundary

V0.1 deliberately keeps the formal taxonomy small and understandable.

It does not currently add formal categories such as:

```text
AUDIENCE
PERSONA
BRAND
MATERIAL
FEATURE
BENEFIT
SURFACE
OCCASION
POSITIONING
```

If important Concepts repeatedly fail to fit the five current types across multiple Product Seeds and operator contexts, that becomes evidence for a future taxonomy revision. It is not an automatic reason to expand V0.1.

The product preference is:

> **a small, understandable, usable taxonomy**

over:

> a theoretically complete ontology.

This document defines the business meaning of the five categories. The rules by which a Concept is assigned to a category belong to `03_DATA_AND_PROCESSING_CONTRACTS.md`.

---

## 9. Broad-only V0.1 Product Boundary

Solution C V0.1 is a:

> **Broad-only market-research product**

Broad Research is intended to discover recurring market directions across heterogeneous evidence.

At Business/Product level, Broad emphasizes:

- breadth of observed market expressions;
- recurring directions;
- cross-source visibility;
- usage scenarios;
- selling points;
- pain points;
- product forms;
- user questions;
- candidate directions for further operator attention.

Solution C V0.1 does **not** include Deep Research in the current operator product flow.

Deep Research may later investigate a particular Concept, product, competitor set, corpus, or business uncertainty. That work remains outside the V0.1 boundary unless a future product decision explicitly changes it.

---

## 10. Broad Acquisition Is a Product Requirement

Solution C is not merely a processor for developer-prepared Raw files.

For the MVP to be a repeatable operator tool, an operator must be able to start from a new Product Seed and initiate the Broad research needed to produce Solution C output.

Therefore:

> **Broad Acquisition is inside the Solution C V0.1 product boundary.**

This is a Business/Product requirement, not a system design.

The operator is not expected to understand or configure:

- Provider selection;
- endpoints;
- source profiles;
- pagination or collection depth;
- credentials;
- routing;
- failure-retry mechanics;
- scraping or API technology.

The detailed capability model, acquisition design, source profile, and operational behavior belong to `02_SYSTEM_CAPABILITY_DESIGN.md`.

The Business/Product requirement is only:

> **a new Product Seed can obtain the Broad evidence required by Solution C without developer-prepared product-specific Raw data.**

---

## 11. Multi-source Product Principle

Solution C is based on a:

> **multi-source Broad market view**

rather than a single-source interpretation of the market.

Current evidence work indicates that useful Broad signals may come from commerce, search, social-content, and public consumer-feedback surfaces. Current source context may include Amazon, Google, TikTok, Instagram, and YouTube, but this list does not define a frozen system source profile.

Different sources may reflect different business signals, including:

- search language;
- product-market language;
- social-content framing;
- consumer voice;
- questions and uncertainties;
- trend context.

At Business/Product level, the principle is:

> **Solution C combines heterogeneous market evidence while preserving that different sources have different meanings and limitations.**

The exact source portfolio, source profile, and acquisition design belong to `02_SYSTEM_CAPABILITY_DESIGN.md`. Evidence semantics and recurrence contracts belong to `03_DATA_AND_PROCESSING_CONTRACTS.md`.

---

## 12. Human-in-the-loop Product Principle

Solution C V0.1 is not required to make every market judgment automatically.

The product explicitly supports:

> **machine assistance + human review**

The operator must be able to correct important Concept-level mistakes rather than being forced to accept opaque output.

At Business/Product level, required review outcomes include the ability to:

- accept a useful Concept;
- reject an irrelevant Concept;
- rename an unclear Concept;
- correct an incorrect Concept Type.

The exact interaction, review state model, and interface behavior are not defined here.

The product goal is:

> **reduce repetitive market-research work while preserving operator judgment**

not:

> eliminate the operator from the decision process.

---

## 13. Explainability Requirement

Solution C must not present important Concepts as unexplained black-box labels.

For example, the operator should not receive:

```text
Car Cleaning
```

without being able to understand why that Concept appeared.

The product must preserve enough visible supporting context for an operator to answer:

> **Why did Solution C produce this Concept?**

At Business/Product level, that means a Concept must remain connected to information such as:

- representative expressions;
- supporting source context;
- representative evidence.

The exact provenance and data contract belong to `03_DATA_AND_PROCESSING_CONTRACTS.md`. The way the evidence is presented belongs to `04_WEB_OPERATOR_WORKBENCH_SPEC.md`.

The Product requirement is:

> **Concept output must remain inspectable and understandable.**

---

## 14. No Universal Score Principle

Solution C V0.1 may present transparent recurrence, breadth, source presence, and supporting evidence.

It does not present a universal:

```text
Opportunity Score
Market Score
Demand Score
Product Score
Popularity Score
GO / NO-GO Score
```

The product must not imply that heterogeneous market signals become directly comparable merely because they are numeric.

Likewise:

> **operator usage distribution does not create evidence weights.**

For example, a larger number of Amazon operators using the tool does not imply that Amazon evidence should receive a fixed higher weight.

V0.1 presents transparent observations and supporting evidence. Final business interpretation remains with the operator.

Any exact recurrence semantics or ordering rules belong to `03_DATA_AND_PROCESSING_CONTRACTS.md`.

---

## 15. Web Is the Primary Product Surface

Solution C V0.1 is intended to be used through a:

> **Web Operator Workbench**

At product level, the Web surface must support the repeatable business loop:

```text
start research
-> inspect Concepts
-> inspect supporting evidence
-> review results
-> recover previous research
```

CSV or XLSX may be offered as optional export formats. They are not the primary product experience and do not replace the Web product.

This document does not define pages, tabs, buttons, components, layouts, or interaction states. Those belong to `04_WEB_OPERATOR_WORKBENCH_SPEC.md`.

No frontend or backend technology is selected at the Business/Product layer.

---

## 16. Repeatability and Recoverability

Because Solution C is a tool rather than a one-time report, repeatability is a core product requirement.

At Business/Product level:

- an operator must be able to research more than one Product Seed;
- one research result must be distinguishable from another;
- previously completed research results must be recoverable;
- a developer must not need to manually recreate each result;
- the product must not be hard-coded around Steam Cleaner.

The Product requirement is:

> **research must be repeatable, and previous results must be recoverable.**

The lifecycle, identity, storage, persistence, and recovery mechanics are not defined here.

---

## 17. Partial-evidence Transparency

A multi-source research product cannot assume that every expected source will always be available.

Solution C must not silently present a partial result as if it represented complete evidence coverage.

If some expected evidence is unavailable, the operator must be able to understand that the current result is incomplete and which evidence context is missing.

At Business/Product level, the principle is:

> **partial evidence must be visible rather than hidden.**

This principle does not define run states, error types, retry behavior, or source-failure logic. Those belong to `02_SYSTEM_CAPABILITY_DESIGN.md`. The presentation of partial evidence belongs to `04_WEB_OPERATOR_WORKBENCH_SPEC.md`.

---

## 18. Amazon Operator Context

Amazon operators are one important internal user group for Solution C.

They may use Solution C Concepts to inform later product, keyword, listing, competitor, or market-research work. However, the exact Amazon downstream workflow is not yet sufficiently validated to become a frozen V0.1 product requirement.

Therefore V0.1 does not assume that Solution C:

- creates Amazon listings;
- writes Amazon titles, bullets, or descriptions;
- makes Amazon product-selection decisions;
- automates Amazon keyword operations;
- recommends Amazon launch or investment decisions.

The V0.1 product contract is limited to providing a common, evidence-backed market-discovery result that Amazon operators can review and use.

---

## 19. Temu Operator Context

Temu operators are another important internal user group for Solution C.

They may interpret or apply market Concepts differently from Amazon operators. The exact Temu downstream workflow and any Temu-specific requirements remain open for operator validation.

Therefore V0.1 does not assume that Solution C:

- automates Temu product selection;
- creates or updates Temu listings;
- performs Temu-specific pricing, promotion, or merchandising decisions;
- produces Temu-specific opportunity scores;
- converts a common Concept result into a mandatory Temu workflow.

The V0.1 product contract remains the same: provide a common, evidence-backed market-discovery result that Temu operators can review and use.

---

## 20. Operator Context and Evidence Source Are Separate

Solution C separates two different concepts:

### Operator Context

Who is using the product and for what downstream business context.

Examples:

```text
Amazon operator
Temu operator
```

### Evidence Source

Where observed market evidence originates.

Examples may include:

```text
Amazon
Google
TikTok
Instagram
YouTube
```

These concepts must not be conflated.

In particular:

- an Amazon operator may use evidence from multiple sources;
- a Temu operator may also use evidence from multiple sources;
- Amazon being both an operator context and a possible evidence source does not make the two meanings identical;
- Temu being an operator context does not automatically make Temu an evidence source in V0.1;
- operator population or usage frequency does not determine evidence-source weighting;
- the product must not create separate market truth solely because operator groups differ.

At Business/Product level, Solution C aims to produce a common market-discovery result while allowing different operator groups to apply it differently.

---

## 21. Yingdao Deep Research Boundary

Yingdao Deep Research is:

> **parallel and independent from Solution C V0.1**

Solution C V0.1 does not require:

- Yingdao integration;
- automatic handoff to Yingdao;
- a Broad/Deep mode switch;
- a Deep Research workflow;
- automatic Deep follow-up after Broad results.

Yingdao Deep Research may continue to investigate narrower questions independently. A future integration decision must be based on validated operator value and an explicit product review.

Solution C V0.1 remains complete within its approved Broad-only boundary.

---

## 22. Future Track B Boundary

Future Track B remains:

```text
DOCUMENT-ONLY / FROZEN
```

Solution C may later provide real operator evidence that informs Future Track B.

Future Track B does not currently require Solution C to implement a complete future market-research blueprint.

Therefore Future Track B must not expand V0.1 into:

- a universal research platform;
- a complete market ontology;
- a generalized Provider platform;
- an autonomous agent system;
- a knowledge graph;
- a workflow engine;
- a full Broad-and-Deep research suite.

Any future activation of Track B requires a separate decision and does not occur implicitly through this baseline.

---

## 23. Ecommerce AI OS Boundary

Solution C V0.1 has:

> **zero required runtime dependency on Ecommerce AI OS**

V0.1 does not require:

- OS task runtime;
- OS skill runtime;
- OS Provider runtime;
- agents;
- memory;
- workflow engine;
- knowledge graph;
- OS integration.

Solution C and Ecommerce AI OS may be evaluated for integration later, after both sides have sufficiently clear and validated contracts.

Potential future integration must not weaken Solution C's current ability to operate as an independent Broad Market Concept Discovery product.

---

## 24. V0.1 Business and Product Non-goals

Solution C V0.1 is not intended to be:

- a Deep Research product;
- a Yingdao integration project;
- a Future Track B implementation;
- an Ecommerce AI OS runtime;
- a generic Provider or acquisition platform;
- a universal market-research platform;
- an autonomous agent;
- a workflow engine;
- a knowledge graph, RAG system, or vector-database product;
- a universal ranking or opportunity-scoring system;
- a fully autonomous semantic decision system;
- an automatic product GO / NO-GO system;
- a production multi-tenant SaaS platform;
- a replacement for operator judgment;
- an Amazon listing or operations automation product;
- a Temu listing or operations automation product;
- a one-time Steam Cleaner report.

These non-goals protect the MVP from absorbing adjacent future systems before the core product value is validated.

---

## 25. Product Success Definition

Solution C V0.1 is successful when it demonstrates useful, repeatable operator value within the approved Broad-only boundary.

Success means all of the following are true at Business/Product level.

### 25.1 Self-service Starting Point

An operator can begin with the minimum business input:

```text
Product Seed + Market
```

The operator does not depend on a developer to prepare product-specific Raw data or a custom report before every research task.

### 25.2 Repeatable Use

The product can be used for multiple Product Seeds and is not hard-coded to Steam Cleaner.

### 25.3 Useful Concept Output

The output gives the operator a compact and usable view of recurring market directions across the five V0.1 Concept Types.

### 25.4 Reviewable Results

The operator can apply judgment by accepting, rejecting, renaming, or correcting the type of important Concepts.

### 25.5 Explainable Results

The operator can understand why important Concepts appeared by inspecting representative expressions, source context, and supporting evidence.

### 25.6 Transparent Evidence Limits

The product makes incomplete evidence coverage visible and does not silently present partial evidence as complete.

### 25.7 Recoverable Research

Previous research results can be recovered for later inspection and use.

### 25.8 No False Certainty

The product does not hide heterogeneous evidence behind a universal market, opportunity, demand, popularity, or GO / NO-GO score.

### 25.9 Operator-recognized Value

Real target operators judge the output useful enough to support a meaningful next step in their own work.

### 25.10 Boundary Integrity

The product succeeds without requiring Deep Research, Yingdao integration, Future Track B, Ecommerce AI OS, or operator-specific downstream automation.

Detailed measures, test cases, validation rounds, Golden references, and exit criteria belong to `05_VALIDATION_AND_ACCEPTANCE_PLAN.md`.

---

## 26. Golden Seed Principle

`Steam Cleaner / US` is the initial:

> **Golden Seed**

Its purpose is to provide a shared, concrete business reference for establishing and evaluating the Solution C product.

The Golden Seed is used to:

- make expected business output understandable;
- expose disagreements about Concept meaning and usefulness;
- establish an initial operator-reviewed reference;
- support comparison as the product evolves;
- help distinguish product rules from one-off intuition.

The Golden Seed is not:

- the only supported Product Seed;
- permission to hard-code Steam Cleaner results;
- proof that the product generalizes;
- a substitute for testing additional products;
- a universal market truth;
- a complete validation plan.

The Product principle is:

> **use one shared Golden Seed to establish quality, then require new Product Seeds to demonstrate repeatability and generalization.**

The detailed Golden reference, validation procedure, comparison method, and acceptance thresholds belong to `05_VALIDATION_AND_ACCEPTANCE_PLAN.md`.

---

## 27. Open Business and Product Questions

The following questions remain open and must be answered through operator evidence or an explicit Business/Product decision.

### 27.1 Operator Value

- Which downstream decisions do Amazon operators actually make from Solution C Concepts?
- Which downstream decisions do Temu operators actually make from Solution C Concepts?
- Is one common Concept result sufficient for both groups?
- Which operator group should be prioritized if their needs materially diverge?

### 27.2 Taxonomy Fitness

- Do the five V0.1 Concept Types remain understandable across additional Product Seeds?
- Which important market directions, if any, repeatedly fail to fit them?
- Are any types frequently confused by operators?

### 27.3 Result Usefulness

- What makes a Concept useful enough for an operator to keep?
- What level of irrelevant or duplicate Concepts is tolerable in practice?
- Which evidence context is necessary for operator trust?
- How much human correction is acceptable before the product becomes too costly to use?

### 27.4 Broad Scope

- Does the current Broad product boundary provide enough information for a meaningful next operator action?
- Which evidence contexts are business-essential, and which are optional enrichment?
- When evidence is partial, what minimum level remains useful to the operator?

### 27.5 Reuse and Recovery

- How often do operators need to reopen or compare earlier research?
- Is cross-run comparison a future product need, or is individual result recovery sufficient for V0.1?

### 27.6 Future Boundaries

- What validated operator need would justify a Deep Research handoff?
- What evidence would justify activating Future Track B?
- What independent value would justify integration with Ecommerce AI OS?

These open questions do not authorize system design or implementation changes by themselves. Material scope changes require an explicit update to this Business/Product baseline.

---

## 28. Responsibility Handoff

This document freezes Business/Product intent and hands detailed responsibilities to the following documents.

### 28.1 Handoff to `02_SYSTEM_CAPABILITY_DESIGN.md`

`02` owns the logical capability design needed to satisfy this baseline, including:

- how a research execution is represented at system level;
- how Broad Acquisition participates in the end-to-end product;
- which acquisition/source profile is used;
- how partial source failure is handled logically;
- how evidence and results are preserved and recovered;
- how logical capabilities collaborate.

`02` must preserve these product requirements:

- Broad Acquisition is part of the V0.1 product;
- a new Product Seed must not require developer-prepared product-specific Raw data;
- research is repeatable;
- previous results are recoverable;
- partial evidence is visible;
- V0.1 remains Broad-only.

### 28.2 Handoff to `03_DATA_AND_PROCESSING_CONTRACTS.md`

`03` owns the data and processing truth needed to produce the approved business output, including:

- Evidence and provenance contracts;
- D1-D6 processing contracts;
- Concept formation and type-assignment rules;
- recurrence and breadth semantics;
- source-specific support semantics;
- missingness representation;
- the data contract behind representative expressions and supporting evidence.

`03` must preserve these product requirements:

- the five approved Concept Types;
- inspectable and explainable Concepts;
- transparent heterogeneous evidence;
- no universal score;
- operator context does not create evidence weighting.

### 28.3 Handoff to `04_WEB_OPERATOR_WORKBENCH_SPEC.md`

`04` owns the operator interaction specification, including:

- how an operator provides Product Seed and Market;
- how the research experience communicates progress and outcomes;
- how Concepts and evidence are presented;
- how partial evidence is disclosed;
- how human review is performed;
- how previous research is recovered;
- how optional export fits around the primary Web surface.

`04` must preserve these product requirements:

- Web is the primary product surface;
- the minimum business input remains simple;
- Concepts are understandable and evidence-backed;
- human review remains available;
- partial evidence is not hidden;
- the interface does not create false certainty through a universal score.

### 28.4 Handoff to `05_VALIDATION_AND_ACCEPTANCE_PLAN.md`

`05` owns the validation and acceptance approach, including:

- the detailed Golden Seed reference;
- validation rounds and scenarios;
- additional Product Seed validation;
- operator feedback and acceptance;
- quality measures and thresholds;
- repeatability and generalization checks;
- business acceptance and V0.1 exit criteria.

`05` must validate the complete Product Success Definition in Section 25 without expanding the approved V0.1 scope.

---

## 29. Approved V0.1 Business/Product Baseline Summary

The approved baseline is:

```text
Product
= repeatable internal Broad Market Concept Discovery Web tool

Minimum Input
= Product Seed + Market

Primary Output
= classified, reviewable, explainable, evidence-backed Market Concepts

Concept Taxonomy
= USE_CASE
 + SELLING_POINT
 + PAIN_POINT
 + PRODUCT_FORM
 + USER_QUESTION

Research Boundary
= Broad-only V0.1

Broad Acquisition
= inside the product requirement
 - not designed in this document

Product Principles
= Human-in-the-loop
 + Explainability
 + No Universal Score
 + Web Primary Surface
 + Repeatability and Recoverability
 + Partial-evidence Transparency

Operator Contexts
= Amazon operators
 + Temu operators
 - not evidence-source weights

Golden Seed
= Steam Cleaner / US
 - not a hard-coded product boundary

External Boundaries
= Yingdao Deep Research: parallel and independent
 + Future Track B: document-only and frozen
 + Ecommerce AI OS: zero required runtime dependency
```

Any later document, design, validation plan, architecture, or implementation must remain consistent with this baseline or explicitly return to Business/Product review before changing it.
