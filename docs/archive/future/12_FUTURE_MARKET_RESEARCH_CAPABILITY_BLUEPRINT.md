# Future Market Research Capability Blueprint V0.1

> **Status:** `FUTURE BLUEPRINT / DOCUMENT-ONLY / FROZEN`<br>
> **Track:** `Future Track B`<br>
> **Current implementation status:** `NOT AUTHORIZED`<br>
> **Future destination:** Candidate input for future Ecommerce AI OS evolution<br>
> **Current delivery priority:** Solution C Operator MVP<br>
> **Deep research experiment:** Yingdao Deep Research runs independently in parallel<br>
>
> This document is not the current implementation baseline.
> It preserves the current system-level business understanding so that the ideas are not lost while near-term work focuses on operator delivery.

---

## 1. Purpose

Phase 1 has completed the representative multi-source Data Reality investigation.

The current project has observed 28 current-product Raw responses across Amazon, Google, TikTok, Instagram, and YouTube, and has established the major evidence-object, provenance, missingness, metric, time, region, identity, and source-boundary facts required before later system design. fileciteturn15file0L5-L17

Phase 1 has also concluded:

- `PHASE 1 CLOSED`;
- no architecture-blocking data-reality gap is currently observed;
- deeper pages, larger review/comment corpora, YouTube transcript/comment validation, and other deeper acquisition remain optional or later validation work rather than prerequisites for MVP design. fileciteturn15file0L449-L480

This document does **not** continue Phase 1.

Its purpose is only to freeze the current long-term understanding of a future:

> **Market Research Capability**

that may later become part of Ecommerce AI OS.

---

## 2. Current Decision

The project is temporarily split into three independent tracks:

```mermaid
flowchart TD
    P1["Phase 1 Data Reality<br/>CLOSED"]

    P1 --> A["Current Track<br/>Solution C Operator MVP"]
    P1 --> B["Future Track B<br/>Market Research Capability Blueprint"]
    P1 --> C["Parallel Experiment<br/>Yingdao Deep Research"]

    A --> A1["Deliver operator-usable Concept output"]
    A1 --> A2["Collect real operator feedback"]

    B --> B1["Document only"]
    B1 --> B2["Frozen until future integration decision"]

    C --> C1["Validate Deep Research value"]
    C1 --> C2["Validate Yingdao acquisition capability"]

    A2 -. future factual input .-> B
    C2 -. future factual input .-> B

    B -. future only .-> OS["Ecommerce AI OS"]
Current priority
Solution C Operator MVP
Parallel work
Yingdao Deep Research Experiment
Future Track B
DOCUMENT ONLY / FROZEN
Ecommerce AI OS integration
DEFERRED
3. Future Capability Positioning
The future capability is provisionally defined as:
A reusable product-market research capability that can perform broad discovery, deep investigation, or both; preserve evidence provenance; form market concepts; and provide operator-usable research outputs.

It is not currently defined as:
- an Amazon-only tool;
- a Temu-only tool;
- a keyword-frequency-only tool;
- an API aggregation product;
- an Yingdao automation product;
- an Agent;
- an autonomous product-decision system.
Amazon, Temu, TikTok Shop, or other operator contexts are future consumers of the capability rather than the definition of the capability itself.
4. Future High-Level Business Model
```mermaid
flowchart TD
    T["Research Task"]

    T --> F["Common Research Foundation"]

    F --> B["Broad Research Capability"]
    F --> D["Deep Research Capability"]

    B --> BE["Broad Evidence"]
    D --> DE["Deep Evidence"]

    BE --> E["Unified Evidence Layer"]
    DE --> E

    E --> C["Concept Layer"]

    C --> O["Operator-facing Research Output"]

    C -. "Need broader validation" .-> B
    C -. "Need deeper investigation" .-> D

    O --> AM["Amazon Operator Workflow"]
    O --> TM["Temu Operator Workflow"]
    O --> OT["Other Future Workflow"]
