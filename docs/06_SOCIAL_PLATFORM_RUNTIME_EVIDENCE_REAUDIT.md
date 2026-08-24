# Social Platform Runtime Evidence Re-audit V0.1

**Status:** FACTUAL RUNTIME EVIDENCE RE-AUDIT / CURRENT-BUSINESS MAPPING  
**Evidence base:** Migrated and frozen Scrape Creators 0810 runtime evidence  
**Platforms:** TikTok, Instagram, YouTube  
**Endpoint scope:** 18 selected endpoints

- Based on migrated frozen 0810 runtime evidence.
- No API was rerun and no API credit was consumed.
- Old runtime seeds are not treated as `Steam Cleaner` market evidence.
- This report evaluates endpoint capability and current-business relevance only.
- No Cleaning, NLP, Semantic Merge, Keyword Ranking, or candidate-keyword extraction was performed.

## 1. Critical Evidence Boundary

The 0810 packages are Provider Runtime / Contract reconnaissance evidence. Their request seeds were selected for the earlier runtime campaign and are not guaranteed to be `Steam Cleaner`.

Therefore, this report does not:

- treat old keywords as `Steam Cleaner` demand;
- treat old videos or posts as `Steam Cleaner` market samples;
- treat old comments as `Steam Cleaner` consumer feedback;
- derive `Steam Cleaner` candidate keywords from old payload text;
- make current-product market conclusions.

The permitted inference is limited to **CAPABILITY / DATA VALUE**: actual response shape, natural-language fields, public-performance fields, pagination, evidence density, inherited boundaries, and whether an endpoint is worth rerunning later with a controlled `Steam Cleaner` seed.

## 2. Evidence Sources

Only the target-side migrated copy was used:

- `reference/scrape_creators_0810/runtime/`
- `reference/scrape_creators_0810/docs/01_97_API_资产总表.md`
- `reference/scrape_creators_0810/docs/05_97 API L0 Candidate Classification.md`
- `reference/scrape_creators_0810/docs/08_97_API_RUNTIME_SMOKE_RESULTS.md`
- `reference/scrape_creators_0810/MIGRATION_MANIFEST.md`
- `reference/scrape_creators_0810/HOLD_RESOLUTION.md`
- `reference/scrape_creators_0810/MIGRATION_EXECUTION.md`

The old 0810 project was not accessed. No provenance gap required fallback to the old source workspace.

## 3. Audit Method and Status Language

For every endpoint, the audit checks identity, migrated evidence form, actual input type, response structure, natural-language fields, public metrics, pagination, four-signal mapping, information density, and rerun priority.

Business mapping uses only:

- `DIRECT`
- `SUPPORTING`
- `WEAK / INDIRECT`
- `NOT APPLICABLE`

Information density uses `HIGH`, `MEDIUM`, or `LOW`. Rerun priority uses `P0 — SHOULD RE-RUN`, `P1 — CONDITIONAL / FOLLOW-UP`, `P2 — OPTIONAL`, or `DROP FOR CURRENT EXPERIMENT`.

File size is recorded as evidence inventory only and is not used to score information density.

## 4. First-Pass Evidence Package Inventory

All 18 selected runtime directories were found and parsed. All have `PROVENANCE.json` and `summary.json`. Ten redacted packages have `SANITIZATION_REPORT.md`; the eight `READY_TO_COPY` packages correctly have no sanitization report. TT-22, IG-14, and YT-14 also have `PROVENANCE_NOTE.md` for inherited legacy request/identity limitations.

| ID | Platform / endpoint | Migration recommendation | Runtime status | Final response form | Request evidence | Provenance / sanitization | Raw payload bytes |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| TT-06 | TikTok Video Info | `COPY_WITH_REDACTION` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; URL seed, `region=US`, `trim=false` | Provenance yes; sanitization yes | 65,366 |
| TT-07 | TikTok Transcript | `READY_TO_COPY` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; URL seed, `language=en` | Provenance yes; sanitization not required | 1,197 |
| TT-10 | TikTok Comments | `COPY_WITH_REDACTION` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; URL seed, `trim=false` | Provenance yes; sanitization yes | 65,989 |
| TT-15 | TikTok Search Suggestions | `READY_TO_COPY` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; query seed | Provenance yes; sanitization not required | 979 |
| TT-17 | TikTok Search by Keyword | `COPY_WITH_REDACTION` | HTTP 200 / success | `response.json` | Summary request reference; authoritative raw linked by provenance | Provenance yes; sanitization yes | 2,645,862 |
| TT-18 | TikTok Top Search | `COPY_WITH_REDACTION` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; query seed | Provenance yes; sanitization yes | 1,059,652 |
| TT-22 | TikTok Trending Feed | `COPY_WITH_REDACTION` | HTTP 200 / success | `response.json` | No migrated request file; legacy note | Provenance plus note; sanitization yes | 157,764 |
| IG-06 | Instagram Post/Reel Info | `COPY_WITH_REDACTION` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; URL seed, `region=US` | Provenance yes; sanitization yes | 19,798 |
| IG-07 | Instagram Transcript | `READY_TO_COPY` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; URL seed | Provenance yes; sanitization not required | 445 |
| IG-09 | Instagram Popular Search | `READY_TO_COPY` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; query seed | Provenance yes; sanitization not required | 263 |
| IG-12 | Instagram Search Reels | `COPY_WITH_REDACTION` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; query seed | Provenance yes; sanitization yes | 24,344 |
| IG-14 | Instagram Trending Reels | `COPY_WITH_REDACTION` | HTTP 200 / success | `response.json` | No migrated request file; legacy note | Provenance plus note; sanitization yes | 78,665 |
| IG-15 | Instagram Comments | `COPY_WITH_REDACTION` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; URL seed | Provenance yes; sanitization yes | 5,531 |
| YT-07 | YouTube Video/Short Details | `COPY_WITH_REDACTION` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; URL seed plus language | Provenance yes; sanitization yes | 15,086 |
| YT-08 | YouTube Transcript | HTTP/contract evidence `READY_TO_COPY` | HTTP 200 / `success=true`, `notFound=true` | `bru-run.json` embedded response | Embedded GET; URL seed plus language | Provenance yes; sanitization not required | 168 |
| YT-10 | YouTube Search | `READY_TO_COPY` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; query seed | Provenance yes; sanitization not required | 31,875 |
| YT-11 | YouTube Comments | `READY_TO_COPY` | HTTP 200 / success | `bru-run.json` embedded response | Embedded GET; URL seed | Provenance yes; sanitization not required | 17,382 |
| YT-14 | YouTube Trending Shorts | `READY_TO_COPY` | HTTP 200 / success | `response.json` | No migrated request file; legacy note | Provenance plus note; sanitization not required | 94,570 |

