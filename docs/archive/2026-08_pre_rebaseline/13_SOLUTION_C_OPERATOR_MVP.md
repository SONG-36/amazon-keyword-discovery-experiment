# Solution C Operator MVP V0.1

> **Status:** `CURRENT DELIVERY / MVP BUSINESS SPECIFICATION`
>
> **Track:** `Current Active Track`
>
> **Priority:** `HIGHEST`
>
> **Implementation:** `NOT YET AUTHORIZED — BUSINESS CONTRACT REVIEW FIRST`
>
> **Initial business seed:** `Steam Cleaner`
>
> **Initial market:** `US`
>
> **Primary objective:** Build a repeatable operator-facing Broad Market Concept Discovery tool that accepts a Product Seed and Market, acquires the frozen Broad evidence profile, produces traceable Solution C Concepts, and presents them through a Web operator interface.
>
> **Future Track B:** Frozen and not part of current implementation.
>
> **Yingdao Deep Research:** Parallel experiment and not a dependency of this MVP.
>
> **Ecommerce AI OS:** Deferred; zero runtime dependency.

---

## 1. Purpose

Phase 1 has already answered the data-reality question.

The project currently holds representative evidence across Amazon, Google, TikTok, Instagram, and YouTube, and has established the main source, provenance, metric, missingness, time, region, identity, and evidence-object boundaries required before MVP work.

Phase 1 concluded:

- `PHASE 1 CLOSED`;
- Search Demand has strong initial coverage;
- Product Market is sufficient for MVP design;
- Social Content has strong initial coverage;
- Consumer Voice remains partial but is not architecture-blocking;
- no architecture-blocking data-reality gap is currently observed.

The next objective is no longer:

> “What can each API return?”

The current objective has two required validation questions:

**A. Business Transformation**

> Can Broad Evidence be converted into useful classified recurring market Concepts?

**B. Product Repeatability**

> Can an operator independently enter different Product Seeds and repeatedly complete an end-to-end Broad research run without developer-prepared Raw?

Both must be validated for the MVP to succeed. Converting existing evidence once remains useful as a walking slice, but it is not the final product contract.

---

## 2. Business Problem

Current operators do not need Raw provider JSON.

They need a compact answer to questions such as:

- What usage scenarios repeatedly appear around this product?
- What selling points repeatedly appear?
- What pain points repeatedly appear?
- What product forms repeatedly appear?
- What user questions repeatedly appear?
- What expressions represent each direction?
- How often and how broadly does each direction recur?
- Which directions deserve manual follow-up?

The operator has indicated that a classified high-frequency output similar to **Solution C** is a suitable first product direction.

Therefore V0.1 focuses on:

> **Classified recurring market Concepts**

rather than a complex autonomous market-research system.

---

## 3. MVP Product Definition

### Input

Minimum business input:

```text
Product Seed
Market
```

Initial validation:

```text
Product Seed: Steam Cleaner
Market: US
```

`Steam Cleaner` is the **GOLDEN VALIDATION SEED**, not the only supported product.

Optional future context may include:

```text
Operator Context:
Amazon / Temu / Other
```

but Operator Context does not alter the core Concept extraction rules in V0.1.

### Research Run

One operator Analyze action creates one lightweight business concept called a `Research Run`.

A Research Run must minimally identify:

- Run ID;
- Product Seed;
- Market;
- Started At;
- Completed At;
- Status;
- Broad Acquisition Result;
- Raw Evidence Reference;
- Solution C Result;
- Operator Review State.

This is a business/system requirement. A Research Run is not Ecommerce AI OS `TaskRuntime`, and this specification does not define a database table, Python class, ORM, schema, or state-machine implementation.

Concept-level run outcomes may be described as `COMPLETED`, `COMPLETED_WITH_PARTIAL_SOURCES`, or `FAILED`. These are business status descriptions, not a frozen implementation enum.

### Output

The MVP produces an operator-facing Web result containing a classified Concept table and traceable evidence.

Example structure:

```text
Concept Type	Concept	Representative Expressions	Evidence Unit Count	Source Coverage	Frequency Level	Representative Evidence
Use Case	Car Cleaning	steam cleaner for car / car interior / car detailing	TBD	TBD	TBD	traceable examples
Use Case	Couch / Upholstery	couch / sofa / upholstery	TBD	TBD	TBD	traceable examples
Pain Point	Grease Removal	grease / stubborn grease / greasy surface	TBD	TBD	TBD	traceable examples
Selling Point	Chemical-Free	chemical free / just water / no harsh chemicals	TBD	TBD	TBD	traceable examples
Product Form	Handheld	handheld / portable	TBD	TBD	TBD	traceable examples
User Question	Surface Safety	safe on leather? / can I use it on couch?	TBD	TBD	TBD	traceable examples
```

The actual Steam Cleaner values must come from project evidence.
The example above is not a frozen numeric result.

### End-to-end product flow

```mermaid
flowchart LR
    O["Operator"]
    I["Product Seed + Market"]
    RR["Research Run"]
    BA["Broad Acquisition"]
    RAW["Raw Evidence"]
    P["D1-D6 Processing"]
    W["Web Operator Workbench"]
    H["Human Review"]
    S["Saved Research Result"]
    N["Next Product Seed"]

    O --> I --> RR --> BA --> RAW --> P --> W --> H --> S --> N
```

This diagram describes the product loop. The separate processing flow in Section 9 remains the D1-D6 business-processing view; the two diagrams are not one architecture diagram.

4. V0.1 Concept Taxonomy
Status:
FROZEN FOR V0.1

Decision name:
HUMAN_REVIEWED_SINGLE_PRIMARY_BUSINESS_ROLE

Every accepted Solution C V0.1 Concept must have exactly one Primary Type.