```
The diagram is conceptual only.
It does not define:
- services;
- databases;
- runtime architecture;
- queues;
- agents;
- APIs;
- deployment topology.
5. Broad and Deep Are Peer Capabilities
Broad Research and Deep Research must not be frozen as a mandatory linear pipeline.
The future capability should be able to support at least:
Broad Only

Deep Only

Broad + Deep in Parallel

Broad -> Deep

Deep -> Broad
Broad Research
Broad is intended to answer questions such as:
- What demand expressions repeatedly appear?
- What use cases exist?
- What selling points exist?
- What pain points exist?
- What product forms exist?
- What questions or objections appear?
- What signals recur across multiple market sources?
- What new candidate directions deserve attention?
Broad emphasizes:
breadth, diversity, representative coverage, and candidate discovery.

Deep Research
Deep is intended to investigate an already defined:
- product;
- competitor;
- concept;
- query;
- market question;
- uncertainty.
Deep may investigate:
- more products;
- more listings;
- larger review corpora;
- deeper comment/reply chains;
- parameters/specifications;
- competitor differences;
- user complaints;
- objections;
- supply structure;
- additional evidence around one Concept.
Deep emphasizes:
depth, validation, explanation, and uncertainty reduction.

Relationship
Broad may produce a Concept that deserves Deep Research.
Deep may discover a new Concept that should be returned to Broad for wider market validation.
Therefore the future relationship is a research loop rather than a mandatory one-way pipeline.
6. Common Research Foundation
Broad and Deep should eventually share a common evidence language.
Phase 1 has already established conceptual evidence objects including:
- ProductSeed
- QueryExpression
- RelatedQuery
- TrendSignal
- DiscoveryResult
- ProductListing
- ProductDetail
- ProductExpression
- ContentItem
- ContentExpression
- Transcript
- ConsumerComment
- ProductReview
- PublicMetric
- TemporalContext
- RegionContext
- PaginationState
- SourceIdentity
- EvidenceProvenance
These are conceptual evidence categories, not database tables or implementation classes.
Future Broad and Deep implementations should not create incompatible evidence worlds.
For example:
API Review Data
and:
Yingdao Review Data
should ultimately be interpretable under the same business concept:
ProductReview Evidence
while still preserving acquisition provenance.
7. Provenance Is a Shared Invariant
Regardless of whether evidence originates from:
- official API;
- third-party API;
- Yingdao;
- browser automation;
- future self-built scraper;
important evidence should eventually remain traceable to its acquisition origin.
Phase 1 established that future evidence should be able to preserve at least:
- platform;
- provider / acquisition method;
- capability or endpoint;
- query / seed / target;
- source-native identity where available;
- collection time;
- Raw source reference;
- original field path or equivalent source location.
This is a business traceability requirement.
This document does not define an Evidence Database.
8. Acquisition Tools Are Independent From Research Strategy
The following distinction is frozen:
Broad / Deep = How to Research

while:
API / Yingdao / Browser / Scraper = How to Acquire

Therefore the following mappings are invalid assumptions:
Broad = API

Deep = Yingdao
Both Broad and Deep may use any acquisition method.
Examples:
Broad Amazon Search
-> Third-party API may be suitable

Deep Amazon Product Detail
-> API may still be sufficient

Deep large Review corpus
-> Yingdao / Browser may be more suitable

Broad Temu discovery
-> Yingdao may be required if no suitable API exists
The choice of acquisition method should eventually depend on requirements such as:
- required fields;
- coverage;
- pagination;
- cost;
- speed;
- stability;
- region support;
- interaction complexity;
- maintenance cost;
- account/compliance risk.
No automated Acquisition Router is authorized in the current project.
9. Future Acquisition Methods
Future Market Research may use a hybrid acquisition model:
```mermaid
flowchart LR
    R["Broad / Deep Research Requirement"]

    R --> A["Official API"]
    R --> B["Third-party API"]
    R --> C["Yingdao / RPA"]
    R --> D["Browser Automation"]
    R --> E["Self-built Scraper"]

    A --> RAW["Raw Evidence"]
    B --> RAW
    C --> RAW
    D --> RAW
    E --> RAW

    RAW --> UE["Unified Evidence"]