Migration verification is `PASS` for all 18 packages. No final evidence file is missing. The three legacy provenance notes document limitations without invalidating endpoint identity. YT-08 is a special case: transport and Provider contract succeeded, but its old seed produced `notFound=true`, so it is not positive transcript-content evidence.

## 5. Shared Per-endpoint Interpretation Rules

- `OLD RUNTIME SEED` means the request type is known but its old value is not reused as current-product evidence.
- Views, likes, comments, shares, favorites, array order, `Top`, and `Trending` are public content/platform signals only. They are not purchase demand, conversion, GMV, or absolute search volume.
- `PAGINATION OBSERVED` means a cursor/token/next marker appears in this response.
- `NO PAGINATION OBSERVED IN THIS RESPONSE` does not claim that an endpoint can never paginate.
- Comment samples are not all consumers; search samples are not a complete market.

## 6. TikTok Runtime Analysis

### 6.1 TT-15 Search Suggestions

- **Identity / old role / risk:** TikTok query-suggestion capability; old role was seed-expression discovery. Mandatory boundary: suggestions are not search volume, purchase demand, GMV, or conversion.
- **Actual input:** GET with `query=<OLD RUNTIME SEED>`; no locale or pagination parameter was present in migrated request evidence.
- **Response shape:** Top level `success`, credit metadata, and `suggestions`. `suggestions` is a 10-item list with `language`, `position`, `score`, and `text`.
- **Natural language:** `suggestions[].text` covers 10/10, with observed lengths 13–33 characters.
- **Public performance / trend:** `position` covers 10/10 with values 0–9; `score` covers 10/10. Score meaning and stability are not established. No volume field exists.
- **Pagination:** NO PAGINATION OBSERVED IN THIS RESPONSE.
- **Four-signal mapping:** ① Search Demand `DIRECT` because it returns query expressions; ② Product Market `WEAK / INDIRECT`; ③ Social Content `SUPPORTING` as a seed for later content search; ④ Consumer Voice `NOT APPLICABLE`.
- **Information density:** `HIGH` for compact, direct expression discovery despite only 10 items.
- **Rerun:** `P0 — SHOULD RE-RUN`. It is the lowest-cost direct TikTok expression source for a controlled `Steam Cleaner` seed.

### 6.2 TT-17 Search by Keyword

- **Identity / old role / risk:** Keyword-seeded TikTok content search; old role was seed discovery. Search sample does not represent the complete market or stable platform ranking.
- **Actual input:** Package provenance identifies keyword search with an `OLD RUNTIME SEED`; the target package has a summary request reference and standalone authoritative `response.json`, not an embedded request object.
- **Response shape:** Top-level `success`, credit metadata, `search_item_list`, `cursor`, `has_more`. The list contains 30 wrapper items, each with `aweme_info`; observed content types include `video` and `sound_sync`, and `aweme_type` includes 0 and 55.
- **Natural language:** `aweme_info.desc` covers 30/30 and ranges 29–948 characters. Author nickname, music title, hashtag metadata (`text_extra`, `content_desc_extra`, `cha_list`) and other caption-linked fields are also present.
- **Public performance / trend:** Each result exposes `create_time`, UTC time, and `statistics` including `play_count`, `digg_count`, `comment_count`, `share_count`, and `collect_count`.
- **Pagination:** PAGINATION OBSERVED: `cursor=30`, `has_more=1`.
- **Four-signal mapping:** ① Search Demand `SUPPORTING` through keyword-matched content/captions, not query volume; ② Product Market `SUPPORTING` when content visibly expresses products; ③ Social Content `DIRECT`; ④ Consumer Voice `WEAK / INDIRECT` because only comment counts, not comment bodies, are returned.
- **Information density:** `HIGH`: 30 rich captions, hashtag structures, public metrics, time, and continuation state in one request.
- **Rerun:** `P0 — SHOULD RE-RUN`. This is TikTok's primary controlled product-seeded content-discovery endpoint.

### 6.3 TT-18 Top Search