For the MVP only, the operator output will use five Concept Types:
4.1 USE_CASE
Where or for what task the product is used.
Examples:
Car Cleaning
Couch / Upholstery Cleaning
Tile & Grout Cleaning
Kitchen Cleaning
4.2 SELLING_POINT
A claimed or perceived reason the product is useful or attractive.
Examples:
Chemical-Free
High Pressure
Fast Cleaning
Multi-Surface
A seller claim, creator claim, and consumer experience must remain distinguishable in underlying evidence.
4.3 PAIN_POINT
A problem the product is intended to solve or a difficulty repeatedly discussed around use.
Examples:
Grease
Stubborn Stains
Odor
Hard-to-Reach Areas
4.4 PRODUCT_FORM
A recurring product-form, configuration, or physical-design direction.
Examples:
Handheld
Portable
Multi-Attachment
Large Tank
4.5 USER_QUESTION
A recurring uncertainty, suitability question, or objection.
Examples:
Is it safe on leather?
Can it clean upholstery?
Does it remove stains?
How long does it heat?
This is an MVP output taxonomy.
It is not the final Market Research ontology and does not modify the candidate taxonomy status of Future Track B.

The five Primary Types remain exactly:
- USE_CASE;
- SELLING_POINT;
- PAIN_POINT;
- PRODUCT_FORM;
- USER_QUESTION.

V0.1 does not add Audience, Feature, Benefit, Surface, Material, Persona, Brand, Occasion, or other formal types. Expansion requires later multi-product business evidence that the five-type MVP taxonomy is materially insufficient.

4.6 Phrase and Concept type multiplicity

A Phrase Candidate may support multiple Concepts with different Primary Types.

Example:
Can I use this handheld steam cleaner on leather seats?

may support:
Handheld → PRODUCT_FORM
Leather Cleaning → USE_CASE
Leather Suitability → USER_QUESTION

Phrase ambiguity does not make a Concept multi-type. One accepted Concept has one Primary Type.

Incorrect:
Handheld → PRODUCT_FORM + SELLING_POINT

Correct:
Handheld → PRODUCT_FORM
Easy to Carry → SELLING_POINT

4.7 Type judgment

Type assignment follows the business meaning of the Concept itself. It does not follow the source platform, evidence subtype, sentence form, or fixed keyword alone.

For example, the comment `Can I clean my couch with this?` may support Couch Cleaning → USE_CASE and Couch Suitability → USER_QUESTION. The question form does not force Couch Cleaning into USER_QUESTION.

The five business questions are:
- USE_CASE: Where is it used, or what task is it used for?
- SELLING_POINT: Why might it be worth buying; what advantage, capability, or attractive effect is claimed or perceived?
- PAIN_POINT: What trouble, stain, difficulty, dissatisfaction, or problem is being solved?
- PRODUCT_FORM: What form, configuration, structure, or physical design is the product?
- USER_QUESTION: What is a user explicitly asking, checking, worrying about, or trying to confirm?

Seller claim, creator claim, and consumer experience remain distinguishable in underlying evidence even when they support the same SELLING_POINT Concept.

4.8 Important type boundaries

USE_CASE versus PAIN_POINT:
Kitchen Cleaning → USE_CASE
Stubborn Grease → PAIN_POINT

Avoid an ambiguous Concept such as `Grease Cleaning` merely to simplify classification. If a Concept mixes scene and problem, return it to D4 for a more atomic split rather than assigning multiple types.

SELLING_POINT versus PRODUCT_FORM:
Handheld → PRODUCT_FORM
Easy to Carry → SELLING_POINT
High Pressure → SELLING_POINT
Large Tank → PRODUCT_FORM

A product attribute does not become SELLING_POINT merely because a seller markets it as a feature. Type follows the Concept's primary business meaning.

4.9 Ambiguous Concept review

If a Concept cannot be reliably assigned to one of the five types, do not force an incorrect type. `TYPE_REVIEW_REQUIRED` and `UNRESOLVED` are allowed review states, not sixth or seventh formal Concept Types.

If multiple products repeatedly expose important Concepts that do not fit, record a `V0.2 TAXONOMY GAP`; do not automatically expand the V0.1 taxonomy.

Machine assistance may provide a Type Suggestion, but the final Primary Type requires human confirmation. Human actions include confirm, change type, mark unresolved, or return the Concept to D4 for split/rename.

4.10 D4 / D5 boundary

D4 Concept Formation & Mapping answers: What Concept is this?

D5 Concept Type Assignment answers: What primary business role does this accepted Concept have?

D5 does not perform Phrase merge, Concept formation, frequency, rank, or score.
5. What the MVP Is Not
Solution C MVP is not:
- a full Market Research System;
- a Deep Research system;
- an Ecommerce AI OS slice;
- an Agent;
- an autonomous product-selection system;
- a universal keyword engine;
- a universal opportunity-score engine;
- a Temu-only product;
- an Amazon-only product;
- a replacement for operator judgment.
Its purpose is much narrower:
Reduce a large body of Broad market evidence into a useful classified Concept shortlist.

6. Evidence Scope and BROAD_PROFILE_V0_1

The repeatable MVP uses the fixed `BROAD_PROFILE_V0_1` established from Phase 1 Broad Core evidence.

For each new Product Seed, the default profile includes:

Amazon
Amazon Search
Amazon Autocomplete

Google
Google Search
Google Autocomplete
Google Trends Related Queries / Timeseries

TikTok
TikTok TT-15 Suggestions
TikTok TT-17 Keyword Search

Instagram
Instagram IG-12 Search Reels

YouTube
YouTube YT-10 Search

These sources provide the fixed V0.1 broad market surface. `BROAD_PROFILE_V0_1` is not a Provider Router.

Operators do not configure Provider, endpoint, cursor, page size, API key, Provider priority, or low-level API parameters.

Existing enrichment evidence
The repository also contains:
Amazon Product / Reviews Information

TikTok Transcript / Comments
Instagram Transcript / Dedicated Comments
YouTube Detail
These may be used during Steam Cleaner evaluation to understand incremental usefulness.
However:
Solution C V0.1 must not require Deep or Selective Enrichment to function.

A new product must be able to produce an initial Solution C result from `BROAD_PROFILE_V0_1` without developer-prepared Raw. Existing Steam Cleaner Raw remains valid for Golden Baseline and Walking Slice 1 processing/Web validation.
7. Evidence Classes Must Remain Distinguishable
The MVP must not flatten all text into an unexplained text bag.
At minimum, extracted text must retain its business origin.
Required broad distinctions:
Query Expression
Product Expression
Content Expression
Consumer Voice
Trend Context
Examples:
Amazon autocomplete
→ Query Expression

