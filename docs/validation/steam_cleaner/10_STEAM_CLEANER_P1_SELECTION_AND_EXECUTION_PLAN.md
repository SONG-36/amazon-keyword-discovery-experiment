# Steam Cleaner P1 Selection & Staged Execution Plan V0.1

**Status:** `P1A PLAN READY FOR REVIEW`

**Execution:** `NOT AUTHORIZED`

> **Chronology note:** This document is the pre-execution P1A plan. P1A was subsequently authorized and executed exactly within the frozen 16-request budget: TT-07=4, TT-10=3, IG-07=3, IG-15=2, YT-07=4. No retry, pagination, P1B, or reserve activation occurred. P1B remains not authorized. The factual P1A Raw analysis is intentionally deferred to the next analysis record.

## 1. Purpose

This document freezes the human-selected Steam Cleaner P1 representative items and defines a staged execution plan. P1A is limited to deeper Social Content evidence and stronger Consumer Voice evidence. It does not expand search demand, estimate market size or conversion, collect all comments or transcripts, implement ranking, or create an NLP pipeline.

No API request or P1 Raw acquisition is performed by this document.

## 2. Evidence Basis

Selection and current gaps come from:

- `docs/evidence/social/09_SOCIAL_P0_RAW_RESPONSE_ANALYSIS.md`
- `docs/evidence/social/06_SOCIAL_PLATFORM_RUNTIME_EVIDENCE_REAUDIT.md`
- `docs/validation/steam_cleaner/07_STEAM_CLEANER_SOCIAL_SAMPLING_PLAN.md`

Request contracts are resolved only from the migrated evidence under these current-project paths:

- `reference/scrape_creators_0810/runtime/TT-06/`
- `reference/scrape_creators_0810/runtime/TT-07/`
- `reference/scrape_creators_0810/runtime/TT-10/`
- `reference/scrape_creators_0810/runtime/IG-06/`
- `reference/scrape_creators_0810/runtime/IG-07/`
- `reference/scrape_creators_0810/runtime/IG-15/`
- `reference/scrape_creators_0810/runtime/YT-07/`
- `reference/scrape_creators_0810/runtime/YT-08/`
- `reference/scrape_creators_0810/runtime/YT-11/`

No old project or external documentation is used.

## 3. Human-selected Items

### 3.1 TikTok: four selected

| Ref | Content ID | Author | Scene | Selection reason | Status |
|---|---|---|---|---|---|
| T1 | `7669466006003207455` | `cleaningexpert72` | Portable handheld; high-temperature pressurized steam | Represents product form and mechanism/claim expression | `P1A SELECTED` |
| T2 | `7583922571544890655` | `shinewithme9877` | Car detailing | Distinct automotive scene with visible interaction | `P1A SELECTED` |
| T3 | `7676320690919771405` | `trutech` | Carpet, upholstery, sofa | Soft surfaces and a different product form | `P1A SELECTED` |
| T4 | `7668256982226193694` | `cleaningexpert72` | Washing-machine interior and odor | Non-standard appliance-interior pain point | `P1A SELECTED` |
| Reserve | `7638490102829714702` | `cleaningfairysharie33` | Tile and grout | Retained for later consideration | `RESERVE / NOT P1A SELECTED` |

### 3.2 Instagram: three selected

| Ref | Reel ID | Shortcode | Owner | Scene | Status |
|---|---|---|---|---|---|
| I1 | `3804145279163228627` | `DTLCfnmgOHT` | `diyplaybook` | Whole-home repeat use | `P1A SELECTED` |
| I2 | `3807655409931506530` | `DTXgmvoD9Ni` | `carolina.mccauley` | Couch deep cleaning and replacement avoidance | `P1A SELECTED` |
| I3 | `3867132140526321182` | `DWq0DFfkT4e` | `urbanhomeandstylee` | Grease and stubborn stains | `P1A SELECTED` |
| Reserve | `3849456681978274796` | `DVsBHT7kaPs` | `the.stock.list` | Large tank and accessories | `RESERVE / NOT P1A SELECTED` |

### 3.3 YouTube: four selected

| Ref | Video ID | Type | Title / purpose | Status |
|---|---|---|---|---|
| Y1 | `n9s9iRsYx7E` | Video | The Best Way to Clean Your Home with a Steam Cleaner; whole-home tutorial | `P1A SELECTED` |
| Y2 | `mLPp4yIHQTA` | Video | How to Steam Clean a Car Interior; detailed car guide | `P1A SELECTED` |
| Y3 | `_ilJdUQH5aQ` | Video | McCulloch MC1275 vs MC1375 vs MC1385; model comparison | `P1A SELECTED` |
| Y4 | `HPavJgOZl7E` | Short | 6 Ways You Can Use Your Steam Cleaner; compact multi-use expression | `P1A SELECTED` |
| Reserve | `G3j8maohiTs` | Short | PHUEUT upholstery Short | `RESERVE / NOT P1A SELECTED` |

