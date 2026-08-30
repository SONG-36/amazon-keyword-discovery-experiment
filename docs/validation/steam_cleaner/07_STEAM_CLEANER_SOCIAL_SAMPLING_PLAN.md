# Steam Cleaner Social Sampling Plan V0.1

**Status:** P0 PLAN READY FOR REVIEW  
**Business seed:** `Steam Cleaner`  
**Execution status:** NOT AUTHORIZED  
**Planned initial requests:** 4

> **Chronology note:** This document is the pre-execution P0 sampling plan. P0 execution was later authorized and completed, and the resulting four product-seeded Raw responses were analyzed in `docs/evidence/social/09_SOCIAL_P0_RAW_RESPONSE_ANALYSIS.md`. Therefore the execution status recorded below is historical and should not be read as the current project state.

This document freezes a controlled first-pass Social sampling plan. It does not authorize API execution and does not create Raw data.

## 1. Purpose

The next Social runtime round has one narrow objective:

> Determine what TikTok, Instagram, and YouTube actually return for the single product seed `Steam Cleaner` through the four P0 endpoints already selected by the runtime evidence re-audit.

This is **CONTROLLED PRODUCT-SEEDED RAW SAMPLING**, not system redesign, exhaustive crawling, market sizing, scoring, knowledge-base creation, or content analysis.

The plan freezes:

- exact endpoint contracts and first-pass parameters;
- one request per endpoint;
- first-result-set-only behavior;
- Raw file destinations;
- stop and failure rules;
- the gate required before any P1 enrichment.

## 2. Evidence Basis

The plan is based only on current target-side evidence:

- `docs/evidence/social/06_SOCIAL_PLATFORM_RUNTIME_EVIDENCE_REAUDIT.md`
- `reference/scrape_creators_0810/docs/01_97_API_资产总表.md`
- `reference/scrape_creators_0810/docs/05_97 API L0 Candidate Classification.md`
- `reference/scrape_creators_0810/runtime/TT-15/`
- `reference/scrape_creators_0810/runtime/TT-17/`
- `reference/scrape_creators_0810/runtime/IG-12/`
- `reference/scrape_creators_0810/runtime/YT-10/`

The migrated request evidence confirms successful GET request shapes for TT-15, IG-12 and YT-10. TT-17 uses standalone authoritative `response.json`; its path and supported request surface are resolved from the migrated API asset inventory and its summary/provenance linkage. No old source project or external documentation was used.

Old runtime request values remain `OLD RUNTIME SEED` evidence and are not copied into this plan.

## 3. Scope and Boundaries

### 3.1 Included P0 scope

- TT-15 TikTok Search Suggestions
- TT-17 TikTok Search by Keyword
- IG-12 Instagram Search Reels
- YT-10 YouTube Search

### 3.2 First-pass purpose

- Confirm current-product search-expression yield.
- Confirm keyword-seeded Social content yield.
- Preserve complete first-response Provider JSON.
- Observe actual schema, first-page item counts, public text/metrics, and pagination state.
- Create enough evidence for a later human P1 decision.

### 3.3 Explicit business boundary

The first pass is not intended to:

- crawl a complete platform;
- capture complete history or comments;
- build statistical models or composite scores;
- infer purchase conversion, GMV, or market size;
- perform Cleaning, NLP, Semantic Merge, or Keyword Ranking;
- automatically expand returned suggestions into more API calls.

## 4. P0 Endpoint Set

| Platform | Endpoint | Frozen purpose | Mandatory boundary |
| --- | --- | --- | --- |
| TikTok | TT-15 Search Suggestions | ① Search Demand expression discovery | Suggestions are not search volume or purchase demand |
| TikTok | TT-17 Search by Keyword | ③ Social Content discovery; supports ① | Search sample is not complete market coverage |
| Instagram | IG-12 Search Reels | ③ Social Content discovery; supports ① and ④ | Google-indexed Reels are not complete Instagram-native search |
| YouTube | YT-10 Search | ③ Social Content discovery; supports ① | Mixed-resource coverage and ranking are unknown |