Amazon product/listing title
→ Product Expression

TikTok caption
→ Content Expression

Instagram comment
→ Consumer Voice

Google Trends Rising
→ Trend Context
This distinction is required even if the first operator table later hides some of the detail.
8. Acquisition Tool Boundary

Solution C V0.1 is an end-to-end repeatable operator tool.

**Broad Acquisition is inside the MVP product boundary.**

Only bounded, source-specific acquisition for `BROAD_PROFILE_V0_1` is in scope. Future implementation may use source-specific collectors, but this document does not design their code or architecture.

**Broad Acquisition is a product capability. Generic acquisition infrastructure is NOT part of Solution C V0.1.**

V0.1 does not authorize building:
Generic Provider Registry
Acquisition Router
Workflow Engine
Provider Runtime
Generic Task Runtime
Plugin Architecture

SerpApi and Scrape Creators remain bounded acquisition mechanisms. Yingdao, Browser Automation, or future Scrapers are not added to `BROAD_PROFILE_V0_1` by this contract.

8.1 Existing Raw boundary

Existing Steam Cleaner Raw may be consumed directly for Walking Slice 1 processing and Web-development validation. It is not the final MVP repeatability contract. For a new Product Seed, the tool must eventually initiate its own Broad Acquisition.

8.2 Raw preservation

Each Research Run's Provider Raw should be independently preserved for reproducibility, debugging, reprocessing, provenance, and future algorithm comparison. Processing must not overwrite Raw. This specification does not define a Raw directory or storage schema.

8.3 Partial source failure

A single source failure must not automatically discard successful evidence from all other sources.

```text
Amazon PASS
Google PASS
TikTok PASS
Instagram FAIL
YouTube PASS
```

The Research Run may be described as `COMPLETED_WITH_PARTIAL_SOURCES`, and the Web result must tell the operator which sources succeeded and which are missing or failed. This is a business transparency rule, not an exception-framework design.
9. Processing Boundary
The intended MVP processing flow is:
```mermaid
flowchart LR
    R["Raw Evidence"]

    R --> X["1. Extract<br/>Business-relevant expressions"]

    X --> P["2. Prepare<br/>Minimal deterministic cleanup"]

    P --> F["3. Discover<br/>Words / Phrases / Recurrence"]

    F --> C["4. Form Candidate Concepts"]

    C --> T["5. Assign MVP Concept Type"]

    T --> A["6. Aggregate Evidence"]

    A --> O["7. Operator Table"]

    O --> H["8. Human Review"]

    H --> FB["9. Operator Feedback"]
```
The purpose of this flow is business validation.
It does not prescribe a final NLP architecture.
10. Step 1 — Evidence Extraction
The system should extract business-relevant textual evidence while retaining source traceability.
Candidate inputs include:
Search-demand expressions
Autocomplete
Suggestions
Related Searches
Refinements
Questions
Trend-related queries
Product-market expressions
Product titles
Listing titles
Product descriptions
Bullet points
Product attributes where useful
Social-content expressions
TikTok captions
Instagram captions
YouTube titles
YouTube descriptions when available
Consumer Voice
Review bodies
Review snippets
Social comments
The exact field inventory should reuse Phase 1 Data Reality rather than rediscover provider schemas.
11. Step 2 — Minimal Preparation
V0.1 should only perform preparation that is clearly necessary.
Allowed problem classes include:
Deterministic string preparation
Examples:
whitespace
case
Unicode normalization
safe punctuation handling
exact duplicates
obvious formatting noise
Structural preparation
Examples:
retain source
retain evidence subtype
retain item identity
retain Raw reference
retain missingness
The MVP must not silently erase:
numbers
units
product attributes
source semantics
authorship semantics
trend semantics
12. Seed and Generic-Term Handling
Status:
FROZEN FOR V0.1

Decision name:
SEED_AWARE_CONTEXT_PRESERVING_SUPPRESSION

D3 is a Product Seed-aware, context-preserving Candidate suppression policy. It is not traditional stopword removal.

D3 does not modify Raw, rewrite Phrase Candidates, or delete tokens before phrase generation. It decides only whether a Candidate should continue into the Concept Candidate Pool.

12.1 Candidate roles

CONTEXT_ONLY

Context needed to understand the product or a complete Phrase, but weak as a standalone operator Concept Candidate. Typical examples include the Product Seed, core seed words, category-generic words, and category action words.

Steam Cleaner examples:
steam
cleaner
cleaners
cleaning
steam cleaner
steam cleaning

Rules:
- Raw and evidence remain unchanged;
- frequency facts may still be calculated;
- the words remain inside complete Phrase Candidates;
- they are suppressed by default as standalone Concept Candidates.

Examples:
steam
→ CONTEXT_ONLY

steam cleaner
→ CONTEXT_ONLY

steam cleaner for car
→ BUSINESS_CANDIDATE

handheld steam cleaner
→ BUSINESS_CANDIDATE

GENERIC_NOISE

High-frequency filler, CTA, or generic expression with little discriminating value for the five Solution C Concept Types.

Examples:
product
thing
good
nice
awesome
check this out
shop now
link in bio
follow me

Raw and evidence remain unchanged. Audit and statistical facts may remain available, but these Candidates are suppressed by default from the later Concept Candidate Pool. This is business Candidate suppression, not Raw deletion.

BUSINESS_CANDIDATE

A Candidate with potential operator value that may continue into D4 Concept Formation & Mapping.

Examples:
car
car interior
car detailing
handheld
portable
couch
upholstery
tile and grout
chemical free
without harsh chemicals
high pressure
safe for leather
stubborn grease

These role names are business judgment terms, not a code schema or enum.

12.2 Preserve Phrase context

Seed suppression happens at Candidate level, not through phrase rewriting or token deletion.

The complete Phrase:
steam cleaner for car

must remain intact. It must not be rewritten as:
for car