## 4. Selection Rationale

The frozen set contains 4 TikToks, 3 Instagram Reels, and 4 YouTube resources: 11 representative items total. It is intentionally selected for product form, whole-home use, car, upholstery/couch, appliance interiors, grease/stains, long-form tutorials, model comparisons, and a short-form multi-use hook.

This is a human selection, not a ranking result and not a highest-view-count list. No fifth item is added to any platform.

## 5. Exact P1 Request Contracts

The shared Provider base URL is `https://api.scrapecreators.com`. Authentication is inherited in the request evidence and is frozen project-locally as:

```text
x-api-key: <API_KEY>
```

| Asset | Method and Provider path | Required seed | Observed configured locale | Optional/control parameters in evidence | Request pagination parameter | Response pagination marker observed in migrated runtime |
|---|---|---|---|---|---|---|
| TT-06 Video Info | `GET /v2/tiktok/video` | `url`: public TikTok video URL | `region=US` | `get_transcript`, `region`, `trim` (example `false`), `download_media`, `cache_max_age` | None | None at endpoint top level |
| TT-07 Transcript | `GET /v1/tiktok/video/transcript` | `url`: public TikTok video URL | `language=en` | `language`, `use_ai_as_fallback` | None | None |
| TT-10 Comments | `GET /v1/tiktok/video/comments` | `url`: public TikTok video URL | None | `cursor`, `trim` (example `false`) | `cursor` | `cursor`, `has_more` |
| IG-06 Post/Reel Info | `GET /v1/instagram/post` | `url`: public Instagram post/reel URL | `region=US` | `region`, `trim` (example `false`), `download_media`, `cache_max_age` | None | Conditional nested comment `page_info/end_cursor`; no detail request pagination control shown |
| IG-07 Transcript | `GET /v2/instagram/media/transcript` | `url`: public Instagram post/reel URL | None | `cache_max_age` | None | None |
| IG-15 Comments | `GET /v2/instagram/post/comments` | `url`: public Instagram post/reel URL | None | `cursor`, `include_replies` | `cursor` | `cursor` |
| YT-07 Video/Short Details | `GET /v1/youtube/video` | `url`: public YouTube video/Short URL | `language=en` | `language`, `cache_max_age` | None | None |
| YT-08 Transcript | `GET /v1/youtube/video/transcript` | `url`: public YouTube video/Short URL | `language=en` | `language`, `cache_max_age` | None | None |
| YT-11 Comments | `GET /v1/youtube/video/comments` | `url`: public YouTube video/Short URL | None | `continuationToken`, `order` | `continuationToken` | `continuationToken` |

The request evidence proves URL seed shape through Provider examples. Blank optional parameters are not promoted to required parameters. No contract is inferred beyond the migrated request and runtime evidence.

## 6. Selected-item Seed Resolution

Every required P1 request seed is resolved from an existing public/canonical URL field in the P0 Raw. No signed media, temporary CDN, avatar, download, or authenticated URL is used.

| Ref | Platform type | Public content ID | Required URL seed | Resolution |
|---|---|---|---|---|
| T1 | TikTok video | `7669466006003207455` | `https://www.tiktok.com/@cleaningexpert72/video/7669466006003207455` | `RESOLVED FROM P0 RAW` |
| T2 | TikTok video | `7583922571544890655` | `https://www.tiktok.com/@shinewithme9877/video/7583922571544890655` | `RESOLVED FROM P0 RAW` |
| T3 | TikTok video | `7676320690919771405` | `https://www.tiktok.com/@trutech/video/7676320690919771405` | `RESOLVED FROM P0 RAW` |
| T4 | TikTok video | `7668256982226193694` | `https://www.tiktok.com/@cleaningexpert72/video/7668256982226193694` | `RESOLVED FROM P0 RAW` |
| I1 | Instagram Reel | `3804145279163228627` | `https://www.instagram.com/reel/DTLCfnmgOHT/` | `RESOLVED FROM P0 RAW` |
| I2 | Instagram Reel | `3807655409931506530` | `https://www.instagram.com/reel/DTXgmvoD9Ni/` | `RESOLVED FROM P0 RAW` |
| I3 | Instagram Reel | `3867132140526321182` | `https://www.instagram.com/reel/DWq0DFfkT4e/` | `RESOLVED FROM P0 RAW` |
| Y1 | YouTube Video | `n9s9iRsYx7E` | `https://www.youtube.com/watch?v=n9s9iRsYx7E` | `RESOLVED FROM P0 RAW` |
| Y2 | YouTube Video | `mLPp4yIHQTA` | `https://www.youtube.com/watch?v=mLPp4yIHQTA` | `RESOLVED FROM P0 RAW` |
| Y3 | YouTube Video | `_ilJdUQH5aQ` | `https://www.youtube.com/watch?v=_ilJdUQH5aQ` | `RESOLVED FROM P0 RAW` |
| Y4 | YouTube Short | `HPavJgOZl7E` | `https://www.youtube.com/watch?v=HPavJgOZl7E` | `RESOLVED FROM P0 RAW` |

