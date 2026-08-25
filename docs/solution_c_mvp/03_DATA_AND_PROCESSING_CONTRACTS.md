# Solution C MVP - Data and Processing Contracts V0.1

> **Status:** C3 REVIEWED / CURRENT AUTHORITATIVE BASELINE
>
> **Authority:** Solution C data semantics, D1-D6 processing contracts, missingness, and Concept traceability
>
> **Upstream factual authority:** docs/11_PHASE1_MULTI_SOURCE_EVIDENCE_CONSOLIDATION_AND_DATA_REALITY_MODEL.md
>
> **Business authority:** 01_BUSINESS_AND_PRODUCT_BASELINE.md
>
> **Logical capability authority:** 02_SYSTEM_CAPABILITY_DESIGN.md
>
> **Historical migration source:** docs/13_SOLUTION_C_OPERATOR_MVP.md

---

## 1. Purpose and Authority

This document formally owns the data and business-processing truth that transforms preserved Broad Evidence into reviewable Solution C Concepts.

It freezes:

- Raw versus Prepared Evidence;
- evidence classes and Evidence Unit identity;
- provenance;
- D1 through D6;
- recurrence and Source Coverage semantics;
- missingness and partial-evidence semantics;
- Candidate Concept versus Accepted Concept;
- Concept-to-Raw traceability;
- preservation of machine proposals after operator correction.

This is a logical data/processing contract. It is not:

- a database, table, object, class, or serialization schema;
- a Provider acquisition implementation;
- a Web UI specification;
- a software package or API design;
- an NLP, embedding, LLM, or model architecture;
- a universal ranking or opportunity-scoring design;
- a Deep Research contract.

## 2. Evidence Lifecycle

The authoritative V0.1 data lifecycle is:

~~~mermaid
flowchart LR
    RAW["Raw Evidence"]
    PREP["Prepared Evidence"]
    EU["Evidence Units"]
    PC["Phrase Candidates"]
    CC["Candidate Concepts"]
    AC["Accepted Concepts"]
    OUT["Evidence-backed Result"]

    RAW --> PREP --> EU --> PC --> CC
    CC --> AC --> OUT
    OUT -. trace .-> RAW
~~~

These stages are distinguishable even if a future implementation stores them together.

| Stage | Meaning | Must preserve |
| --- | --- | --- |
| Raw Evidence | Provider-returned response and acquisition facts as observed | Original structure, acquisition context, Raw reference |
| Prepared Evidence | Deterministically extracted and minimally normalized business evidence | Original wording, evidence class, source identity, missingness, provenance |
| Evidence Unit | A source-native distinct business object used for recurrence breadth | Unit identity, platform family, evidence subtype |
| Phrase Candidate | A provider-native expression or transparent lexical candidate | Candidate text, span/method, originating Evidence Unit |
| Candidate Concept | Machine/rule-assisted market-direction proposal | Original Candidate Label, Suggested Type, mappings, recurrence, evidence |
| Accepted Concept | Candidate Concept accepted or corrected through Human Review | Operator label/type, review decision, unchanged candidate and evidence trace |

Candidate Concept and Accepted Concept are not synonyms. Machine processing produces Candidate Concepts. Human Review is required before a Concept becomes Accepted.

## 3. Raw Evidence Contract

Raw Evidence is the preserved Provider observation for one Research Run and acquisition attempt.

Raw must:

- remain independently associated with its Research Run;
- preserve the Provider response without transformation by D1-D6;
- remain recoverable for reproducibility, audit, reprocessing, and explanation;
- retain acquisition context even for successful-empty or failed outcomes;
- never be overwritten by Prepared Evidence, processing output, or Human Review;
- remain independent across repeated Runs for the same Product Seed.

Raw is not guaranteed to contain every field, a positive result, a stable schema across all items, or complete market coverage.

## 4. Prepared Evidence Contract

Prepared Evidence is the minimum deterministic interpretation needed for D1-D6. It may:

- extract business-relevant fields;
- normalize Unicode, case, whitespace, and safe formatting for comparison;
- retain both original wording and prepared wording;
- identify evidence class and subtype;
- attach source-native identity and provenance;
- retain time, market/region context, and source-specific metrics under their original semantics;
- record missingness explicitly.

Prepared Evidence must not:

- replace or rewrite Raw;
- erase original wording;
- silently remove numbers, units, negation, authorship, or source semantics;
- equate unlike metrics;
- claim cross-platform entity identity without evidence;
- collapse all text into an unexplained text bag.

Prepared wording supports transparent comparison. Original wording remains the evidence shown for explanation.

## 5. Evidence Classes

V0.1 must retain at least these business evidence classes:

| Evidence class | Representative evidence | Meaning boundary |
| --- | --- | --- |
| Query Expression | Autocomplete, suggestions, related searches/queries, refinements, questions | Search-like language under a named source subtype; not search volume |
| Product Expression | Product/listing titles and market-facing product language | Seller/retailer expression or product-market surface; not validated claim |
| Content Expression | Social title, caption, description, keyword, chapter | Creator/editorial framing; not automatically consumer experience |
| Consumer Voice | Product review or public social comment body | Public feedback with source subtype; not a common trust level or representative population |
| Trend Context | Trends Top, Rising, and Timeseries | Source-bound relative context; not universal demand |

Consumer Voice must preserve at least the distinction between:

- Product Review;
- Consumer Comment.

Likewise, seller claim, creator claim, editorial evaluation, and consumer experience must remain distinguishable even if they support the same Concept.

Source-specific public metrics may contextualize evidence, but they are not an additional universal evidence class and are never normalized into a common score.

## 6. Provenance Contract

Every important Prepared Evidence item, Phrase Candidate, Candidate Concept support mapping, and Accepted Concept must be traceable to Raw.

The minimum business provenance must answer:

- platform family;
- Provider or acquisition method;
- capability/endpoint or equivalent source operation;
- Product Seed, query, target, ASIN, or selected source item as applicable;
- source-native identity where available;
- collection time;
- Raw source reference;
- original field path or equivalent source location;
- original wording.

Provenance does not require credentials, authenticated links, signed media URLs, or sensitive Provider metadata to be exposed to operators.

The minimum trace invariant is:

~~~text
Accepted Concept
-> Candidate Concept
-> Phrase Candidate
-> Evidence Unit
-> Raw Evidence
~~~

An Accepted Concept may have multiple branches through this trace. Every displayed representative expression and evidence example must follow at least one valid branch.

## 7. Evidence Unit Identity

### 7.1 Frozen definition

An Evidence Unit is a **source-native distinct business object**.

The V0.1 counting units are:

| Business object | Evidence Unit rule |
| --- | --- |
| Query Expression | One distinct source-native query-expression object |
| Product Listing | One distinct source-native listing object |
| Content Item | One distinct source-native post, Reel, video, Short, or equivalent item |
| Product Review | One distinct source-native individual review object |
| Consumer Comment | One distinct source-native individual comment object |

The Evidence Unit is not a JSON file, endpoint call, sentence, token, n-gram, Concept, or platform family.

### 7.2 Identity duplicate rule

If the same source-native business object is observed more than once in the same Research Run, identity duplication must not create multiple Evidence Units.

Examples:

- the same TikTok content ID returned twice remains one Content Item Evidence Unit;
- the same Amazon listing identity repeated in one response remains one Product Listing Evidence Unit;
- the same comment identity encountered through two fields remains one Consumer Comment Evidence Unit.

Where a stable native ID does not exist, a source-scoped, inspectable identity rule may be used. It must not claim global or cross-platform identity.

### 7.3 Same text, different entity rule

Different source-native entities remain different Evidence Units even when their text is identical.

Examples:

- two distinct TikTok posts with the same caption are two Content Item Evidence Units;
- two distinct comments saying “need this” are two Consumer Comment Evidence Units;
- an Amazon suggestion and a Google suggestion with the same phrase are separate Query Expression Evidence Units.

Text equality is not entity identity.

### 7.4 Within-unit recurrence

A Concept or Phrase Candidate may occur multiple times inside one Evidence Unit:

- Raw Occurrence Count may increase for each valid occurrence;
- Evidence Unit Count increases by at most one for that Unit.

## 8. Source Coverage and Per-source Support

Source Coverage counts distinct **platform families**, not endpoints:

~~~text
Amazon / Google / TikTok / Instagram / YouTube
~~~

For one Concept:

- Source Coverage is the number of platform families with at least one supporting Evidence Unit;
- Per-source Support is the Evidence Unit Count within each platform family;
- endpoint diversity may remain provenance detail but does not increase Source Coverage;
- Amazon Search + Amazon Autocomplete still contribute at most one Amazon family to Source Coverage;
- Google Search + Autocomplete + Trends still contribute at most one Google family.

Run-level Source Coverage COMPLETE/PARTIAL in 02 and Concept-level numeric Source Coverage are related but different:

- Run-level coverage says whether required platform families successfully contributed according to the acquisition contract;
- Concept-level coverage says how many platform families support that Concept.

A Run can be COMPLETE while an individual Concept has Source Coverage = 1.

## 9. D1 - Evidence Unit and Recurrence Base

> **Status:** FROZEN FOR V0.1

D1 computes transparent recurrence facts without ranking or interpreting business value.

For each Phrase Candidate and Candidate Concept, D1 supports:

### 9.1 Raw Occurrence Count

The number of valid textual matches in the current Evidence Corpus.

Raw Occurrence Count is descriptive. Long text or repetition inside one Unit may inflate it; therefore it is not sufficient by itself.

### 9.2 Evidence Unit Count

The number of distinct Evidence Units that support the Phrase Candidate or Concept. A Unit contributes at most one to this count even if the wording appears repeatedly inside it.

### 9.3 Source Coverage

The number of distinct supporting platform families under Section 8.

### 9.4 Per-source Support

The Evidence Unit Count for Amazon, Google, TikTok, Instagram, and YouTube separately.

### 9.5 Concept-level overlapping-span rule

When overlapping or nested n-grams generated from the **same original text span** map to the same Candidate Concept, they must not multiply Concept-level Raw Occurrence Count.

Example:

~~~text
Original span: steam cleaner for car
Generated candidates:
- cleaner for car
- steam cleaner for car

Both map to Candidate Concept: Car Cleaning
~~~

At Concept level, that single original support span contributes one Raw occurrence for Car Cleaning, not two.

This rule prevents candidate-generation mechanics from inflating Concept recurrence. Separate non-overlapping occurrences in the same Evidence Unit may each count as Raw occurrences, while Evidence Unit Count still increases by at most one.

## 10. D2 - Phrase Candidate Generation

> **Status:** FROZEN FOR V0.1
>
> **Method:** HYBRID_NATIVE_PLUS_LEXICAL_BASELINE

D2 has two transparent channels.

### 10.1 Provider-native expressions

Complete Provider-returned expressions remain complete Phrase Candidates:

- Autocomplete;
- Suggestions;
- Related Queries/Searches;
- Refinements;
- Questions;
- Trends Related Queries.

Their primary business representation is the complete source-native expression, not isolated words.

### 10.2 Free-text lexical candidates

From product and social free text, reviews, and comments, V0.1 may generate:

- Word Candidates;
- contiguous 2-grams;
- contiguous 3-grams;
- contiguous 4-grams;
- contiguous 5-grams.

Local word order and meaning-changing terms such as no, not, without, and for must remain available.

D2 must not:

- perform semantic merge or Concept formation;
- assign the final Concept Type;
- remove terms merely because they are low frequency;
- use embedding, clustering, or autonomous LLM extraction as the primary method;
- erase the original phrase span or provenance.

Every Phrase Candidate retains candidate text, prepared text, extraction method, original span reference, Evidence Unit, evidence class/subtype, source, and Raw provenance.

## 11. D3 - Seed-aware Candidate Suppression

> **Status:** FROZEN FOR V0.1
>
> **Policy:** SEED_AWARE_CONTEXT_PRESERVING_SUPPRESSION

D3 assigns a Candidate-level business role:

| Role | Meaning |
| --- | --- |
| CONTEXT_ONLY | Needed for context but weak as a standalone operator Concept, such as the seed/category wording |
| GENERIC_NOISE | Filler, CTA, or generic expression with little value for the five MVP types |
| BUSINESS_CANDIDATE | Potential operator-value Candidate that may continue into D4 |

D3 is not token deletion or Raw cleaning.

The full phrase steam cleaner for car remains intact even if steam cleaner alone is CONTEXT_ONLY. Negation and relation words remain in phrases such as not safe for leather and without harsh chemicals.

The Product Seed may have a small, human-inspectable Seed Context Set. It must remain product-specific and must not become a hidden global stopword ontology.

Low frequency alone is not a valid reason to delete a Candidate. Suppressed Candidates may retain D1 statistical facts for inspection and audit.