Likewise, these complete expressions must remain intact:
not safe for leather
without harsh chemicals
steam cleaner for car

Candidate-level suppression != token-level deletion.

A word may be weak alone but important inside a useful Phrase. Words such as `best`, `for`, `without`, `how`, and `can` may be suppressed alone while these complete expressions remain preserved:
best steam cleaner for car
steam cleaner for car
without harsh chemicals
how to clean grout
can I use on leather

12.3 Seed Context Set

V0.1 may use a small, human-inspectable, product-specific Seed Context Set.

For Steam Cleaner, the initial set may contain:
steam
cleaner
steam cleaner

Human review may add obvious category variants:
cleaners
cleaning
steam cleaning

The set must remain small, inspectable, and product-specific. It must not become a global stopword ontology. This document does not define an automatic generation algorithm.

12.4 No low-frequency deletion

D3 must not delete a Candidate merely because its frequency is low.

For example, `washing machine cleaning` may have a low Evidence Unit Count while still representing a valuable new use case. A rule such as `freq < N → DROP` is not an approved D3 core policy. Frequency display and filtering decisions belong to D6.

12.5 D3 and D1

Even when a Candidate is marked CONTEXT_ONLY or GENERIC_NOISE, D1 statistical facts may still exist:
Raw Occurrence Count
Evidence Unit Count
Source Coverage

Statistical fact != operator display.
13. Word Frequency Versus Phrase Frequency
Status:
FROZEN FOR V0.1

Method name:
HYBRID_NATIVE_PLUS_LEXICAL_BASELINE

V0.1 uses two Candidate Generation channels.

13.1 Provider-native expressions

Complete expressions returned directly by a Provider must be retained as one Phrase Candidate and marked conceptually as:
NATIVE_EXPRESSION

This channel includes:
- Autocomplete;
- Suggestions;
- Related Queries / Searches;
- Refinements;
- Questions;
- Trends Related Queries.

These complete expressions must not be reduced to isolated words as their primary business representation.

13.2 Free-text derived candidates

Free-text evidence includes:
- Product titles and descriptions;
- TikTok captions;
- Instagram captions;
- YouTube titles and descriptions;
- Reviews;
- Comments.

The V0.1 lexical baseline generates:
- Word Candidates;
- contiguous 2-grams;
- contiguous 3-grams;
- contiguous 4-grams;
- contiguous 5-grams.

This baseline preserves local word order. It does not claim that every generated n-gram is useful or should become a Concept.

13.3 Candidate-generation boundaries

D2 performs Candidate Generation only. It explicitly does not perform:
- semantic merge;
- Concept merge;
- Concept classification;
- embedding;
- clustering;
- LLM semantic extraction;
- TF-IDF as the core phrase-generation method;
- aggressive stopword removal before phrase generation.

Words that may alter meaning must be preserved during phrase generation, including:
no
not
without
for

For example:
not safe for leather

must not be reduced into:
safe leather

Each Candidate must conceptually retain:
- candidate text;
- prepared text;
- extraction method;
- evidence type;
- evidence unit;
- source;
- Raw reference / provenance.

This is a business contract. It does not define a Python dataclass, database schema, class, or enum.
14. Three Different Frequency Measures
Status:
FROZEN FOR V0.1

V0.1 uses a source-native independent business object as the Evidence Unit.

The frozen counting units are:
- one Query Expression = one Evidence Unit;
- one Product Listing = one Evidence Unit;
- one Content Item = one Evidence Unit;
- one Product Review = one Evidence Unit;
- one Consumer Comment = one Evidence Unit.

V0.1 must avoid using only a single raw occurrence count.
At minimum, the design should distinguish:
14.1 Raw Occurrence Count
How many times an expression or matched Concept appears in extracted text.
Example:
"car" appears 53 times
Useful as a descriptive signal.
Not sufficient by itself.
14.2 Evidence Unit Count
How many distinct evidence units contain the expression or Concept.
Example:
"car cleaning"
appears across 18 distinct evidence units
This avoids one long text repeating the same phrase many times and artificially dominating frequency.

Within one Evidence Unit, repeated appearances of the same Candidate or Concept increase Raw Occurrence Count by the actual number of occurrences, while Evidence Unit Count increases by at most one for that Unit.

Example:
one TikTok Content Item contains "car" 8 times

Then:
Raw Occurrence Count += 8
Evidence Unit Count += 1

14.3 Source Coverage
How many distinct source families support the Concept.
Example:
Car Cleaning

Amazon
Google
TikTok
YouTube

Source Coverage = 4
This must remain separate from Raw Frequency.

14.4 D1 / D2 relationship

Phrase Candidate != Concept.

D2 is responsible only for transparent Candidate Generation.
D1 is responsible for transparent recurrence counting over source-native Evidence Units.

Later decisions remain separate:
- D3 = filtering / generic-term handling;
- D4 = Concept merge.

Therefore D2 must not merge:
car interior
car detailing
steam cleaner for car

into:
Car Cleaning

That grouping belongs to D4 and remains open.
15. No Universal Score in V0.1
The MVP must not implement:
Opportunity Score
Market Score
Demand Score
Final Universal Rank
based on arbitrary weighted combinations such as:
Amazon × 0.7
Google × 0.1
TikTok × 0.1
...
Internal operator usage distribution does not define evidence weights.
Likewise:
Google Trends Rising %
TikTok views
YouTube views
Amazon review count
Autocomplete order
must not be normalized into one universal metric merely because they are numeric.
Phase 1 already established that these metrics have different semantics.
16. Frequency Level
Status:
FROZEN FOR V0.1

Decision name:
TRANSPARENT_MULTI_MEASURE_RECURRENCE_PRESENTATION

V0.1 presents transparent recurrence facts rather than a universal market score.

16.1 Three recurrence measures

Raw Occurrence Count

The actual number of Candidate/Concept matches in the current Evidence Corpus. It describes textual repetition, but long text or repetition inside one Evidence Unit may inflate it. It remains visible as an auxiliary measure.

Evidence Unit Count

The number of independent Evidence Units supporting a Candidate/Concept under frozen D1. Repetition within the same Evidence Unit contributes at most one. This is the default most important V0.1 recurrence measure.