- **Identity / old role / risk:** Query-seeded “Top Search” content surface. The inherited boundary is mandatory: Top semantics and coverage are unknown; it is not fixed official ranking, search volume, purchase demand, GMV, or conversion.
- **Actual input:** GET with `query=<OLD RUNTIME SEED>`.
- **Response shape:** Top-level `success`, credit metadata, `items`, and `cursor`. `items` contains 45 records with author, content type, description, content ID, media, region, `is_top`, commerce flags, statistics, and URL fields.
- **Natural language:** `items[].desc` covers 45/45 with lengths 29–777; author nickname and music title also appear.
- **Public performance / trend:** All 45 expose create time and statistics for collect, comment, digg, play, and share. `is_top` exists, but no explicit rank, relevance score, search volume, relative growth, or defined trend window was observed.
- **Pagination:** A top-level `cursor=30` is observed; no `has_more` field appears. This is pagination evidence but not proof of complete continuation behavior.
- **Four-signal mapping:** ① Search Demand `SUPPORTING` but strength semantics are uncertain; ② Product Market `SUPPORTING`; ③ Social Content `DIRECT`; ④ Consumer Voice `WEAK / INDIRECT`.
- **Information density:** `HIGH` for 45 captioned content objects with metrics; evidence-strength interpretability remains weak.
- **Rerun:** `P2 — OPTIONAL`. Useful only if a later experiment specifically tests whether this surface adds content beyond TT-17.

### 6.4 TT-22 Trending Feed

- **Identity / old role / risk:** Broad TikTok Trending Feed, not keyword-seeded in migrated evidence. Legacy request provenance is incomplete. It is not guaranteed globally uniform, non-personalized, or fixed-window.
- **Actual input:** No request file is preserved in the target package; `PROVENANCE_NOTE.md` establishes endpoint identity while retaining `request_file=null` lineage.
- **Response shape:** Top-level `success`, credit metadata, `aweme_list`; 16 items with author, ID, description, media, region, time, public statistics, commerce flags, and optional image-post data.
- **Natural language:** `aweme_list[].desc` covers 16/16, length 9–163; author nickname and music title also appear.
- **Public performance / trend:** Each item has create time and play, digg, comment, share, and collect counts. No rank, trend score, fixed window, or growth field was observed.
- **Pagination:** NO PAGINATION OBSERVED IN THIS RESPONSE.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `WEAK / INDIRECT`; ③ Social Content `DIRECT` for broad content reconnaissance; ④ Consumer Voice `WEAK / INDIRECT`.
- **Information density:** `MEDIUM`: text and metrics are useful, but only 16 broad, non-product-seeded items are returned.
- **Rerun:** `P2 — OPTIONAL`. It does not serve the minimal product-seeded flow unless broad trend context is explicitly requested.

### 6.5 TT-06 Video Info

- **Identity / old role / risk:** Single TikTok video detail enrichment. Signed media URLs were redacted without removing business fields.
- **Actual input:** GET with `url=<OLD RUNTIME SEED>`, `region=US`, `trim=false`.
- **Response shape:** Top-level `aweme_detail` plus success/credit metadata. It exposes content identity, author, `desc`, hashtags/text extras, music, video details, region, commerce/anchor structures, and public statistics.
- **Natural language:** One `desc` of 93 characters in this sample, author profile text, music title, hashtag metadata, and suggestion/anchor text.
- **Public performance / trend:** Create time plus play, digg, comment, share, and collect counts.
- **Pagination:** NOT APPLICABLE for a single entity.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `SUPPORTING`; ③ Social Content `DIRECT`; ④ Consumer Voice `WEAK / INDIRECT` through counts only.
- **Information density:** `MEDIUM`: rich single-entity metadata, but TT-17 already returns many of the same content and statistics fields.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. Use only for selected TT-17 items when required fields are missing or identity needs confirmation.

### 6.6 TT-07 Transcript

- **Identity / old role / risk:** Single-video transcript enrichment; availability depends on the selected media and Provider extraction.
- **Actual input:** GET with `url=<OLD RUNTIME SEED>`, `language=en`.
- **Response shape:** Top-level `id`, URL, and `transcript` plus success/credit metadata.
- **Natural language:** One plain transcript string, 966 characters. No segment list, timestamps, speaker labels, or word timing was observed.
- **Public performance / trend:** None.
- **Pagination:** NOT APPLICABLE.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `SUPPORTING`; ③ Social Content `DIRECT`; ④ Consumer Voice `NOT APPLICABLE` unless the video itself is explicitly testimonial.
- **Information density:** `HIGH` for semantic content relative to a caption, despite the unsegmented shape.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. High-value enrichment for a small human-selected video sample; not required for every result.

### 6.7 TT-10 Comments

- **Identity / old role / risk:** Single-video Consumer Voice sample. Comments are not all consumers and the response is not a complete comment corpus.
- **Actual input:** GET with `url=<OLD RUNTIME SEED>`, `trim=false`.
- **Response shape:** 20 `comments` plus cursor, `has_more`, `total`, status and filtering metadata. Each comment includes ID, `text`, user, create time, digg count, reply/thread metadata, and moderation/translation flags.
- **Natural language:** `comments[].text` covers 20/20, length 7–124; user nickname is present.
- **Public performance / trend:** Comment create time and digg count; reply totals/thread fields are present.
- **Pagination:** PAGINATION OBSERVED: `cursor=20`, `has_more=1`, reported `total=65`.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `SUPPORTING`; ③ Social Content `SUPPORTING`; ④ Consumer Voice `DIRECT`.
- **Information density:** `HIGH`: 20 direct comment texts plus engagement and continuation evidence.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. Call only for representative TT-17-selected videos.

## 7. Instagram Runtime Analysis

### 7.1 IG-09 Popular Search