There are zero `P1_SEED_URL_UNRESOLVED` selected items.

## 7. Staged P1 Strategy

`P1A` is the first enrichment wave. It requests only information missing from P0. `P1B` may be considered only after factual P1A analysis.

TikTok already has caption, hashtags, author, metrics, and publish time, so TT-06 Detail is not planned. TikTok P1A targets transcripts and a scene-diverse comment subset.

Instagram already has rich captions, owner, metrics, and 137 embedded comments, so IG-06 Detail is not planned. Instagram P1A tests transcripts and whether selected dedicated comments add information beyond CTA-heavy previews.

YouTube Search lacks full descriptions, caption-track confirmation, richer metrics, and detail fields, so YT-07 Detail is required before any transcript or comment decision.

## 8. TikTok P1A

### 8.1 TT-07 Transcript

Maximum 4 requests, one each for T1, T2, T3, and T4. TT-06 Detail remains at 0 requests.

### 8.2 TT-10 Comments

Maximum 3 requests, one each for T2 car detailing, T3 carpet/upholstery/sofa, and T4 washing-machine interior. T1 comments are `DEFERRED`.

The goal is to observe actual questions, suitability questions, experiences, objections, alternate uses, and product questions across distinct scenes. Only the initial comment page is planned. `has_more=true` is recorded but never followed in P1A.

**TikTok P1A total:** `4 + 3 + 0 = 7` requests maximum.

## 9. Instagram P1A

### 9.1 IG-07 Transcript

Maximum 3 requests, one each for I1 whole-home, I2 couch, and I3 grease/stains.

### 9.2 IG-15 Comments

Maximum 2 requests, one each for I1 whole-home and I3 grease/stains. I2 dedicated comments are `DEFERRED`.

This bounded sample tests whether dedicated comments add independent questions, experiences, objections, or reactions beyond the existing embedded previews. Only the initial comment page is planned.

IG-06 Detail remains at 0 requests because IG-12 already exposes rich captions and metrics.

**Instagram P1A total:** `3 + 2 + 0 = 5` requests maximum.

## 10. YouTube P1A

YT-07 Detail is planned once for each of Y1, Y2, Y3, and Y4: 4 requests maximum.

P1A observes actual detail fields including full description, keywords, chapters, channel, likes, comment count, publish date, duration, caption-track metadata, and content type. Only fields actually returned will be treated as present.

**YouTube P1A total:** `4` requests maximum.

## 11. YouTube Transcript Gate

YT-08 is `NOT AUTHORIZED IN P1A`.

After YT-07, each selected item receives one factual `YT_TRANSCRIPT_ELIGIBILITY` status:

| Status | Basis |
|---|---|
| `ELIGIBLE` | YT-07 provides affirmative caption-track evidence. |
| `NOT ELIGIBLE` | YT-07 provides affirmative evidence that no usable track is available. |
| `UNKNOWN` | YT-07 does not resolve track availability. |

P1B may later consider YT-08 for up to three eligible long videos: Y1, Y2, and Y3. Y4 Short transcript remains `OPTIONAL / P1B`. This is not an authorization.

## 12. YouTube Comments Gate

YT-11 is `NOT AUTHORIZED IN P1A`.

P1B may later consider initial-page comments for Y1, Y2, and Y3, up to 3 requests, only after YT-07 establishes richer context and actual comment-count evidence. This is not an authorization.

## 13. P1A Request Budget

| Platform | Endpoint | Maximum requests |
|---|---|---:|
| TikTok | TT-07 Transcript | 4 |
| TikTok | TT-10 Comments | 3 |
| TikTok | TT-06 Detail | 0 |
| Instagram | IG-07 Transcript | 3 |
| Instagram | IG-15 Comments | 2 |
| Instagram | IG-06 Detail | 0 |
| YouTube | YT-07 Detail | 4 |
| YouTube | YT-08 Transcript | 0 |
| YouTube | YT-11 Comments | 0 |

Arithmetic validation:

```text
TikTok total   = 4 + 3 = 7
Instagram total = 3 + 2 = 5
YouTube total  = 4
Grand total    = 7 + 5 + 4 = 16
```