```
The acquisition technology should remain replaceable.
No Provider implementation architecture is frozen here.
10. Future Concept Layer
The common business value is expected to emerge above the acquisition layer.
Candidate Concept types currently include:
- Use Case / 使用场景
- Selling Point / 卖点
- Pain Point / 痛点
- Product Form / 产品形态
- User Question / 用户问题
- Objection / 异议
This taxonomy remains candidate-only.
Phase 1 explicitly did not approve a final ontology.
A future Concept may need to preserve:
- concept label;
- concept type;
- representative expressions;
- supporting evidence;
- source diversity;
- evidence subtype;
- trend context where available;
- uncertainty;
- traceability to Raw Evidence.
No final Concept schema is approved in this document.
11. Operator Context Is Separate From Evidence Sources
Another frozen distinction is:
Who uses the system
is different from
Where evidence comes from.

For example:
Amazon Operator
is an Operator Context.
Meanwhile:
Amazon Search / Product / Reviews
are Evidence Sources.
The fact that Amazon operators may represent a larger share of internal system usage does not imply:
Amazon Evidence Weight = 70%
It does not imply:
- 70% of Raw data should come from Amazon;
- Amazon metrics receive a fixed 0.7 multiplier;
- other evidence sources share the remaining 30%;
- Amazon automatically dominates Concept ranking.
Internal usage share may later influence:
- product roadmap priority;
- workflow priority;
- UI priority;
- platform-specific output priority.
It is not currently an evidence-scoring rule.
12. Platform Application Layer
The common Market Research capability should eventually produce a platform-neutral research result before platform-specific use.
Conceptually:
```mermaid
flowchart TD
    C["Common Market Concept Output"]

    C --> A["Amazon Operator"]
    C --> T["Temu Operator"]
    C --> X["Other Operator"]

    A --> AO["Amazon-specific actions<br/>TBD"]
    T --> TO["Temu-specific actions"]
    X --> XO["Future actions"]

    TO --> T1["Query generation"]
    TO --> T2["Supply validation"]
    TO --> T3["Homogeneity / saturation analysis"]