- **Identity / old role / risk:** Query-seeded Instagram topic/popular surface, not a global unseeded trend feed. “Popular” semantics are not quantified as search volume or demand.
- **Actual input:** GET with `query=<OLD RUNTIME SEED>`.
- **Response shape:** Topic-level `query`, `title`, `total_media_count`, `description`, `suggested_terms`, `posts`, `cursor`, `has_more`, `end_of_pagination`.
- **Natural language:** Query/title are present; description is null. In this response, `suggested_terms=[]` and `posts=[]`.
- **Public performance / trend:** `total_media_count=109000` is present, but no item-level score, rank, growth, or trend window exists. It is not interpreted as search volume or purchase demand.
- **Pagination:** Terminal response: `cursor=null`, `has_more=false`, `end_of_pagination=true`.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `NOT APPLICABLE` in this empty sample; ③ Social Content `WEAK / INDIRECT`; ④ Consumer Voice `NOT APPLICABLE`.
- **Information density:** `LOW`: the old response contains topic metadata but zero suggested terms and zero posts.
- **Rerun:** `DROP FOR CURRENT EXPERIMENT`. IG-12 provides actual keyword-seeded content evidence with pagination.

### 7.2 IG-12 Search Reels

- **Identity / old role / risk:** Keyword search over Google-indexed Instagram Reels. Google-indexed Reels are not complete Instagram-native search, and ranking/coverage remain unknown.
- **Actual input:** GET with `query=<OLD RUNTIME SEED>`.
- **Response shape:** 10 `reels` plus `next_page`. Reel schema includes ID/shortcode, caption, owner, product/media type, URL/media, location, taken time, views/plays, likes, comment count, and an embedded comments list.
- **Natural language:** Caption covers 10/10, length 77–1153. Embedded comments contain 33 text records across the reels, length 4–224.
- **Public performance / trend:** View count, like count, comment count and taken time are present; no rank, relevance score, or trend-growth field was observed.
- **Pagination:** PAGINATION OBSERVED: `next_page=2`.
- **Four-signal mapping:** ① Search Demand `SUPPORTING`; ② Product Market `SUPPORTING`; ③ Social Content `DIRECT`; ④ Consumer Voice `SUPPORTING` through embedded comments, subject to sample coverage.
- **Information density:** `HIGH`: rich captions, metrics, comments, and a next-page marker in 10 keyword-matched records.
- **Rerun:** `P0 — SHOULD RE-RUN`. It is Instagram's strongest evidenced product-seeded discovery endpoint despite Google-indexed coverage limits.

### 7.3 IG-14 Trending Reels

- **Identity / old role / risk:** Broad Trending Reels surface with a legacy request-provenance limitation. No keyword seed is established in the migrated package.
- **Actual input:** No request file is preserved; endpoint identity is supported by package/provenance records.
- **Response shape:** 32 `reels` with ID/shortcode, caption, user, product/media type, taken time, likes/comments, play-related fields, and media resources.
- **Natural language:** Caption path appears for all 32 records, with string lengths 3–1917 where non-null.
- **Public performance / trend:** Like and comment counts are present. `play_count` exists but is null in all 32 migrated items. No explicit rank, order, trend score, growth, or time-window field was observed.
- **Pagination:** NO PAGINATION OBSERVED IN THIS RESPONSE.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `WEAK / INDIRECT`; ③ Social Content `DIRECT` for broad discovery; ④ Consumer Voice `WEAK / INDIRECT` through counts only.
- **Information density:** `HIGH` at the content-record level, but trend semantics are `SEMANTICS UNCERTAIN`.
- **Rerun:** `P2 — OPTIONAL`. It is not needed for the minimum product-seeded flow.

### 7.4 IG-06 Post/Reel Info

- **Identity / old role / risk:** Single Post/Reel detail endpoint. Signed CDN/media URLs were redacted; response also embeds a limited comment preview.
- **Actual input:** GET with `url=<OLD RUNTIME SEED>`, `region=US`.
- **Response shape:** Main media object at `data.xdt_shortcode_media`; caption edges, owner/media fields, public counts, nine parent-comment edges, two preview-comment edges, related profiles, and comment page info are present.
- **Natural language:** One caption text, nine parent-comment texts and two preview-comment texts; media title is empty in this sample.
- **Public performance / trend:** Video view/play counts and taken timestamp are present; comment-like metadata exists in nested comment objects.
- **Pagination:** PAGINATION OBSERVED inside parent comments: `has_next_page=true` and non-null `end_cursor`; sampled threaded-comment page markers are terminal.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `SUPPORTING`; ③ Social Content `DIRECT`; ④ Consumer Voice `SUPPORTING` through embedded comment text.
- **Information density:** `HIGH` for one entity because it combines caption, metrics and comment previews.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. Use for selected IG-12 reels when detail or embedded comments justify the extra call.

### 7.5 IG-07 Transcript

- **Identity / old role / risk:** Single Instagram media transcript; transcript availability and completeness remain media-dependent.
- **Actual input:** GET with `url=<OLD RUNTIME SEED>`.
- **Response shape:** `transcripts` list with one object containing `id`, `shortcode`, and `text`.
- **Natural language:** One 290-character transcript string. No segments, timestamps, or speaker labels were observed.
- **Public performance / trend:** None.
- **Pagination:** NOT APPLICABLE.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `SUPPORTING`; ③ Social Content `DIRECT`; ④ Consumer Voice `NOT APPLICABLE` unless the source media is testimonial.
- **Information density:** `MEDIUM`: useful text enrichment, but shorter and less structured than TikTok's observed transcript.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. Use selectively after IG-12/IG-06.

### 7.6 IG-15 Comments