Source Coverage

The number of distinct source families supporting a Concept. It describes cross-source breadth, not absolute demand.

Evidence Unit Count and Source Coverage must remain independent. A Concept supported by 30 Amazon Evidence Units is not automatically weaker than a Concept supported by one Unit on each of five sources merely because 5 sources > 1 source.

16.2 Per-source Support

Walking Slice 1 should also display Per-source Support where available.

Illustrative example:
Car Cleaning
Amazon: 12
Google: 4
TikTok: 7
YouTube: 5

This exposes Amazon-heavy, Social-heavy, or cross-source evidence profiles without converting sources into weights.

16.3 Default operator-table order

The frozen V0.1 default ordering is:
1. Evidence Unit Count DESC
2. Source Coverage DESC
3. Raw Occurrence Count DESC

This is a default table order, not a universal market ranking formula.

Raw Occurrence Count is not the primary order. One content item repeating `car` 20 times must not automatically outrank 19 independent Evidence Units supporting Car Cleaning once each.

16.4 Trend remains separate

Google Trends Top, Rising, and Timeseries / Relative Interest may be attached as Trend Context when traceable. Trend does not enter Frequency Count, a universal score, or default weighting.

For example, Rising `+190%` must not become `+19 score` or `Trend × 0.2`.

16.5 Prohibited scoring and weighting

V0.1 does not create Opportunity Score, Market Score, Demand Score, Universal Popularity Score, or Final Composite Score.

It does not use source weights such as Amazon × 0.7 or evidence-type multipliers such as Amazon Listing = 3 points, Google Query = 2 points, TikTok Video = 1 point, or Comment = 0.5 point. Internal Amazon/Temu operator usage share does not define evidence weighting.

16.6 Frequency is not demand

Frequency / Recurrence != Market Demand.

If Car Cleaning has Evidence Unit Count = 28, the valid interpretation is that 28 independent Evidence Units in the current collected corpus support the Concept. It does not mean US demand, search volume, or market opportunity equals 28.

Operator wording should prefer Evidence Units, Recurrence, and Source Coverage rather than Demand Score or Popularity Score.

16.7 Frequency Level deferred

HIGH / MEDIUM / LOW is `OPTIONAL / DEFERRED FOR WALKING SLICE 1`.

Walking Slice 1 first displays:
- Raw Occurrence Count;
- Evidence Unit Count;
- Source Coverage;
- Per-source Support.

No threshold such as `>=20 HIGH`, `10-19 MEDIUM`, `<10 LOW` is approved. A later small V0.1 iteration may define Frequency Level only after observing the actual Steam Cleaner distribution and operator feedback.

16.8 Consumer Voice concentration boundary

One hundred comments under one Content Item and one hundred comments across thirty Content Items represent different breadth. V0.1 does not add a concentration score, but it must preserve Comment Evidence Unit and Parent Content Item provenance for later distinction.
17. Candidate Concept Formation
Status:
FROZEN FOR V0.1

Decision name:
CONSERVATIVE_HUMAN_REVIEWED_CONCEPT_MAPPING

D4 is Concept Formation & Mapping, not merely Concept Merge.

17.1 Phrase Candidate and Concept are different objects

Phrase Candidate != Concept.

Example:
Phrase Candidate: steam cleaner for car
Concept: Car Cleaning

The Phrase Candidate retains its original wording. A Concept does not replace, delete, or overwrite the Phrase.

17.2 Many-to-many mapping

Phrase Candidate ↔ Concept mapping may be many-to-many.

Example:
handheld steam cleaner for car

may support:
Handheld
→ Product Form candidate

Car Cleaning
→ Use Case candidate

One Concept may also be supported by multiple Phrase Candidates:
steam cleaner for car
car steam cleaner
car interior cleaning

→ Car Cleaning

V0.1 must not impose one Phrase = exactly one Concept or hard mutually exclusive clustering.

17.3 Relation judgment vocabulary

D4 uses these conceptual business judgment terms:
SAME_CONCEPT
PARENT_CHILD
RELATED
DISTINCT
UNCERTAIN

They are not a database enum or class.

Rules:
- SAME_CONCEPT → eligible for confident mapping/merge into one Concept;
- PARENT_CHILD → not automatically merged;
- RELATED → not merged by default;
- DISTINCT → not merged;
- UNCERTAIN → human review required.

Examples:
steam cleaner for car vs car steam cleaner → SAME_CONCEPT
couch cleaning vs sofa cleaning → SAME_CONCEPT
car cleaning vs car detailing → PARENT_CHILD or RELATED
handheld vs portable → RELATED
grease removal vs stubborn stain removal → RELATED
chemical free vs no harsh chemicals → SAME_CONCEPT candidate
high pressure vs high temperature → DISTINCT

17.4 Conservative merge principle

V0.1 prefers under-merging to over-merging. Operators can merge later, while premature compression of distinct market directions may destroy information.

Only SAME_CONCEPT is eligible for confident merge in V0.1.

17.5 Business-equivalence rule

Concept mapping is primarily judged by operator-action equivalence: if an operator would treat two expressions as the same market-research direction and take the same next action, they may be candidates for one Concept.

The decision must not rely only on string similarity, co-occurrence, or embedding similarity.

For example, `steam cleaner for car` and `car steam cleaner` both lead to investigation of Car Cleaning and may be SAME_CONCEPT. `handheld` and `high pressure` lead to different Product Form and performance/selling-point work, so they must not merge.

17.6 V0.1 method

The frozen method is:
RULE-ASSISTED
+
HUMAN REVIEW

Machine assistance may propose:
- exact lexical normalization;
- punctuation or hyphen variants;
- singular/plural variants;
- obvious lexical variants;
- candidate grouping suggestions.

Human review is responsible for approve, merge, split, reject, rename, and resolving uncertain relations.

Embedding clustering, unsupervised clustering, fully automatic semantic grouping, and autonomous LLM final Concept decisions are not authorized as the V0.1 primary method. A future LLM may suggest candidates, but it is not the final decision maker in V0.1.