TT-18, TT-22, IG-09, IG-14 and YT-14 are excluded. All detail, transcript and comment endpoints remain P1 and are not part of the four-request budget.

## 5. Exact Request Contracts

### 5.1 Shared authentication boundary

All four migrated asset contracts use a high-level authentication pattern:

```text
x-api-key: <API_KEY>
```

The migrated evidence does not establish a project environment-variable name for this credential. Therefore this plan does not invent one. A future executor must supply the header from a securely loaded environment value without logging or storing the credential.

### 5.2 Contract matrix

| ID | Provider path | Method | Required parameters | Relevant optional parameters confirmed in evidence | Pagination input | Body |
| --- | --- | --- | --- | --- | --- | --- |
| TT-15 | `/v1/tiktok/search/suggestions` | GET | `query` | `region` | None observed | None |
| TT-17 | `/v1/tiktok/search/keyword` | GET | `query` | `date_posted`, `sort_by`, `region`, `cursor`, `trim` | `cursor` | None |
| IG-12 | `/v2/instagram/reels/search` | GET | `query` | `date_posted`, `page` | `page` | None |
| YT-10 | `/v1/youtube/search` | GET | `query` | `uploadDate`, `sortBy`, `type`, `duration`, `region`, `continuationToken`, `includeExtras` | `continuationToken` | None |

Confirmed optional enums are retained as contract facts but are not automatically enabled:

- TT-17 `date_posted`: `yesterday`, `this-week`, `this-month`, `last-3-months`, `last-6-months`, `all-time`.
- TT-17 `sort_by`: `relevance`, `most-liked`, `date-posted`.
- IG-12 `date_posted`: `last-hour`, `last-day`, `last-week`, `last-month`, `last-year`.
- YT-10 `uploadDate`: `today`, `this_week`, `this_month`, `this_year`.
- YT-10 `sortBy`: `relevance`, `popular`.
- YT-10 `type`: `videos`, `shorts`, `channels`, `playlists`.
- YT-10 `duration`: `under_3_min`, `between_3_and_20_min`, `over_20_min`.

### 5.3 Frozen first-pass parameters

| ID | Parameters to send | Parameters deliberately omitted |
| --- | --- | --- |
| TT-15 | `query=Steam Cleaner`, `region=US` | No additional parameters |
| TT-17 | `query=Steam Cleaner`, `region=US` | `date_posted`, `sort_by`, `cursor`, `trim` omitted; default initial result set |
| IG-12 | `query=Steam Cleaner` | `date_posted`, `page` omitted; migrated runtime proves query-only initial request and returned `next_page=2` |
| YT-10 | `query=Steam Cleaner`, `region=US` | `uploadDate`, `sortBy`, `type`, `duration`, `continuationToken`, `includeExtras` omitted to preserve the initial mixed result set |

No full request URL containing authentication may be printed or logged.

## 6. Common Seed

All four requests use exactly:

```text
Steam Cleaner
```

Original casing is preserved. The first pass must not additionally request:

- `steam cleaner`
- `steam cleaners`
- `handheld steam cleaner`
- `steam cleaner for car`
- `steam cleaner for home`

Single-seed control makes platform result differences observable. Query expansion is deferred until actual P0 Raw evidence is reviewed.

## 7. TikTok Sampling

### 7.1 TT-15 Search Suggestions

**Planned request:**

```yaml
method: GET
path: /v1/tiktok/search/suggestions
query:
  query: Steam Cleaner
  region: US
authentication: x-api-key header from secure environment value
body: none
```

**Budget:** 1 request; no pagination loop.

**Raw destination:**

```text
data/raw/social/tiktok/tt15_search_suggestions/steam_cleaner.json
```

**Preservation:** Save the full Provider response with no field removal, sorting, cleaning or semantic merge. Pretty JSON serialization is allowed.

**Observation target:** Suggestion count, actual item schema, text field, Provider order/position, score and any other actually returned metadata.

**Stop:** Stop immediately after the first normal business response is saved.

### 7.2 TT-17 Search by Keyword

**Planned request:**