- **Identity / old role / risk:** Dedicated Instagram comment sample. Provider quantity/reliability and completeness are bounded by the returned page and cursor.
- **Actual input:** GET with `url=<OLD RUNTIME SEED>`.
- **Response shape:** 15 `comments` plus a top-level cursor. Comment schema: `id`, `text`, user, created time, like count, child-comment count.
- **Natural language:** `comments[].text` covers 15/15, length 6–201.
- **Public performance / trend:** Comment like count, created time, and child-comment count.
- **Pagination:** PAGINATION OBSERVED: non-empty string cursor. No `has_more` field appears in this response.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `SUPPORTING`; ③ Social Content `SUPPORTING`; ④ Consumer Voice `DIRECT`.
- **Information density:** `HIGH` for direct Consumer Voice, with only 15 comments in the observed page.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. Use on a small representative IG-12 reel sample.

## 8. YouTube Runtime Analysis

### 8.1 YT-10 Search

- **Identity / old role / risk:** Keyword-seeded mixed YouTube search. Coverage and ranking across resource types are unknown.
- **Actual input:** GET with `query=<OLD RUNTIME SEED>`.
- **Response shape:** Top-level lists for videos, channels, playlists, shorts, shelves, lives, plus `continuationToken`. This response contains 25 videos, 55 shorts, 3 channels, and zero playlists/shelves/lives.
- **Natural language:** Video titles 25/25; Short titles 55/55; three channel descriptions. Video/Short search items do not expose full descriptions in this response.
- **Public performance / trend:** View counts cover all 25 videos and 55 Shorts; publish time covers all videos but only one Short in this sample. No relevance score, explicit rank, or growth field was observed.
- **Pagination:** PAGINATION OBSERVED: non-empty `continuationToken`.
- **Four-signal mapping:** ① Search Demand `SUPPORTING`; ② Product Market `SUPPORTING`; ③ Social Content `DIRECT`; ④ Consumer Voice `WEAK / INDIRECT` through aggregate views only.
- **Information density:** `HIGH`: 83 returned resources plus continuation, though only videos and Shorts are directly useful for product-content sampling.
- **Rerun:** `P0 — SHOULD RE-RUN`. Filter human selection to video and Short resources before enrichment.

### 8.2 YT-14 Trending Shorts

- **Identity / old role / risk:** Broad Trending Shorts feed with legacy request provenance. It is not product-seeded.
- **Actual input:** No request file is preserved; endpoint identity is established by the target package and provenance note.
- **Response shape:** 55 Shorts with title, description, channel, keywords, category/genre, metrics, publish date, duration, caption tracks and media fields.
- **Natural language:** Title covers 55/55; description path appears across 55 records with non-null lengths 32–2789; keywords are present on some records.
- **Public performance / trend:** View, like and comment count fields plus publish date. No explicit rank, trend score, relative growth, or fixed trend window was observed.
- **Pagination:** NO PAGINATION OBSERVED IN THIS RESPONSE.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `WEAK / INDIRECT`; ③ Social Content `DIRECT` for broad content; ④ Consumer Voice `WEAK / INDIRECT`.
- **Information density:** `HIGH` at the content-record level; trend-strength semantics remain uncertain.
- **Rerun:** `P2 — OPTIONAL`. Exclude from the minimal product-seeded flow unless broad Shorts context is needed.

### 8.3 YT-07 Video/Short Details

- **Identity / old role / risk:** Complete single video/Short detail enrichment. One signed caption/media URL was redacted while content fields remain.
- **Actual input:** GET with `url=<OLD_RUNTIME SEED>` plus language parameter.
- **Response shape:** 29 top-level fields, including type/ID, title, description, comments/likes/views, publish date, channel, chapters, keywords, genre, duration, caption tracks and most-replayed data. Observed type is `video`.
- **Natural language:** Title plus a 2,538-character description, 8 chapter titles, 6 keywords, and 12 watch-next titles.
- **Public performance / trend:** View and like counts, comment count field, publish date, duration, and most-replayed structure.
- **Pagination:** NOT APPLICABLE for the primary entity.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `SUPPORTING`; ③ Social Content `DIRECT`; ④ Consumer Voice `WEAK / INDIRECT` through counts only.
- **Information density:** `HIGH`: materially richer than YT-10 search items.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. Use for human-selected YT-10 video/Short results.

### 8.4 YT-08 Transcript

- **Identity / old role / risk:** YouTube transcript contract endpoint; caption availability is seed-dependent.
- **Actual input:** GET with `url=<OLD RUNTIME SEED>` plus language parameter.
- **Response shape:** HTTP 200 and `success=true`, but payload contains `type=video` and `notFound=true`; no transcript field or segment list is present.
- **Natural language:** NOT OBSERVED in this runtime sample.
- **Public performance / trend:** None.
- **Pagination:** NOT APPLICABLE.
- **Four-signal mapping:** ① Search Demand `NOT APPLICABLE`; ② Product Market `WEAK / INDIRECT`; ③ Social Content `SUPPORTING` as an unconfirmed enrichment capability; ④ Consumer Voice `NOT APPLICABLE`.
- **Information density:** `LOW` in the frozen evidence because no transcript text was returned.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. Only retry for a selected YT-10/YT-07 item with an observed caption track; content capability remains not positively validated by this old sample.

### 8.5 YT-11 Comments

- **Identity / old role / risk:** Dedicated YouTube comments sample; page and reply-token limits prevent completeness assumptions.
- **Actual input:** GET with `url=<OLD RUNTIME SEED>`.
- **Response shape:** 20 comments plus top-level `continuationToken`. Each comment has author, `content`, engagement, published time, reply level, and optional `repliesContinuationToken`.
- **Natural language:** `comments[].content` covers 20/20, length 23–1510.
- **Public performance / trend:** Comment publish time and engagement likes.
- **Pagination:** PAGINATION OBSERVED: top-level continuation token plus reply-continuation tokens on 12/20 comments.
- **Four-signal mapping:** ① Search Demand `WEAK / INDIRECT`; ② Product Market `SUPPORTING`; ③ Social Content `SUPPORTING`; ④ Consumer Voice `DIRECT`.
- **Information density:** `HIGH`: longest observed comment-text range and both top-level/reply continuation evidence.
- **Rerun:** `P1 — CONDITIONAL / FOLLOW-UP`. Use only for representative YT-10-selected content.