17.7 Concept labels and retained expressions

Concept labels must be short, immediately understandable to operators, and useful for later search/action.

Good:
Car Cleaning
Couch Cleaning
Grease Removal
Chemical-Free
Handheld
Surface Safety

Avoid AI-style labels such as:
Advanced Vehicle Interior Sanitization Scenario

The first Concept Label may be human-confirmed.

Each Concept must preserve representative original Phrase Candidates. A Car Cleaning Concept may retain `steam cleaner for car`, `car steam cleaner`, `car interior cleaning`, and `car detailing`; it must not retain only the canonical label.

17.8 Evidence and decision boundaries

Phrase-to-Concept mapping must preserve:
Evidence Unit
Source
Evidence Type
Raw reference / provenance

The required trace is:
Concept
→ Phrase Candidate
→ Evidence Unit
→ Raw Evidence

D4 determines which Phrase Candidates and evidence support which Concepts. It does not decide final frequency, final rank, universal score, or High/Medium/Low. Recurrence presentation follows the frozen D1 and D6 decisions.

D4 also does not make the final D5 Concept Type assignment.

Examples:
Car Cleaning → D5 may assign USE_CASE
Chemical-Free → D5 may assign SELLING_POINT
Handheld → D5 may assign PRODUCT_FORM
Grease Removal → D5 may assign PAIN_POINT
18. Human Review Is Allowed
Human Review is REQUIRED for V0.1 Concept acceptance.

A valid V0.1 process is:
Machine:
extract
prepare
count
generate phrase candidates
suggest grouping/classification

Human:
approve Concept
rename Concept
merge
split
reject
resolve uncertain mapping

Machine assistance may suggest a Concept but cannot autonomously freeze the final accepted Concept.

D4 Concept Review is the quality-control decision over Phrase-to-Concept formation and mapping. It is separate from the operator's later business-use decision about whether to KEEP, act on, or follow up a Concept.

The purpose is to reduce repetitive work, not eliminate operator judgment prematurely.
19. Representative Expressions
Every Concept should preserve representative source expressions.
Suggested V0.1 output:
3–5 representative expressions
per Concept.
Selection should favor:
- clear wording;
- representative wording;
- distinct expression variants;
- useful operator-search language.
A representative expression must remain traceable to evidence.
20. Representative Evidence
Every output Concept should have at least a small number of traceable evidence examples.
The operator should be able to understand:
Why did the system create this Concept?

V0.1 does not require a complex evidence browser.
A small set of examples is sufficient.
Example:
Concept:
Car Cleaning

Evidence:
Amazon query expression
Google related query
TikTok caption
YouTube title
with source references preserved internally.
21. Trend Context
Google Trends evidence may be attached to relevant Concepts where a traceable relationship exists.
Possible annotations include:
Top
Rising
Relative Interest
Trend is contextual evidence.
It must not automatically become the final Concept rank.
22. Operator Output V0.1
The default operator table should contain:
Field	Required
Concept Type	YES
Concept	YES
Representative Expressions	YES
Evidence Unit Count	YES
Source Coverage	YES
Source List / Per-source Support	YES
Raw Occurrence Count	YES
Frequency Level	OPTIONAL / DEFERRED FOR WALKING SLICE 1
Trend Context	OPTIONAL
Representative Evidence	YES
Operator Decision	YES
Operator Note	OPTIONAL


Suggested operator decision field:
KEEP
MERGE
SPLIT
REJECT
RENAME
NEEDS_FOLLOW_UP
This creates useful feedback for later MVP improvement.
23. Operator Table Example
Illustrative only:
Type	Concept	Representative Expressions	Evidence Units	Source Coverage	Per-source Support	Raw Occurrence	Trend	Decision
Use Case	Car Cleaning	steam cleaner for car / car interior / detailing	TBD	TBD	Amazon TBD; Google TBD; TikTok TBD; YouTube TBD	TBD	TBD
Use Case	Couch / Upholstery	couch / sofa / upholstery	TBD	TBD	Amazon TBD; Google TBD; Instagram TBD; YouTube TBD	TBD	TBD
Pain Point	Grease Removal	grease / greasy stove / stubborn grease	TBD	TBD	Amazon TBD; TikTok TBD; Instagram TBD	TBD	TBD
Selling Point	Chemical-Free	chemical free / just water / no harsh chemicals	TBD	TBD	per-source values TBD	TBD	TBD
Product Form	Handheld	handheld / portable	TBD	TBD	per-source values TBD	TBD	TBD
User Question	Surface Safety	safe on leather? / safe on couch?	TBD	TBD	comments/reviews by source TBD	TBD	—


All numeric values must be computed from actual evidence.
24. Web Operator Workbench / Primary Delivery Surface

Status:
FROZEN AT BUSINESS / PRODUCT LEVEL FOR V0.1

Decision:
REPEATABLE_WEB_OPERATOR_TOOL

The primary operator surface is **WEB**. CSV/XLSX is an optional later export, not the V0.1 primary experience. The product is an interactive operator workbench, not a BI Dashboard.

24.1 Minimum input and New Research view

The Web minimum input is Product Seed, Market with initial default US, and an Analyze action. The operator does not configure Provider, API, crawler, Broad/Deep switch, LLM, embedding, weights, page depth, or API parameters.

No visual design or frontend technology is frozen.

24.2 Web result

The Web result presents USE_CASE, SELLING_POINT, PAIN_POINT, PRODUCT_FORM, and USER_QUESTION.

Each Concept minimally supports display of Concept Type, Concept, Representative Expressions, Evidence Unit Count, Source Coverage, Per-source Support, Raw Occurrence Count, Trend Context when available, and Representative Evidence. D6 remains binding: no universal score.

24.3 Concept detail

The operator must be able to answer: Why did this Concept appear?

Concept Detail therefore conceptually exposes Representative Expressions, Per-source Support, Representative Evidence, Evidence Type, Source, and provenance/Raw reference. No page component is designed here.

24.4 Human review

Minimum Web V0.1 review actions are KEEP, REJECT, RENAME, and CHANGE TYPE.