```yaml
method: GET
path: /v1/tiktok/search/keyword
query:
  query: Steam Cleaner
  region: US
authentication: x-api-key header from secure environment value
body: none
```

`cursor` is omitted for the initial Provider result set. No undocumented initial cursor value is invented.

**Budget:** 1 request; first result set only.

**Raw destination:**

```text
data/raw/social/tiktok/tt17_keyword_search/steam_cleaner_page_001.json
```

**Observation target:** Result count, actual content types, caption/description, hashtag structures, public author identity, engagement metrics, publish time, cursor, `has_more`, and naturally present commerce/product-related fields.

**Stop:** Stop after the first normal response is saved. If `has_more=true` or a cursor is returned, record it but do not request page 2.

## 8. Instagram Sampling

### 8.1 IG-12 Search Reels

**Planned request:**

```yaml
method: GET
path: /v2/instagram/reels/search
query:
  query: Steam Cleaner
authentication: x-api-key header from secure environment value
body: none
```

No region parameter is added because the migrated IG-12 contract does not confirm one. `page` is omitted to use the Provider initial page.

**Budget:** 1 request; first page only.

**Raw destination:**

```text
data/raw/social/instagram/ig12_search_reels/steam_cleaner_page_001.json
```

**Observation target:** Reel count, caption, public owner identity, views/plays/likes/comment count, embedded comments if returned, taken/publish time, `next_page`, and actual item schema.

**Mandatory boundary:** IG-12 is Google-indexed Reel search, not complete Instagram-native search.

**Stop:** Stop after the first normal response is saved. Record `next_page` if present but do not request it.

## 9. YouTube Sampling

### 9.1 YT-10 Search

**Planned request:**

```yaml
method: GET
path: /v1/youtube/search
query:
  query: Steam Cleaner
  region: US
authentication: x-api-key header from secure environment value
body: none
```

`type` is intentionally omitted so the first response can reveal the actual mixed-resource result. `continuationToken` is omitted for the initial result set.

**Budget:** 1 request; first result set only.

**Raw destination:**

```text
data/raw/social/youtube/yt10_search/steam_cleaner_page_001.json
```

**Observation target:** Counts and schemas for videos, Shorts, channels, playlists, shelves and lives; titles; descriptions if actually present; views; publish time; and `continuationToken`.

Videos and Shorts are the only automatic candidates for later human review. Channels, playlists, shelves and lives remain preserved in Raw but do not automatically enter P1.

**Mandatory boundary:** Mixed-resource coverage and ranking are unknown.

**Stop:** Stop after the first normal response is saved. Record a continuation token if present but do not use it.

## 10. Request Budget

| Endpoint | Planned requests | Automatic retry | Pagination follow-up |
| --- | ---: | --- | --- |
| TT-15 | 1 | No | No |
| TT-17 | 1 | No | No |
| IG-12 | 1 | No | No |
| YT-10 | 1 | No | No |
| **Total** | **4** | **No** | **No** |

Exactly four initial attempts are planned. A transport failure or Provider transient error must be saved as an error fact for that endpoint, after which execution stops for that endpoint. There is no hidden or automatic retry. Any retry requires a separate human decision in a later round.

One endpoint failure does not authorize an additional replacement request or expansion of another endpoint.

## 11. Raw Preservation

Every future Provider response must be saved in full.

Forbidden transformations:

- field restriction or pruning;
- flattening or schema normalization;
- text cleaning, translation or caption rewriting;
- deduplication or sorting;
- metric conversion;
- timestamp rewriting;
- semantic labeling.

Pretty JSON serialization is allowed only when it preserves Provider data meaning. The Raw object may be serialized but not altered.

Request logs must not include API credentials or authenticated full URLs.

## 12. Raw Git Safety Gate

```text
RAW_GITIGNORE_CHECK_REQUIRED_BEFORE_EXECUTION
```

Before any Social API execution, a separate repository-safety check must verify that files under `data/raw/` cannot be accidentally committed. The future execution must confirm ignore behavior for all four planned Raw paths before requests are sent.