## 9. Platform-level Capability Summary

### 9.1 TikTok

- **Search / Discovery:** TT-15 provides direct suggestions; TT-17 is the strongest keyword-content search; TT-18 is a secondary top-labelled surface with uncertain semantics.
- **Content Expression:** TT-17 captions are rich; TT-07 transcript is semantically denser than a caption but unsegmented.
- **Public Performance:** Play, digg, comment, share and collect counts plus publish time are broadly present in search/detail/feed responses.
- **Trend:** TT-18 and TT-22 provide labelled surfaces and public metrics, but no fixed window, relative growth, absolute volume, or interpretable official rank.
- **Consumer Voice:** TT-10 supplies direct comments, likes, total and continuation.
- **Coverage Boundary:** Search and comment pages are samples; feed personalization/uniformity is unknown; Top semantics are unresolved.

### 9.2 Instagram

- **Search / Discovery:** IG-12 is the strongest observed content search, but it is Google-indexed rather than complete native search. IG-09 returned no posts or suggestions in the frozen sample.
- **Content Expression:** IG-12 captions are rich; IG-07 adds a short unsegmented transcript; IG-06 combines caption and comment preview.
- **Public Performance:** Views/plays, likes, comments and timestamps are available depending on endpoint.
- **Trend:** IG-14 supplies broad content labelled Trending but no rank, score, window or growth field.
- **Consumer Voice:** IG-15 provides dedicated comments and cursor; IG-12/IG-06 also embed limited comment text.
- **Coverage Boundary:** Google indexing is incomplete by design; comment page size is limited; IG-14 request provenance and trend semantics are incomplete.

### 9.3 YouTube

- **Search / Discovery:** YT-10 is strong keyword search with videos, Shorts, channels and continuation; videos/Shorts are the relevant product-content resources.
- **Content Expression:** YT-07 description/chapters/keywords are rich. YT-08 transcript content was not found in the old sample, so transcript value remains conditional.
- **Public Performance:** Views, likes, comment counts and publish dates are strong in detail/trending records; YT-10 search has views and partial time.
- **Trend:** YT-14 has broad Shorts and metrics but no rank, score, growth or fixed window.
- **Consumer Voice:** YT-11 returns 20 comments, likes, publish time, top-level continuation and reply continuation.
- **Coverage Boundary:** YT-10 mixed-resource ranking is unknown; YT-08 depends on caption availability; Trending Shorts provenance/window semantics are limited.

## 10. Cross-platform Capability Matrix

| Platform | Endpoint | Discovery | Natural-language text | Transcript | Comments | Performance metrics | Trend evidence | Pagination | Primary business signal | Density | Rerun | Major boundary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TikTok | TT-15 Suggestions | Direct query expressions | Suggestion text | No | No | Position, score | Score semantics unknown | None observed | ① | HIGH | P0 | Suggestions != volume/demand |
| TikTok | TT-17 Keyword Search | Keyword content search | Captions, hashtags, author/music text | No | Count only | Play/digg/comment/share/collect/time | Search order only | Cursor + has_more | ③, supports ① | HIGH | P0 | Search sample incomplete |
| TikTok | TT-18 Top Search | Query-seeded top surface | Description | No | Count only | Play/digg/comment/share/collect/time | Top label; no rank/window/growth | Cursor only | ③ | HIGH | P2 | Top semantics unknown |
| TikTok | TT-22 Trending Feed | Broad feed | Description | No | Count only | Play/digg/comment/share/collect/time | Labelled feed only | None observed | ③ | MEDIUM | P2 | Uniformity/personalization/window unknown |
| TikTok | TT-06 Video Info | Single detail | Caption/profile/hashtag text | No | Count only | Full public stats/time | None | N/A | ③ | MEDIUM | P1 | Mostly enrichment after search |
| TikTok | TT-07 Transcript | Single URL | 966-char transcript | Yes, unsegmented | No | None | None | N/A | ③ | HIGH | Availability/completeness unknown |
| TikTok | TT-10 Comments | Single URL | 20 comment texts | No | Direct | Digg/reply/time | None | Cursor + has_more | ④ | HIGH | P1 | Sample != all consumers |
| Instagram | IG-09 Popular Search | Query topic surface | Query/title only | No | No | Total media count | Popular semantics uncertain | Terminal | ① weak | LOW | Drop | Zero posts/suggestions in sample |
| Instagram | IG-12 Search Reels | Google-indexed query search | 10 captions + embedded comments | No | 33 embedded | Views/likes/comments/time | Search order only | next_page | ③, supports ①/④ | HIGH | P0 | Not complete native search |
| Instagram | IG-14 Trending Reels | Broad trending surface | 32 captions | No | Count only | Likes/comments; plays null | No rank/window/score/growth | None observed | ③ | HIGH | P2 | Trend semantics + provenance limited |
| Instagram | IG-06 Post/Reel Info | Single detail | Caption + comment preview | No | 11 text edges | Views/plays/time | None | Comment cursor | ③/④ | HIGH | P1 | Single-entity preview only |
| Instagram | IG-07 Transcript | Single URL | 290-char transcript | Yes, unsegmented | No | None | None | N/A | ③ | MEDIUM | P1 | Media-dependent, no timing |
| Instagram | IG-15 Comments | Single URL | 15 comment texts | No | Direct | Likes/replies/time | None | Cursor | ④ | HIGH | P1 | Page/cap reliability boundary |
| YouTube | YT-10 Search | Mixed keyword search | 25 video + 55 Short titles; channel descriptions | No | No | Views; partial publish time | Search order only | Continuation | ③, supports ① | HIGH | P0 | Mixed-resource coverage/rank unknown |
| YouTube | YT-14 Trending Shorts | Broad trend surface | 55 titles/descriptions | Caption tracks on records | Count only | Views/likes/comments/time | No rank/window/score/growth | None observed | ③ | HIGH | P2 | Broad, not product-seeded |
| YouTube | YT-07 Details | Single detail | Rich title/description/chapters/keywords | Caption-track metadata | Count only | Views/likes/comments/time | None | N/A | ③ | HIGH | Follow-up call required |
| YouTube | YT-08 Transcript | Single URL | No text in old sample | `notFound=true` | No | None | None | N/A | ③ conditional | LOW | P1 | Positive transcript payload not validated |
| YouTube | YT-11 Comments | Single URL | 20 comment texts | No | Direct | Likes/time | None | Top-level + reply continuation | ④ | HIGH | P1 | Page/reply caps; sample only |