## 12. D4 - Candidate Concept Formation and Mapping

> **Status:** FROZEN FOR V0.1
>
> **Policy:** CONSERVATIVE_HUMAN_REVIEWED_CONCEPT_MAPPING

D4 forms Candidate Concepts and maps Phrase Candidates to them.

Phrase Candidate and Candidate Concept are different:

~~~text
Phrase Candidate: steam cleaner for car
Candidate Concept: Car Cleaning
~~~

Mapping may be many-to-many:

- several Phrase Candidates may support one Candidate Concept;
- one Phrase Candidate may support several Candidate Concepts with different business meanings.

The conceptual relation vocabulary is:

| Relation | Default D4 behavior |
| --- | --- |
| SAME_CONCEPT | Eligible for confident mapping to the same Candidate Concept |
| PARENT_CHILD | Preserve separately unless reviewed |
| RELATED | Do not merge by default |
| DISTINCT | Keep separate |
| UNCERTAIN | Require Human Review |

V0.1 prefers under-merging to information-destroying over-merging. Operator-action equivalence, not string similarity alone, is the central business judgment.

Machine/rule assistance may suggest lexical variants and groups. It does not autonomously create an Accepted Concept.

Every Candidate Concept preserves:

- original Candidate Label;
- mapped Phrase Candidates;
- relation judgments where relevant;
- supporting Evidence Units;
- D1 recurrence facts;
- Suggested Type;
- representative expressions and representative evidence;
- full provenance trace.

## 13. D5 - Suggested and Accepted Concept Type

> **Status:** FROZEN FOR V0.1
>
> **Policy:** HUMAN_REVIEWED_SINGLE_PRIMARY_BUSINESS_ROLE

The five formal V0.1 types are:

| Type | Business meaning |
| --- | --- |
| USE_CASE | Where or for what task the product is used |
| SELLING_POINT | Claimed or perceived reason the product is useful or attractive |
| PAIN_POINT | Problem, difficulty, dissatisfaction, or inconvenience addressed |
| PRODUCT_FORM | Recurring form, configuration, structure, or physical design |
| USER_QUESTION | Explicit uncertainty, suitability question, objection, or confirmation need |

A Candidate Concept has a Suggested Type. An Accepted Concept has exactly one human-confirmed Primary Type.

A Phrase Candidate may support multiple atomic Candidate Concepts. A single Accepted Concept must not carry multiple Primary Types merely because the original phrase is ambiguous.

If a Candidate cannot be reliably typed, it may remain unresolved or require type review; V0.1 does not create a sixth formal type automatically.

## 14. Human Review and Accepted Concepts

Human Review is required for acceptance.

| Action | Accepted-data effect | Preservation invariant |
| --- | --- | --- |
| KEEP | Candidate is accepted with its current label/type | Original Candidate remains |
| REJECT | Candidate is not accepted for operator use | Candidate, evidence, and trace remain |
| RENAME | Operator label becomes the accepted display label | Original Candidate Label remains |
| CHANGE TYPE | Operator-confirmed type becomes Primary Type | Suggested Type remains |

REJECT does not delete evidence. RENAME does not rewrite the machine Candidate Label. CHANGE TYPE does not erase the Suggested Type.

The review record is an overlay of operator judgment on immutable machine/evidence history. A later operator decision must remain distinguishable from what D4/D5 originally proposed.

MERGE, SPLIT, and NEEDS_FOLLOW_UP may extend this contract later but are not required to complete the initial walking slice.

## 15. D6 - Transparent Recurrence Presentation

> **Status:** FROZEN FOR V0.1
>
> **Policy:** TRANSPARENT_MULTI_MEASURE_RECURRENCE_PRESENTATION

D6 exposes separate facts:

- Evidence Unit Count;
- Source Coverage;
- Per-source Support;
- Raw Occurrence Count;
- Trend Context when traceable.

The default Concept order is:

1. Evidence Unit Count descending;
2. Source Coverage descending;
3. Raw Occurrence Count descending.

This is a table order over transparent corpus facts, not a universal market ranking.

Trend Context remains source-specific and separate. Google Trends Top, Rising, and Timeseries values must not be converted into a common score or added to counts.

V0.1 prohibits:

- Opportunity Score;
- Market Score;
- Demand Score;
- Universal Popularity Score;
- Final Composite Score;
- source multipliers or evidence-type weights;
- interpreting corpus recurrence as market demand.

HIGH/MEDIUM/LOW Frequency Level remains optional and deferred until evidence supports thresholds. No guessed threshold is part of the current contract.

## 16. Missingness Contract

Phase 1 missingness meanings remain distinct and must not collapse into an unexplained null.

| Missingness state | Meaning | Example |
| --- | --- | --- |
| MISSING_FIELD | Field absent from this response or item | Conditional title/rating field absent |
| EMPTY_VALUE | Field/container returned but contains no usable value | Empty transcript or description |
| NOT_RETURNED_BY_ENDPOINT | Current capability does not expose the field | Search result lacks comment bodies |
| NOT_APPLICABLE | The concept does not apply to this evidence object | Pagination for a transcript response |
| NOT_YET_REQUESTED | Capability may exist but was not acquired in this Run/profile | Deep comment/transcript endpoint not called |
| CONDITIONAL_CAPABILITY | Presence depends on query, entity, or response | Product/search sections vary |
| PROVIDER_NEGATIVE_RESULT | Request contract completed but Provider reported no positive object | Source-native not-found result |
| PARTIAL_OBSERVATION | Provider explicitly marks the observation incomplete | Partial final Trends point |

SUCCEEDED_EMPTY is an acquisition outcome, not a substitute for all field-level missingness states.

Missing evidence must not become false zero:

- absent views do not mean zero views;
- unavailable comments do not mean zero consumer interest;
- missing Trend Context does not mean no trend;
- a failed platform family does not mean the Concept has zero support there.

## 17. Partial Evidence Contract

Processing may produce a valid result from partial source coverage, but it must:

- use only actually available and processable evidence;
- retain the Run-level PARTIAL coverage context;
- identify failed, successful-empty, and available platform families;
- avoid imputing support for missing sources;
- avoid comparing a partial Run as though it were a complete observation;
- keep Concept-level counts scoped to the current collected corpus.

Concept-level Source Coverage is never adjusted upward for expected but missing sources.

## 18. Representative Expressions and Evidence

Each Candidate/Accepted Concept should preserve a small set of representative original expressions, normally 3-5 where available.

Selection should favor:

- clear operator-readable wording;
- distinct variants rather than duplicates;
- different useful source contexts where available;
- expressions with complete traceability.

Representative Evidence must expose:

- evidence type/subtype;
- platform family;
- original wording;
- enough provenance reference to locate the source observation.

Representative selection does not change counts and must not hide contradictory, partial, or source-limited context.

## 19. Data Invariants

1. Raw and Prepared Evidence are distinct; Prepared never overwrites Raw.
2. Evidence class, evidence subtype, source, identity, original wording, and provenance survive preparation.
3. An Evidence Unit is a source-native distinct business object.
4. Identity duplicates do not multiply Evidence Unit Count.
5. Different entities with identical text remain separate Evidence Units.
6. Source Coverage counts platform families, not endpoints.
7. Same-span overlapping/nested n-grams mapping to one Concept do not multiply Concept Raw Occurrence Count.
8. Phrase Candidate != Candidate Concept != Accepted Concept.
9. Human Review is required for Accepted Concept status.
10. REJECT never deletes evidence.
11. RENAME preserves Original Candidate Label.
12. CHANGE TYPE preserves Suggested Type.
13. Missingness meanings do not collapse into null or false zero.
14. Recurrence and Trend remain separate source-aware facts.
15. No universal score or source weighting exists.
16. Every Accepted Concept traces to Candidate Concept, Phrase Candidate, Evidence Unit, and Raw Evidence.

## 20. Responsibility Handoff

- 02_SYSTEM_CAPABILITY_DESIGN.md owns when acquisition, preservation, processing, result assembly, review, and history capabilities operate.
- 04_WEB_OPERATOR_WORKBENCH_SPEC.md may display only fields whose semantics are defined here and must preserve the Candidate/Accepted and missingness boundaries.
- 05_VALIDATION_AND_ACCEPTANCE_PLAN.md must verify D1-D6, Raw immutability, identity counting, platform-family coverage, same-span de-duplication, Human Review preservation, and end-to-end traceability.
- Future Software Architecture may encode these contracts only after C6 passes; it must not silently redefine them as implementation conveniences.