This plan does not modify `.gitignore` and does not resolve that gate. P0 execution remains unauthorized until the gate is explicitly reviewed.

## 13. Post-acquisition Analysis Gate

After the four Raw responses are acquired, a separate factual analysis should answer:

- TT-15: actual suggestion yield and schema.
- TT-17: actual `Steam Cleaner` content types, caption/hashtag/metric density and pagination state.
- IG-12: actual Reel relevance, caption/comment/metric yield and next-page state.
- YT-10: actual video/Short/resource mix, titles, metrics and continuation state.

Cross-platform comparison is limited to result yield, text richness, current-product relevance, pagination and field availability.

No Cleaning, NLP, Semantic Merge or Keyword Ranking may begin at this gate.

## 14. Human Selection Gate

P1 is blocked until P0 Raw analysis is complete and a human performs:

```text
HUMAN-CONTROLLED REPRESENTATIVE ITEM SELECTION
```

Initial candidate rule:

- Select no more than 3–5 content items per platform.
- Consider direct `Steam Cleaner` relevance.
- Preserve variation in use case, product form and content expression.
- Consider public interaction and publish time without mechanically selecting only the highest-viewed item.
- Prefer items likely to expose usable transcript or comment evidence.

No scoring formula is defined. Selection quantity and P1 call count are not frozen by this plan.

## 15. P1 Follow-up Candidates

P1 endpoints are candidates only and are not authorized for execution.

```text
Selected TT-17 items
-> TT-06 Detail only if needed
-> TT-07 Transcript selectively
-> TT-10 Comments selectively

Selected IG-12 reels
-> IG-06 Detail selectively
-> IG-07 Transcript selectively
-> IG-15 Comments selectively

Selected YT-10 videos/Shorts
-> YT-07 Detail selectively
-> YT-08 Transcript only when caption-track evidence exists
-> YT-11 Comments selectively
```

P1 sample quantity is `NOT YET FROZEN` and must be decided from the actual P0 evidence.

## 16. Deferred Scope

Deferred trend/exploratory endpoints:

- TT-18 Top Search
- TT-22 Trending Feed
- IG-09 Popular Search
- IG-14 Trending Reels
- YT-14 Trending Shorts

Their current trend/rank/window semantics are insufficient for the minimum product-seeded flow documented in `docs/evidence/social/06_SOCIAL_PLATFORM_RUNTIME_EVIDENCE_REAUDIT.md`.

Also deferred:

- page 2+ and all cursor/continuation expansion;
- exhaustive comments or transcripts;
- query expansion and alternate spellings;
- multi-seed or date-window sampling;
- creator deduplication;
- cross-platform identity resolution;
- all P1 execution.

## 17. Stop Rules

Future P0 execution must obey all of the following:

1. Exactly four planned initial requests.
2. Stop each endpoint after its first normal response is saved.
3. Do not follow cursor, page, next-page or continuation markers.
4. Do not enter P1.
5. Do not convert returned terms into new API requests.
6. Do not expand sampling because a response appears rich or incomplete.
7. On failure, save the error fact and stop that endpoint; do not automatically retry.
8. After execution, stop for human Raw review.

## 18. Success Criteria

P0 succeeds by confirming four capability outcomes, not by maximizing volume:

| Endpoint | Success evidence |
| --- | --- |
| TT-15 | Actual `Steam Cleaner` query-suggestion yield and schema |
| TT-17 | Actual TikTok keyword-content yield, content types and first-page pagination state |
| IG-12 | Actual Google-indexed Instagram Reel yield and first-page pagination state |
| YT-10 | Actual YouTube mixed content yield and first-result-set continuation state |

Collectively, the four Raw responses must establish:

- actual Provider schemas;
- actual first-page/result-set item counts;
- a human-readable current-product relevance impression;
- returned pagination markers;
- enough evidence to decide whether each platform should enter P1.

## 19. Current Decision

```text
P0 PLAN READY FOR REVIEW
```

This document does **not** state `EXECUTION AUTHORIZED`.

Execution requires a later explicit decision after review of the request budget, credential handling, Raw Git safety gate and four frozen request shapes.