## 11. Four-signal Coverage Assessment

This is a capability-level synthesis. Existing Amazon and Google conclusions are referenced, not re-analyzed.

### 11.1 ① Search Demand — STRONG INITIAL COVERAGE

- Amazon contributes product-search autocomplete and related-search expressions.
- Google contributes Search/Autocomplete expressions plus confirmed Trends Top, Rising, TIMESERIES and broad Trending Now evidence.
- TikTok can contribute direct query suggestions through TT-15 and keyword-matched social content through TT-17.
- Instagram contributes Google-indexed keyword Reel discovery through IG-12; IG-09 is weak in the frozen evidence.
- YouTube contributes keyword-matched video/Short discovery through YT-10.
- Social content search does not itself supply absolute search volume or purchase demand.

### 11.2 ② Product Market — PARTIAL COVERAGE

- Amazon remains the strongest direct product-market source through search listings and Product detail.
- Google contributes shopping and immersive-product cards.
- Social endpoints can expose product mentions, demonstrations, claims and public response metrics, but no Shop endpoint is in scope and old seeds are not current-product evidence.

### 11.3 ③ Social Content — STRONG INITIAL COVERAGE

- TT-17, IG-12 and YT-10 provide keyword-seeded discovery capability.
- TT-06/07, IG-06/07 and YT-07/08 provide detail/transcript enrichment, with YT-08 still unvalidated for positive transcript content.
- Broad trend surfaces add optional discovery but are not needed for first product-seeded sampling.

### 11.4 ④ Consumer Voice — PARTIAL COVERAGE

- Amazon Product evidence contains limited reviews/insights/snippets; Google evidence did not expose a dedicated review-body corpus.
- TT-10, IG-15 and YT-11 directly expose comment text with continuation evidence.
- Comments remain platform-content samples, not all consumers, and none of the frozen comments is treated as `Steam Cleaner` feedback.

## 12. Search Demand Strength / Trend Layer

This is an evidence-strength dimension, not a fifth source category.

| Capability | Google Trends baseline | TikTok | Instagram | YouTube |
| --- | --- | --- | --- | --- |
| Query suggestions | G02 supports expressions | `SUPPORTED` by TT-15 | `NOT OBSERVED` | `NOT OBSERVED` |
| Rank/order | Top/Rising values and dated series are explicit | `PARTIAL`: TT-15 position/score; meaning limited | `SEMANTICS UNCERTAIN`: array order only | `SEMANTICS UNCERTAIN`: mixed search order only |
| Relevance | G02 has relevance values, semantics separately bounded | `SEMANTICS UNCERTAIN` | `NOT OBSERVED` | `NOT OBSERVED` |
| Trend feed | G04 has 24h broad feed with time/volume/category | `PARTIAL`: TT-22 broad feed, no fixed window | `PARTIAL`: IG-14 broad reels, no fixed window | `PARTIAL`: YT-14 broad Shorts, no fixed window |
| Popular/trending content | Explicit Google fields and response contracts | `SUPPORTED` as content surface, not strength | `SUPPORTED` as content surface, not strength | `SUPPORTED` as content surface, not strength |
| Time window | G03/G04 requests define windows | `NOT OBSERVED` for TT-18/22 | `NOT OBSERVED` for IG-14 | `NOT OBSERVED` for YT-14 |
| Absolute volume | G04 only for broad Trending Now; product-seeded volume still incomplete | `NOT OBSERVED` | `NOT OBSERVED`; IG-09 total media count is not search volume | `NOT OBSERVED` |
| Relative growth | G03 Rising supports percentage changes | `NOT OBSERVED` | `NOT OBSERVED` | `NOT OBSERVED` |

Endpoint names containing `Top` or `Trending` do not make Social evidence equivalent to Google Trends. TT-18, TT-22, IG-14 and YT-14 lack the fixed window, relative growth and/or explicit volume/rank semantics needed for that equivalence.

## 13. Candidate Steam Cleaner Re-run Set

### 13.1 P0 — Steam Cleaner first social sampling

| Endpoint | Purpose |
| --- | --- |
| TT-15 Search Suggestions | Direct TikTok search-expression candidates |
| TT-17 Search by Keyword | TikTok keyword-seeded caption/content discovery with metrics and pagination |
| IG-12 Search Reels | Instagram Reel captions, metrics and embedded comments under known Google-indexed coverage |
| YT-10 Search | YouTube video/Short discovery with view metrics and continuation |

### 13.2 P1 — Follow-up enrichment