The maximum P1A request budget is exactly `16`. Each item/endpoint combination allows at most one request. There is no probe request, retry, fallback request, or pagination follow-up.

## 14. Raw Destination Plan

These paths are plans only; no file or directory is created in this round.

### 14.1 TikTok transcripts

```text
data/raw/social/p1/tiktok/transcripts/7669466006003207455.json
data/raw/social/p1/tiktok/transcripts/7583922571544890655.json
data/raw/social/p1/tiktok/transcripts/7676320690919771405.json
data/raw/social/p1/tiktok/transcripts/7668256982226193694.json
```

### 14.2 TikTok comments

```text
data/raw/social/p1/tiktok/comments/7583922571544890655_page_001.json
data/raw/social/p1/tiktok/comments/7676320690919771405_page_001.json
data/raw/social/p1/tiktok/comments/7668256982226193694_page_001.json
```

### 14.3 Instagram transcripts

```text
data/raw/social/p1/instagram/transcripts/3804145279163228627.json
data/raw/social/p1/instagram/transcripts/3807655409931506530.json
data/raw/social/p1/instagram/transcripts/3867132140526321182.json
```

### 14.4 Instagram comments

```text
data/raw/social/p1/instagram/comments/3804145279163228627_page_001.json
data/raw/social/p1/instagram/comments/3867132140526321182_page_001.json
```

### 14.5 YouTube details

```text
data/raw/social/p1/youtube/details/n9s9iRsYx7E.json
data/raw/social/p1/youtube/details/mLPp4yIHQTA.json
data/raw/social/p1/youtube/details/_ilJdUQH5aQ.json
data/raw/social/p1/youtube/details/HPavJgOZl7E.json
```

All 16 destinations remain under the existing recursive `data/raw/**` Git ignore boundary and are separate from P0 Raw.

## 15. Stop Rules

- Each planned item/endpoint is requested at most once.
- No automatic retry, transcript retry, comment pagination, page 2, fallback endpoint, reserve activation, or automatic P1B is allowed.
- HTTP or Provider failure is saved as an error fact for that item; no replacement item is requested.
- `notFound`, empty transcript, or empty comments are valid evidence and do not trigger another request.
- A pagination marker is recorded but never followed in P1A.

## 16. Success Criteria

TikTok P1A should establish transcript availability and readable incremental content for four selected videos, and whether three first comment pages contain questions, experiences, objections, alternate uses, or product questions.

Instagram P1A should establish whether transcripts materially add to captions and whether dedicated comments are more independent and information-rich than embedded previews or remain CTA-heavy.

YouTube P1A should establish which description, keyword, chapter, metric, and caption-track fields appear for four items, then assign factual transcript eligibility and prepare later comment decisions.

Success does not require every endpoint to return content. Empty or not-found responses remain valid factual outcomes.

## 17. P1B Candidate Scope

P1B is recorded but `NOT AUTHORIZED`:

| Candidate work | Maximum or condition |
|---|---|
| YT-08 Transcript | Up to 3 eligible long videos after YT-07 evidence |
| YT-11 Comments | Up to 3 selected long videos after YT-07 context |
| TT-06 Detail | Only if an actual P1A gap remains |
| IG-06 Detail | Only if an actual P1A gap remains |
| IG-15 couch comments | Only if dedicated comments show clear incremental value |
| TT-10 handheld comments | Only if more Consumer Voice coverage is needed |

TikTok tile/grout, Instagram large tank/accessories, and YouTube PHUEUT upholstery Short remain reserve items and are `NOT AUTHORIZED`.

## 18. Post-P1A Analysis Gate

After future P1A Raw acquisition, a separate factual analysis should compare caption versus transcript, embedded versus dedicated comments, Search metadata versus Detail, and platform-specific Consumer Voice.

Limited human-readable labeling remains allowed. Cleaning, NLP, semantic clustering, sentiment models, keyword ranking, and composite scores remain outside the gate.

## 19. Four-signal Purpose

| Signal | Current state | P1A purpose |
|---|---|---|
| Search Demand | `STRONG INITIAL COVERAGE` | Not expanded by P1A |
| Product Market | `STRONG INITIAL COVERAGE` | Not rebuilt by P1A |
| Social Content | `STRONG INITIAL COVERAGE` | Deepen expression and transcript/detail evidence |
| User Feedback | `PARTIAL COVERAGE` | Improve with bounded dedicated comment evidence |

## 20. Current Decision

```text
HUMAN SELECTION FROZEN
P1A PLAN READY FOR REVIEW
P1A EXECUTION NOT AUTHORIZED
P1B NOT AUTHORIZED
```

The next gate is human review of this frozen plan. No API execution follows automatically.