MERGE, SPLIT, and NEEDS_FOLLOW_UP may be later V0.1 enhancements and are not all required in Walking Slice 1. D4/D5 final Concept acceptance remains human-reviewed.

24.5 Research History

The repeatable tool requires minimal Research Run history. Operators must be able to see recent runs with Product Seed, Market, Time, and Status and reopen completed results.

This does not imply user accounts, RBAC, multi-tenancy, SaaS, or a frozen persistence technology.
25. Validation Strategy

### Round 0 — Golden Business Baseline

Use existing Steam Cleaner evidence to establish the human Golden Concept Map:

```text
Phrase → Concept → Concept Type
```

It validates D4/D5 and retains Phrase, Candidate Concept, Relation, and Human Action as the reference for later machine-assisted output.

### Walking Slice 1 — Processing + Web

```text
Existing Steam Cleaner Raw → D1-D6 → Web Result
```

Goal: validate processing and Web presentation. This is **NOT MVP COMPLETE** because acquisition repeatability is not yet proven.

### Walking Slice 2 — End-to-End Steam Cleaner

```text
Web input: Steam Cleaner + US
→ Broad Acquisition
→ Raw Capture
→ D1-D6
→ Web Result
```

Goal: validate the end-to-end product loop with the Golden Validation Seed.

### Walking Slice 3 — New Product Generalization

Enter a new Product Seed for which developers have not prepared Raw:

```text
Input → Acquisition → Raw → Processing → Web
```

Goal: prove the product is not hardcoded to Steam Cleaner.

### Walking Slice 4 — Operator Validation

A real operator independently enters a product, starts analysis, reviews the result and Concepts, and takes an actual next action. Record business feedback.

Only after the later Exit Criteria are met may Solution C be described as a validated MVP V0.1.
26. Business Acceptance Criteria
V0.1 success is not:
code runs
or:
all tests pass
Those are engineering requirements, not business acceptance.
The MVP succeeds if operators report that the output materially reduces their manual research work.
At minimum evaluate:
Usefulness
Can the operator use the Concepts in real work?
Relevance
What proportion of displayed Concepts are worth reading?
Missingness
What important Concepts did the MVP fail to surface?
Grouping quality
Which expressions should have been merged or split?
Classification quality
Are Use Case / Selling Point / Pain Point / Product Form / User Question useful distinctions?
Granularity
Are Concepts too broad or too narrow?
Next action
What does the operator actually do after seeing the table?
Time saved
Does the output reduce work compared with the previous process?

Self-service
Can the operator complete a Research Run without developer help?

Repeatability
Can the operator run different Product Seeds consecutively?

End-to-end completion
Can a run proceed from Web input through acquisition and processing to a usable result?

Partial-source transparency
When a source fails, does the operator understand what is missing?

Result persistence
Can a completed result be reopened?

End-to-end time
How long does Analyze → usable result take? No numeric SLA is frozen in V0.1.
27. Feedback Record
Each operator validation should record at least:
Product Seed
Run ID
Operator Role
Date
Concepts shown
Concepts kept
Concepts rejected
Concepts renamed
Concepts merged
Concepts split
Important missing Concepts
Next action taken
Free-form feedback
Source Success/Failure Summary
End-to-end Duration
Operator self-service success
This feedback is future design evidence.
It may later update:
- Solution C V2;
- Future Track B;
- Broad/Deep boundaries;
- semantic requirements.
28. Relationship to Amazon and Temu Operators
Solution C V0.1 is a common market-discovery output.
Amazon and Temu operators may use it differently.
Amazon Operator
Exact downstream workflow remains to be validated.
Potential uses must not yet be frozen as requirements.
Temu Operator
Known likely use includes:
Concept
-> representative Query
-> Temu Search
-> supply / homogeneity / price / saturation investigation
The Temu downstream workflow is not part of Solution C V0.1.
Internal usage share such as:
Amazon operators use the capability more frequently than Temu operators
may influence future product priority.
It does not define evidence weighting.
29. Relationship to Yingdao Deep Research
Yingdao Deep Research runs independently.
Solution C V0.1 does not wait for it.
Solution C may later produce:
NEEDS_FOLLOW_UP
or:
NEEDS_DEEP_RESEARCH
as an operator decision.
But V0.1 does not implement Deep triggering or Deep integration.
The Yingdao experiment should independently establish Deep acquisition and incremental-value facts.
30. Relationship to Future Track B
Future Track B is:
DOCUMENT-ONLY / FROZEN
Solution C must not implement the entire Future Blueprint.
However, real operator feedback from Solution C may later reopen and revise the Blueprint.
Therefore the relationship is:
Solution C MVP
-> real business evidence
-> Future Track B revision later
not:
Future Track B
-> mandatory implementation architecture
-> Solution C
31. Relationship to Ecommerce AI OS
Solution C has:
ZERO REQUIRED RUNTIME DEPENDENCY
on Ecommerce AI OS.
Do not implement:
OS Task Runtime
OS Skill
OS Provider Runtime
OS Evidence Store
OS Agent
OS Workflow Engine
OS Adapter
inside this MVP.
Future integration is deferred until:
Ecommerce AI OS is sufficiently mature
AND
Solution C / Market Research has real operator validation
32. Engineering Non-goals
Solution C V0.1 does not authorize:
- generic Provider infrastructure;
- generic acquisition router;
- database platform;
- workflow engine;
- Agent;
- RAG;
- vector database;
- knowledge graph;
- autonomous research;
- automatic Deep orchestration;
- universal scoring engine;
- final semantic ontology;
- production deployment architecture;
- multi-tenant UI;
- Ecommerce AI OS integration.

Two clarifications are frozen:

**No Database Platform != No Persistence.**

The repeatable MVP may require minimum persistence for Run metadata, Raw reference, Result, and Operator review. This does not authorize a database platform or choose persistence technology.

**No Workflow Engine != No End-to-End Workflow.**