```
The exact Amazon workflow is not yet sufficiently defined and remains TBD.
Temu supply/homogeneity validation remains outside the current Solution C MVP unless separately authorized.
13. Future Research Output
The future common output is expected to center on Evidence-backed Concepts rather than provider-specific JSON.
A conceptual example:
Concept Type	Concept	Representative Expressions	Frequency / Coverage	Supporting Evidence	Trend Context	Unknowns
Use Case	Car Cleaning	steam cleaner for car / car interior	TBD	multi-source	source-specific	supply unknown
Pain Point	Grease Removal	grease / stubborn stain	TBD	product + social	TBD	conversion unknown
Selling Point	Chemical-Free	just water / no chemicals	TBD	multi-source	TBD	claim validation unknown


This is not the current output contract.
The current Solution C Operator MVP will separately validate what operators actually need.
14. Relationship to Solution C Operator MVP
Solution C Operator MVP is the active current delivery track.
Its purpose is to test whether operators obtain practical value from a much smaller Broad-oriented output centered on:
- high-frequency expressions;
- candidate Concepts;
- Concept classification;
- representative phrases;
- basic evidence/source visibility.
The future Blueprint must not force Solution C MVP to implement:
- Deep Research;
- generic orchestration;
- Provider routing;
- autonomous research;
- full semantic architecture;
- Ecommerce AI OS integration.
Instead:
Solution C real operator feedback
        ↓
future evidence
        ↓
may revise this Blueprint
Therefore this Blueprint is explicitly subordinate to future business validation.
15. Relationship to Yingdao Deep Research Experiment
Yingdao Deep Research is a parallel experimental track.
Its purpose is not to build the final Deep system.
It should establish facts such as:
- what deep evidence Yingdao can reliably acquire;
- which pages/interactions it can automate;
- which fields are available;
- pagination behavior;
- stability;
- execution cost/time;
- operational intervention requirements;
- what information Deep adds beyond Broad.
Expected future output from the experiment should include:
Acquisition Capability Facts

Reliability Facts

Raw Samples

Incremental Business Value
Its results may update the future Deep capability boundary.
Yingdao does not define the future Market Research architecture.
16. Relationship to Ecommerce AI OS
Ecommerce AI OS integration is explicitly:
DEFERRED

Current reality:
- Ecommerce AI OS is still completing its first vertical slice;
- the Market Research business capability is still being validated independently;
- merging the two projects now would introduce premature coupling.
Therefore the current Market Research project must have:
0 required runtime dependency
on Ecommerce AI OS.
This document does not design:
- Agent;
- Planner;
- Memory;
- Event Bus;
- Knowledge Graph;
- Workflow Engine;
- generic Provider Runtime;
- generic Task Runtime;
- generic Evidence persistence;
- OS integration adapters.
A future integration audit should happen only after both conditions are true:
A. Ecommerce AI OS first usable slice is stable

AND

B. Market Research MVP has real operator validation
Only then should the project decide whether Market Research becomes:
- an upgrade to an existing Research slice;
- a later vertical slice;
- a domain capability hosted by the OS;
- or another integration form.
No decision is frozen today.
17. Explicit Non-goals of Future Track B
Future Track B currently does not authorize:
- system implementation;
- source integration;
- API calls;
- Yingdao integration;
- database design;
- schema implementation;
- Provider Registry;
- Acquisition Router;
- Task Runtime;
- Workflow Engine;
- automatic Deep triggering;
- final Concept ontology;
- final NLP/LLM/embedding solution;
- ranking formula;
- universal opportunity score;
- autonomous GO / NO-GO decisions;
- Ecommerce AI OS integration.
18. What Is Frozen
The following conceptual conclusions are frozen as the current Future Blueprint:
1. Market Research is a reusable business capability, not a single-platform scraper.
2. Broad and Deep are peer Research Capabilities.
3. Broad and Deep may run independently, sequentially, or in parallel.
4. Broad may trigger Deep.
5. Deep may produce new candidates for Broad validation.
6. Broad and Deep should eventually share an Evidence / Concept language.
7. API, Yingdao, Browser Automation, and future Scrapers are acquisition methods, not research strategies.
8. Acquisition methods should remain replaceable.
9. Evidence provenance must survive acquisition and later processing.
10. Amazon / Temu are Operator Contexts and application workflows, not fixed evidence weights.
11. Solution C Operator MVP is the current delivery priority.
12. Yingdao Deep Research is an independent parallel experiment.
13. Ecommerce AI OS integration is deferred.
14. This Blueprint is document-only and must not drive premature infrastructure implementation.
19. What Is Not Frozen
The following remain open:
- exact Broad algorithm;
- exact Deep process;
- exact Broad/Deep contracts;
- final phrase-frequency method;
- final Concept taxonomy;
- semantic normalization method;
- LLM/embedding use;
- ranking method;
- automatic Deep trigger rules;
- Yingdao's long-term role;
- API vs self-built acquisition mix;
- Amazon-specific workflow;
- Temu-specific downstream automation;
- final Market Research architecture;
- final Ecommerce AI OS integration form.
These must be decided from:
Solution C operator evidence
+
Yingdao Deep experiment evidence
+
future Ecommerce AI OS facts
rather than from speculative architecture.
20. Current Project State
Phase 1 — Multi-source Data Reality
CLOSED

Future Track B — Market Research Capability Blueprint
DOCUMENT ONLY / FROZEN

Current Delivery — Solution C Operator MVP
ACTIVE / HIGHEST PRIORITY

Parallel Experiment — Yingdao Deep Research
ACTIVE / DOES NOT BLOCK SOLUTION C

Ecommerce AI OS Integration
DEFERRED
21. Reopen Conditions
Future Track B should only be reopened when at least one of the following produces new factual evidence:
Condition A — Solution C feedback
Operators have used the MVP and reveal important new requirements about:
- Concepts;
- output;
- frequency;
- evidence;
- workflow;
- platform-specific use.
Condition B — Yingdao Deep experiment
Deep research establishes important new facts about:
- acquisition;
- deep evidence;
- incremental business value;
- Broad/Deep interaction.
Condition C — Ecommerce AI OS maturity
The relevant Ecommerce AI OS slice becomes stable enough that a factual integration comparison can be performed.
Before one of these conditions occurs:
Do not continue expanding this Blueprint.

22. Current Next
Future Track B stops here.
Current work moves to:
Solution C Operator MVP

in parallel with:
Yingdao Deep Research Experiment — Round 1

No implementation work is authorized by this Future Blueprint.