| Platform | Endpoints | Trigger |
| --- | --- | --- |
| TikTok | TT-06 Detail, TT-07 Transcript, TT-10 Comments | Human-selected TT-17 items; call detail only for missing fields, transcript/comments only on representative items |
| Instagram | IG-06 Detail, IG-07 Transcript, IG-15 Comments | Human-selected IG-12 reels |
| YouTube | YT-07 Detail, YT-08 Transcript, YT-11 Comments | Human-selected YT-10 videos/Shorts; use YT-08 only when caption-track evidence exists |

### 13.3 P2 — Optional trend / exploratory

- TT-18 Top Search
- TT-22 Trending Feed
- IG-14 Trending Reels
- YT-14 Trending Shorts

These surfaces may provide broad or top-labelled content, but their strength/rank/window semantics are insufficient for the minimum product-seeded sample.

### 13.4 Drop for current experiment

- IG-09 Popular Search: the old runtime payload returned topic metadata and `total_media_count`, but zero posts and zero suggested terms; IG-12 has stronger actual content evidence.

## 14. Minimum Future Social Sampling Flow

```text
Steam Cleaner
-> TT-15 suggestions
-> TT-17 + IG-12 + YT-10 keyword content search
-> human-controlled representative item selection per platform
-> conditional detail: TT-06 / IG-06 / YT-07
-> conditional transcript: TT-07 / IG-07 / YT-08
-> sampled comments: TT-10 / IG-15 / YT-11
```

- TT-15 is required only for TikTok expression discovery; it does not replace content search.
- TT-17, IG-12 and YT-10 form the minimum cross-platform content discovery set.
- Detail calls are skipped when search response fields already satisfy the inspection need.
- Transcript calls are limited to a small human-selected set because availability and marginal value vary; YT-08 additionally requires caption-track evidence.
- Comment calls are sampled rather than exhaustive and remain bounded by cursor/token/provider caps.
- TT-18, TT-22, IG-14 and YT-14 are outside the minimum flow.

This is a candidate runtime sequence, not a provider framework or production architecture.

## 15. Gaps and Unknowns

### 15.1 OBSERVED LIMITATION

- TT-18 has no explicit rank, volume, relative-growth or fixed-window field; “Top” semantics remain uncertain.
- TT-22 has no pagination or fixed-window field and retains a legacy request-provenance limitation.
- IG-09 returned zero posts and zero suggested terms in the old response.
- IG-12 is Google-indexed Reel search, not complete Instagram-native search.
- IG-14 has no explicit rank, trend score, growth or fixed window; play counts are null in this sample and request provenance is limited.
- YT-10 mixes videos, Shorts and channels; cross-resource ranking/coverage is unknown.
- YT-08 returned `notFound=true`, so positive transcript content is not validated by the migrated sample.
- YT-14 has no explicit rank, trend score, growth, fixed window or pagination and retains a legacy request-provenance limitation.
- TT-10, IG-15 and YT-11 return bounded comment pages, not complete consumer populations.
- Ten packages required signed-media/CDN URL redaction. Redaction preserved business fields but raw signed URL values are intentionally unavailable.

### 15.2 NOT YET VALIDATED FOR CURRENT PRODUCT

- None of the old query/video/post/comment seeds is treated as `Steam Cleaner` evidence.
- TT-15 suggestion quality for `Steam Cleaner` is untested.
- TT-17, IG-12 and YT-10 product-seeded result relevance, overlap, page behavior and content yield are untested.
- Detail, transcript and comment availability for selected `Steam Cleaner` items is untested.
- Comment text usefulness for `Steam Cleaner` pain points, scenarios or objections is untested.
- Whether broad Social trend feeds surface any relevant `Steam Cleaner` content is untested.
- Cross-platform duplicate content and creator reuse are untested.

## 16. Conclusion

1. **TikTok's most valuable endpoints:** TT-15 for direct expressions and TT-17 for keyword content; TT-07 and TT-10 are high-value selective enrichments.
2. **Instagram's most valuable endpoints:** IG-12 for discovery, followed by IG-06/IG-15 for detail and Consumer Voice; IG-07 is selective transcript enrichment.
3. **YouTube's most valuable endpoints:** YT-10 for discovery, YT-07 for rich details, and YT-11 for comments. YT-08 remains conditional because the old payload was `notFound`.
4. **Best Social contribution to ① Search Demand:** TikTok is strongest because it combines direct suggestions (TT-15) with keyword content search (TT-17). YouTube and Instagram add content discovery rather than direct query suggestions.
5. **Best contribution to ③ Social Content:** TikTok has the richest keyword-search payload and transcript evidence; YouTube has the broadest mixed discovery and richest detail description; Instagram provides high-density captions and embedded comments. No single platform dominates every layer.
6. **Best contribution to ④ Consumer Voice:** All three dedicated comment endpoints are useful. YT-11 has the longest observed text range and reply continuations; TT-10 includes total/has_more; IG-15 is a smaller cursor-based page.
7. **Trending endpoints with limited current value:** TT-22, IG-14 and YT-14 are broad and not product-seeded; TT-18 is query-seeded but Top semantics remain insufficiently quantified.
8. **Endpoints worth rerunning with `Steam Cleaner`:** P0 is TT-15, TT-17, IG-12 and YT-10. P1 enrichment follows only on a controlled representative item sample.
9. **Phase 1 capability cognition:** Amazon, Google and Social capability reconnaissance now provide strong initial multi-source understanding. Social runtime value is evidenced at contract/capability level, but current-product validation remains open.
10. **Next decision gate:** approve or reject the minimal `Steam Cleaner` Social rerun set and its human sampling limits. No API call is implied by this report.