The product must support Input → Acquisition → Processing → Web Result without creating generic workflow infrastructure.
33. Implementation Principles
When implementation is authorized, prefer:
Simple
Use the minimum technology required to test the business hypothesis.
Inspectable
Operators and developers should be able to inspect why a Concept exists.
Reproducible
The same Raw evidence should reproduce the same deterministic preprocessing results.
Provenance-preserving
Important outputs must remain traceable to evidence.
Human-correctable
The operator must be able to correct bad grouping or classification.
Replaceable
Do not couple Concept logic to SerpApi, Scrape Creators, or Yingdao provider-specific structures more than necessary.
No premature intelligence
Do not add embeddings, LLMs, clustering, or other semantic systems unless simpler methods demonstrably fail.
34. Decision Ledger / Decision Status

D1 — Evidence Unit
Status: FROZEN FOR V0.1

Decision:
Use the source-native independent business object as the counting unit: one Query Expression, Product Listing, Content Item, Product Review, or Consumer Comment equals one Evidence Unit. Repetition within one Unit increases Raw Occurrence Count but contributes at most one Evidence Unit Count.

D2 — Phrase Candidate Method
Status: FROZEN FOR V0.1

Decision:
Use HYBRID_NATIVE_PLUS_LEXICAL_BASELINE. Preserve Provider-native expressions as complete NATIVE_EXPRESSION candidates. Generate Word Candidates and contiguous 2-gram through 5-gram candidates from free text. Preserve meaning-changing words and provenance. Do not perform filtering, semantic merge, Concept merge, classification, embeddings, clustering, or LLM extraction in D2.

D3 — Generic-Term Policy
Status: FROZEN FOR V0.1

Decision:
SEED_AWARE_CONTEXT_PRESERVING_SUPPRESSION

Use Candidate-level roles CONTEXT_ONLY, GENERIC_NOISE, and BUSINESS_CANDIDATE. Preserve Raw, complete Phrase Candidates, statistical facts, and meaning-changing words. Do not use token deletion or low-frequency deletion as the core policy.

D4 — Concept Formation & Mapping
Status: FROZEN FOR V0.1

Decision:
CONSERVATIVE_HUMAN_REVIEWED_CONCEPT_MAPPING

Use conservative, many-to-many Phrase-to-Concept mapping based on operator-action equivalence. Only SAME_CONCEPT is eligible for confident merge. V0.1 is rule-assisted with required human acceptance; automatic embedding/LLM decisions are not authorized.

D5 — Concept Type Assignment
Status: FROZEN FOR V0.1

Decision:
HUMAN_REVIEWED_SINGLE_PRIMARY_BUSINESS_ROLE

Each accepted Concept has exactly one human-confirmed Primary Type from USE_CASE, SELLING_POINT, PAIN_POINT, PRODUCT_FORM, or USER_QUESTION. Phrase Candidates may support multiple Concepts. Ambiguous Concepts may remain TYPE_REVIEW_REQUIRED / UNRESOLVED without expanding the formal taxonomy.

D6 — Frequency Presentation
Status: FROZEN FOR V0.1

Decision:
TRANSPARENT_MULTI_MEASURE_RECURRENCE_PRESENTATION

Display Evidence Unit Count, Source Coverage, Per-source Support, and Raw Occurrence Count as separate facts. Default order is Evidence Unit Count DESC, Source Coverage DESC, then Raw Occurrence Count DESC. Trend remains separate; no universal score or evidence multiplier is allowed. Frequency Level is deferred for Walking Slice 1.

D7 — Operator Delivery Format
Status: FROZEN AT BUSINESS / PRODUCT LEVEL FOR V0.1

Decision:
REPEATABLE_WEB_OPERATOR_TOOL

The primary experience is a repeatable Web operator workbench for input, run, inspection, review, history, and reopening saved results. CSV/XLSX is optional later export.

D7 does not freeze Streamlit, React, Vue, FastAPI, SQLite, file persistence, frontend/backend split, or deployment. Those belong to later Software Architecture.
35. Implementation Gate
Implementation:
NOT YET AUTHORIZED — BUSINESS CONTRACT REVIEW FIRST

D1 through D7 are frozen at the business/product level for V0.1.

The pre-architecture business checkpoint is complete, but walking implementation remains blocked because Documentation, System, Data, and Interaction structures have not yet been formally separated and audited.

```text
D1-D7 frozen
→ Pre-architecture checkpoint complete
→ Documentation Architecture setup
→ System / Data / Web specifications
→ Software Architecture
→ Walking Implementation authorization
```

No code is authorized by this document update.
36. V0.1 Exit Criteria
Solution C V0.1 may be considered validated when:
1. Steam Cleaner can complete a full run from the Web.
2. At least one entirely new Product Seed can start and complete from the Web.
3. The new product requires no developer-prepared Raw.
4. Broad Acquisition automatically executes the fixed `BROAD_PROFILE_V0_1`.
5. Each Research Run preserves an independent Raw reference.
6. D1-D6 produce Solution C Concepts.
7. The Web presents all five Concept Types.
8. Each Concept can expose representative evidence.
9. Minimum Human Review works.
10. Research History can reopen a completed result.
11. Partial source failure does not silently mislead the operator.
12. An operator can complete a self-service run.
13. Operators confirm practical result value.
14. The team can determine whether the simple phrase/rule method is sufficient.
15. The team can decide from evidence whether semantic/LLM assistance is needed.
16. No dependency on Future Track B, Deep, Yingdao, or Ecommerce AI OS is required.
37. Current State
Phase 1 — Data Reality
CLOSED

Future Track B
DOCUMENT-ONLY / FROZEN

Solution C Operator MVP
REPEATABLE WEB OPERATOR TOOL
BUSINESS / PRODUCT CONTRACT FROZEN

D1-D7
FROZEN FOR V0.1
at business/product level

Software Architecture
NOT YET DESIGNED

Walking Implementation
NOT YET AUTHORIZED

Yingdao Deep Research
PARALLEL / INDEPENDENT

Ecommerce AI OS Integration
DEFERRED
38. Current Next
Current next:

```text
Pre-architecture checkpoint commit
→ Solution C Documentation Architecture Setup
```

Software Architecture and walking implementation are not yet authorized. The next work is to separate and audit Documentation, System, Data, and Web specification responsibilities without creating implementation architecture prematurely.
