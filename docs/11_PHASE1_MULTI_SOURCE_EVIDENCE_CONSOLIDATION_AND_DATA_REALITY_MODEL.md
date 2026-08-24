# Phase 1 Multi-source Evidence Consolidation and Data Reality Model V0.1

**Status:** `PHASE 1 CONSOLIDATION / DATA REALITY MODEL`
**Business seed:** `Steam Cleaner`
**Evidence scope:** 28 current-product Raw JSON responses plus migrated Provider capability evidence
**Phase boundary:** Factual evidence consolidation; no Cleaning, NLP, Semantic Merge, Ranking, implementation, or system architecture

## 1. Purpose and Phase Boundary

This document replaces a separate P1A Raw analysis record. It consolidates all Phase 1 evidence into a single Data Reality Model and answers what evidence exists, what it means, what it does not mean, and which boundaries must survive later design.

Two evidence classes are kept separate:

| Evidence class | Included evidence | Permitted use | Prohibited use |
| --- | --- | --- | --- |
| **CURRENT PRODUCT EVIDENCE** | 28 Raw JSON files generated from `Steam Cleaner`, its selected ASIN, or human-selected Steam Cleaner social items | Current-product structure, yield, text, metrics, coverage, missingness, and limited factual judgments | Extrapolation to complete markets, conversion, or causality |
| **PROVIDER CAPABILITY EVIDENCE** | Migrated `reference/scrape_creators_0810/` documents and runtime packages | Endpoint schema, request contract, capability, pagination, Provider boundary, and provenance | Using old 0810 seeds or payload content as Steam Cleaner market evidence |

The migrated reference is capability evidence only. No old seed contributes a keyword, product conclusion, content conclusion, or Consumer Voice conclusion in this report.

## 2. Authoritative Basis and Evidence Inventory

The documentation basis is `docs/00` through `docs/10`, the three migration records, and the migrated authoritative Scrape Creators documents. The filesystem contains exactly 28 current-product Raw JSON files:

| Group | Files | Provider |
| --- | ---: | --- |
| Amazon | 3 | SerpApi |
| Google | 5 | SerpApi |
| Social P0 | 4 | Scrape Creators |
| Social P1A | 16 | Scrape Creators |
| **Total** | **28** |  |

### 2.1 Raw inventory

`Top-level / primary resource` below records Provider structure without copying authenticated or signed URLs. `Count` is response-object count, not a claim of unique entities or complete market coverage.

| Platform | Endpoint / capability | Seed | Raw path | Bytes | Top-level / primary resource | Count | Pagination state | Depth |
| --- | --- | --- | --- | ---: | --- | ---: | --- | --- |
| Amazon | Search | `Steam Cleaner`, page 1, amazon.com | `data/raw/search/steam_cleaner_page_001.json` | 170,100 | `search_metadata`, `search_parameters`, `search_information`, `organic_results`, `related_searches`, `categories`, `filters`, `serpapi_pagination`; primary `organic_results` | 48 results; 6 related | current 1; next targets page 2 | `DISCOVERY` |
| Amazon | Autocomplete | `Steam Cleaner`, amazon.com | `data/raw/autocomplete/steam_cleaner.json` | 5,849 | metadata/parameters/information plus `suggestions` | 10 | None observed | `DISCOVERY` |
| Amazon | Product | ASIN `B098HZDKXW` | `data/raw/product/B098HZDKXW.json` | 72,947 | 15 sections; primary `product_results`, detail sections, and `reviews_information` | 1 product; 13 review records; 32 snippets | No review pagination observed | `DETAIL / REVIEW` |
| Google | Search | `Steam Cleaner`, `gl=us`, `hl=en` | `data/raw/google/search/steam_cleaner.json` | 262,142 | 13 sections; primary organic, shopping, immersive, related/refine, content cards | 8 organic; 33 shopping; 60 immersive | current 1; offsets 10-40 visible | `DISCOVERY` |
| Google | Autocomplete | `Steam Cleaner`, `gl=us`, `hl=en` | `data/raw/google/autocomplete/steam_cleaner.json` | 4,386 | metadata/parameters/information, `suggestions`, `verbatim_relevance` | 15 | None observed | `DISCOVERY` |
| Google | Trends Related Queries | `Steam Cleaner`, US, 12 months | `data/raw/google/trends/steam_cleaner_related_queries_12m.json` | 16,143 | metadata/parameters plus `related_queries.rising` and `.top` | 15 rising; 25 top | Not applicable | `TREND` |
| Google | Trends Timeseries | `Steam Cleaner`, US, 12 months | `data/raw/google/trends/steam_cleaner_timeseries_12m.json` | 14,625 | metadata/parameters plus `interest_over_time.timeline_data` | 54 points | Final point `partial_data=true` | `TREND` |
| Google | Trending Now | US, 24 hours; not product-seeded | `data/raw/google/trending_now/us_24h.json` | 534,951 | metadata/parameters plus `trending_searches` | 640 | No result pagination observed | `TREND` |
| TikTok | TT-15 Suggestions | `Steam Cleaner`, US | `data/raw/social/tiktok/tt15_search_suggestions/steam_cleaner.json` | 912 | success/credit metadata plus `suggestions` | 10 | None observed | `DISCOVERY` |
| TikTok | TT-17 Keyword Search | `Steam Cleaner`, US | `data/raw/social/tiktok/tt17_keyword_search/steam_cleaner_page_001.json` | 2,442,598 | success/credit metadata, `search_item_list`, `cursor`, `has_more`; primary `aweme_info` | 30 | cursor 30; `has_more=1` | `DISCOVERY` |
| Instagram | IG-12 Search Reels | `Steam Cleaner` | `data/raw/social/instagram/ig12_search_reels/steam_cleaner_page_001.json` | 133,234 | success/credit metadata, `reels`, `next_page` | 10 reels; 137 embedded comments | `next_page=2` | `DISCOVERY / COMMENT` |
| YouTube | YT-10 Search | `Steam Cleaner`, US | `data/raw/social/youtube/yt10_search/steam_cleaner_page_001.json` | 20,810 | success/credit metadata, videos/channels/playlists/shorts/shelves/lives, continuation | 20 videos; 25 Shorts | continuation token present | `DISCOVERY` |
| TikTok | TT-07 Transcript T1 | content `7669466006003207455` | `data/raw/social/p1/tiktok/transcripts/7669466006003207455.json` | 182 | success/credit metadata, ID, source URL, `transcript` | 1 empty string | Not applicable | `TRANSCRIPT` |
| TikTok | TT-07 Transcript T2 | content `7583922571544890655` | `data/raw/social/p1/tiktok/transcripts/7583922571544890655.json` | 621 | same schema | 1 non-empty transcript | Not applicable | `TRANSCRIPT` |
| TikTok | TT-07 Transcript T3 | content `7676320690919771405` | `data/raw/social/p1/tiktok/transcripts/7676320690919771405.json` | 1,590 | same schema | 1 non-empty transcript | Not applicable | `TRANSCRIPT` |
| TikTok | TT-07 Transcript T4 | content `7668256982226193694` | `data/raw/social/p1/tiktok/transcripts/7668256982226193694.json` | 182 | same schema | 1 empty string | Not applicable | `TRANSCRIPT` |
| TikTok | TT-10 Comments T2 | content `7583922571544890655` | `data/raw/social/p1/tiktok/comments/7583922571544890655_page_001.json` | 103,883 | success/credit/status metadata, `comments`, cursor/total | 20 non-empty; reported total 97 | cursor 20; `has_more=1` | `COMMENT` |
| TikTok | TT-10 Comments T3 | content `7676320690919771405` | `data/raw/social/p1/tiktok/comments/7676320690919771405_page_001.json` | 19,984 | same schema | 3 non-empty; reported total 5 | cursor 20; `has_more=0` | `COMMENT` |
| TikTok | TT-10 Comments T4 | content `7668256982226193694` | `data/raw/social/p1/tiktok/comments/7668256982226193694_page_001.json` | 94,142 | same schema | 18 non-empty; reported total 28 | cursor 20; `has_more=1` | `COMMENT` |
| Instagram | IG-07 Transcript I1 | reel `3804145279163228627` | `data/raw/social/p1/instagram/transcripts/3804145279163228627.json` | 482 | success/credit metadata plus `transcripts` | 1 non-empty text | Not applicable | `TRANSCRIPT` |
| Instagram | IG-07 Transcript I2 | reel `3807655409931506530` | `data/raw/social/p1/instagram/transcripts/3807655409931506530.json` | 145 | same schema | 1 empty text | Not applicable | `TRANSCRIPT` |
| Instagram | IG-07 Transcript I3 | reel `3867132140526321182` | `data/raw/social/p1/instagram/transcripts/3867132140526321182.json` | 582 | same schema | 1 non-empty text | Not applicable | `TRANSCRIPT` |
| Instagram | IG-15 Comments I1 | reel `3804145279163228627` | `data/raw/social/p1/instagram/comments/3804145279163228627_page_001.json` | 11,333 | success/credit metadata, `comments`, cursor | 15 non-empty | cursor present | `COMMENT` |
| Instagram | IG-15 Comments I3 | reel `3867132140526321182` | `data/raw/social/p1/instagram/comments/3867132140526321182_page_001.json` | 11,448 | same schema | 15 non-empty | cursor present | `COMMENT` |
| YouTube | YT-07 Detail Y1 | video `n9s9iRsYx7E` | `data/raw/social/p1/youtube/details/n9s9iRsYx7E.json` | 22,898 | 31 fields; title, description, metrics, date, channel, chapters, keywords, tracks | 1 detail; 1 caption track | Not applicable | `DETAIL` |
| YouTube | YT-07 Detail Y2 | video `mLPp4yIHQTA` | `data/raw/social/p1/youtube/details/mLPp4yIHQTA.json` | 26,783 | 29 fields; no like text/count; other detail fields | 1 detail; 1 caption track | Not applicable | `DETAIL` |
| YouTube | YT-07 Detail Y3 | video `_ilJdUQH5aQ` | `data/raw/social/p1/youtube/details/_ilJdUQH5aQ.json` | 22,844 | 30 fields; top-level title absent; description and other detail fields | 1 detail; 1 caption track | Not applicable | `DETAIL` |
| YouTube | YT-07 Detail Y4 | Short `HPavJgOZl7E` | `data/raw/social/p1/youtube/details/HPavJgOZl7E.json` | 19,100 | 31 fields; description empty; title and other detail fields | 1 detail; 1 caption track | Not applicable | `DETAIL` |

Raw integrity was baselined over path, size, mtime, and SHA-256 before this report. The 28-file aggregate fingerprint was `545d166201e0803601fb534b03df2e3ca4a8ba8e922b7586feef260d9684f864`.

## 3. The Four Business Signals

The project retains exactly four business signals:

1. **Search Demand:** How users or platforms express discovery intent, related intent, refinements, and relative trend around the product seed.
2. **Product Market:** How products, attributes, configurations, offers, ratings, and seller/product-page language appear in market-facing surfaces.
3. **Social Content:** How creators and publishers frame, demonstrate, review, compare, or discuss the product.
4. **Consumer Voice:** Review or comment text that records reactions, questions, experiences, objections, or product-access intent.

`Evidence Strength / Trend` is a separate dimension, not a fifth signal. Search volume, relative interest, Rising percentage, rank/order, views, likes, comments, ratings, and review counts provide context or strength under source-specific semantics.

## 4. Source x Signal Matrix

| Source | Search Demand | Product Market | Social Content | Consumer Voice | Trend / Strength | Breadth | Depth | Primary value | Major boundary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Amazon Search | `SUPPORTING` | `DIRECT` | `NOT APPLICABLE` | `WEAK / INDIRECT` | rating, reviews, bought-last-month, result order | 48 listings | Shallow | ASIN/listing market surface | One page; adjacent products; duplicate titles; total results is not volume |
| Amazon Autocomplete | `DIRECT` | `WEAK / INDIRECT` | `NOT APPLICABLE` | `NOT APPLICABLE` | Provider order only | 10 expressions | Shallow | Purchase-search expressions | No volume or stable score |
| Amazon Product | `WEAK / INDIRECT` | `DIRECT` | `NOT APPLICABLE` | `SUPPORTING` | rating/review count, price, rank fields | One ASIN | Deep | Product detail and seller-authored expression | Capabilities conditional by ASIN |
| Amazon Reviews Information | `WEAK / INDIRECT` | `SUPPORTING` | `NOT APPLICABLE` | `DIRECT` | rating distribution and insight mentions | One ASIN; bounded samples | Medium | Review summary, insights, snippets, 13 review bodies | Not a full review corpus; no pagination |
| Google Search | `DIRECT` | `SUPPORTING` | `SUPPORTING` | `WEAK / INDIRECT` | result order and partial ratings/reviews | 8 organic plus multiple sections | Shallow | Related/refine expressions and cross-web context | One page; result count is not search volume |
| Google Autocomplete | `DIRECT` | `WEAK / INDIRECT` | `NOT APPLICABLE` | `NOT APPLICABLE` | `relevance` and `verbatim_relevance`, semantics unverified | 15 | Shallow | Query suggestions | Relevance is not demand volume |
| Google Related / Refine | `DIRECT` | `WEAK / INDIRECT` | `NOT APPLICABLE` | `WEAK / INDIRECT` | Provider order only | 8 related, 26 refine, 4 questions | Shallow | Related and refinement language | Distinct schemas; no semantic merge |
| Google Shopping / Immersive Products | `SUPPORTING` | `DIRECT` | `NOT APPLICABLE` | `WEAK / INDIRECT` | price and partial rating/review counts | 33 plus 60 cards | Shallow | Cross-retailer product expression | 93 cards are not proven unique products |
| Google Trends Top | `DIRECT` | `WEAK / INDIRECT` | `NOT APPLICABLE` | `NOT APPLICABLE` | relative Top value | 25 | Trend context | Related-demand strength | Not absolute volume |
| Google Trends Rising | `DIRECT` | `WEAK / INDIRECT` | `NOT APPLICABLE` | `NOT APPLICABLE` | percentage-formatted growth | 15 | Trend context | Rising related demand | Not comparable to Top value or counts |
| Google Trends Timeseries | `SUPPORTING` | `NOT APPLICABLE` | `NOT APPLICABLE` | `NOT APPLICABLE` | 54 relative-interest points | 12-month series | Temporal | Product-seed trend shape | Relative scale; final point partial |
| Google Trending Now | `WEAK / INDIRECT` | `WEAK / INDIRECT` | `WEAK / INDIRECT` | `NOT APPLICABLE` | explicit volume/increase/time | 640 broad US trends | Broad/shallow | Current broad trend context | No product query; array order is not explicit rank |
| TikTok Suggestions | `DIRECT` | `WEAK / INDIRECT` | `SUPPORTING` | `NOT APPLICABLE` | position and Provider score | 10 | Shallow | TikTok-native query expressions | Score semantics unknown; no volume |
| TikTok Keyword Search | `SUPPORTING` | `SUPPORTING` | `DIRECT` | `WEAK / INDIRECT` | play/digg/comment/share/collect and time | 30 first-page posts | Medium | Captions, scenes, claims, product framing | Search sample incomplete; counts are not voice bodies |
| TikTok Transcript | `WEAK / INDIRECT` | `SUPPORTING` | `DIRECT` | `NOT APPLICABLE` | None | 4 selected | Deep when non-empty | Spoken content | 2/4 empty; unsegmented WEBVTT text |
| TikTok Comments | `WEAK / INDIRECT` | `SUPPORTING` | `SUPPORTING` | `DIRECT` | likes/replies/time and reported totals | 41 bodies over 3 items | Selective | Questions, skepticism, reactions, use comments | Initial pages only; commenters are not verified buyers |
| Instagram Search Reels | `SUPPORTING` | `SUPPORTING` | `DIRECT` | `SUPPORTING` | likes/comment counts and taken time | 10 reels | Medium | Rich captions plus embedded comments | Google-indexed, not complete native search; views absent |
| Instagram Embedded Comments | `WEAK / INDIRECT` | `SUPPORTING` | `SUPPORTING` | `DIRECT` | No cross-source comparable strength | 137 bodies | Preview | Initial public reaction and CTA response | CTA-shaped and not verified purchase evidence |
| Instagram Transcript | `WEAK / INDIRECT` | `WEAK / INDIRECT` | `SUPPORTING` | `NOT APPLICABLE` | None | 3 selected | Selective | Audio-derived text when relevant | 1 empty; 2 non-empty texts are music lyrics, not product speech |
| Instagram Dedicated Comments | `WEAK / INDIRECT` | `SUPPORTING` | `SUPPORTING` | `DIRECT` | comment likes/replies where returned | 30 bodies over 2 reels | Selective | Dedicated comment sampling | Initial pages remain CTA-heavy; cursor present |
| YouTube Search | `SUPPORTING` | `SUPPORTING` | `DIRECT` | `WEAK / INDIRECT` | views and partial publish time | 20 videos plus 25 Shorts | Shallow | Review/tutorial/comparison discovery | Search lacks descriptions and comment bodies; mixed ranking unknown |
| YouTube Detail | `WEAK / INDIRECT` | `SUPPORTING` | `DIRECT` | `WEAK / INDIRECT` | views/likes/comment count, date, duration | 4 selected | Deep | Description, keywords, chapters, metrics, caption eligibility | No comment bodies; one title and one description missing |

## 5. Real Evidence Objects

These objects are conceptual evidence categories, not database tables, classes, or API contracts.

| Evidence object | Definition | Observed sources / representative fields | What it means | What it does not mean |
| --- | --- | --- | --- | --- |
| `ProductSeed` | Human-supplied candidate product starting point | Request parameters `k`, `q`, `query`; ASIN selected after Search | Reproducible research input | Proven market demand or canonical taxonomy |
| `QueryExpression` | A provider-returned search-like phrase | Amazon `suggestions[].value`; Google `suggestions[].value`; TikTok `suggestions[].text` | A discoverable expression in a named source | Search volume, unique intent, or semantically unique concept |
| `RelatedQuery` | Query related, refined, questioned, Top, or Rising relative to a seed | Amazon `related_searches[].query`; Google `related_searches[].query`, `refine_this_search[].query`, `related_questions[].question`, Trends groups | A provider-specific relationship to the seed | All relationships being equivalent or mergeable |
| `TrendSignal` | Source-bound change, relative interest, or broad trend observation | G03 Top/Rising/TIMESERIES; G04 Trending Now | Time/strength context under the exact source semantics | A universal demand score or purchase forecast |
| `DiscoveryResult` | A search-returned product, page, video, Reel, Short, or post card | Amazon/Google result arrays; TT-17 wrappers; IG-12 reels; YT-10 resources | An item surfaced by a request in Provider order | Complete coverage, stable rank, or unique identity across sources |
| `ProductListing` | Market-facing product card | Amazon `organic_results[]`; Google shopping/immersive arrays | Visible title, source, price, rating and other card data | Full product detail or one unique product per card |
| `ProductDetail` | Enriched single-product structure | Amazon Product sections; YouTube detail is content detail, not ProductDetail | Structured attributes for one product entity | Stable section presence across all products |
| `ProductExpression` | Seller/retailer-authored language describing product form, features, specifications, claims, or offers | Amazon listing/detail text; Google shopping/immersive titles | Market-facing product language | Creator opinion, consumer experience, or validated claim |
| `ContentItem` | Platform-native or indexed content entity | TikTok `aweme_info`; Instagram reel; YouTube video/Short | A social/editorial content object with native identity | A product entity or cross-platform duplicate resolution |
| `ContentExpression` | Creator/editorial title, caption, description, keyword, chapter, or hashtag text | TikTok `desc`; Instagram `caption`; YouTube title/detail description/keywords/chapters | How content frames products, scenes, claims, and evaluations | Seller-authored product copy or consumer review by default |
| `Transcript` | Provider-returned representation of audible speech/audio | TT-07 `transcript`; IG-07 `transcripts[].text` | Audio-derived text whose utility is item-dependent | Guaranteed speech, accurate product content, or full audiovisual meaning |
| `ConsumerComment` | Public comment attached to social content | TT-10 `comments[].text`; IG embedded/dedicated `comments[].text` | A public reaction, question, response, or claimed experience | Verified purchaser review or representative consumer population |
| `ProductReview` | Product-page individual review-shaped record | Amazon `authors_reviews[]`, `other_countries_reviews[]` | Review text tied to a product-page review structure | A complete corpus; insight snippets are not full reviews |
| `PublicMetric` | Provider-returned numeric or categorical public context | ratings, review counts, views, likes, comments, shares, saves, prices | Source-specific observed context | A common unit, conversion, causality, or comparable score |
| `TemporalContext` | Event, content, review, collection, processing, or trend time | publish/create dates, comment/review dates, Trends timestamps, Provider metadata | When a specified event or observation occurred | One interchangeable timestamp |
| `RegionContext` | Request targeting or returned geographic context | amazon.com, `gl=us`, `geo=US`, `region=US`, `hl=en`, TikTok item region | The exact market/language/source context exposed | Buyer market, author residence, or content audience by default |
| `PaginationState` | Provider-specific continuation evidence | page/start, cursor/has_more, next_page, continuation token | More data may be addressable under a source contract | Requirement to fetch all pages or proof of completeness |
| `SourceIdentity` | Native product/content/creator identifier | ASIN, TikTok aweme/user IDs, Instagram reel/shortcode/owner IDs, YouTube video/channel IDs | Stable identity within the evidenced source scope | Cross-platform identity |
| `EvidenceProvenance` | Trace from interpretation to Raw origin | platform, provider, endpoint, seed, native ID, collected time, raw path, original field path | Auditable origin and reproducibility | A normalized value detached from source semantics |

All proposed objects are directly supported. `DiscoveryResult` is added because discovery cards and content results exist before they can safely be interpreted as products, content, or duplicates.

## 6. Provider Field to Evidence Object Mapping

Mappings preserve Provider, endpoint, and original field path. They do not rename or transform Raw fields.

| Provider / endpoint | Original field path | Evidence object |
| --- | --- | --- |
| SerpApi Amazon Autocomplete | `suggestions[].value` | `QueryExpression` |
| SerpApi Amazon Search | `related_searches[].query` | `RelatedQuery` |
| SerpApi Amazon Search | `organic_results[]` | `DiscoveryResult`, `ProductListing` |
| SerpApi Amazon Search | `organic_results[].title` | `ProductExpression` |
| SerpApi Amazon Product | `product_results` | `ProductDetail`; selected fields also `ProductExpression` / `PublicMetric` |
| SerpApi Amazon Product | `about_item[]`, `item_specifications`, `product_details`, `product_description[]` | `ProductExpression` within `ProductDetail` |
| SerpApi Amazon Product | `reviews_information.summary.text` | Review summary evidence, not `ProductReview` |
| SerpApi Amazon Product | `reviews_information.summary.insights[].examples[].snippet` | Review snippet evidence, not full `ProductReview` |
| SerpApi Amazon Product | `reviews_information.authors_reviews[]`, `other_countries_reviews[]` | `ProductReview` |
| SerpApi Google Autocomplete | `suggestions[].value` | `QueryExpression` |
| SerpApi Google Search | `related_searches[].query` | `RelatedQuery` |
| SerpApi Google Search | `refine_this_search[].query` | `RelatedQuery` subtype candidate: refinement |
| SerpApi Google Search | `related_questions[].question` | `RelatedQuery` subtype candidate: question |
| SerpApi Google Search | `shopping_results[]`, `immersive_products[]` | `DiscoveryResult`, `ProductListing` |
| SerpApi Google Search | `short_videos[]`, `perspectives[]`, `organic_results[]` | `DiscoveryResult`; conditional `ContentItem` |
| SerpApi Google Trends RELATED_QUERIES | `related_queries.top[]`, `related_queries.rising[]` | `RelatedQuery`, `TrendSignal` |
| SerpApi Google Trends TIMESERIES | `interest_over_time.timeline_data[]` | `TrendSignal`, `TemporalContext` |
| SerpApi Google Trending Now | `trending_searches[]` | `TrendSignal`, `DiscoveryResult` |
| Scrape Creators TT-15 | `suggestions[].text` | `QueryExpression` |
| Scrape Creators TT-17 | `search_item_list[].aweme_info` | `ContentItem`, `DiscoveryResult` |
| Scrape Creators TT-17 | `search_item_list[].aweme_info.desc` | `ContentExpression` |
| Scrape Creators TT-17 | `search_item_list[].aweme_info.statistics.*` | `PublicMetric` |
| Scrape Creators TT-07 | `transcript` | `Transcript` |
| Scrape Creators TT-10 | `comments[].text` | `ConsumerComment` |
| Scrape Creators IG-12 | `reels[]` | `ContentItem`, `DiscoveryResult` |
| Scrape Creators IG-12 | `reels[].caption` | `ContentExpression` |
| Scrape Creators IG-12 | `reels[].comments[].text` | `ConsumerComment` |
| Scrape Creators IG-07 | `transcripts[].text` | `Transcript` |
| Scrape Creators IG-15 | `comments[].text` | `ConsumerComment` |
| Scrape Creators YT-10 | `videos[]`, `shorts[]` | `ContentItem`, `DiscoveryResult` |
| Scrape Creators YT-10 | `videos[].title`, `shorts[].title` | `ContentExpression` |
| Scrape Creators YT-07 | `title`, `description`, `keywords[]`, `chapters[]` | `ContentExpression` |
| Scrape Creators YT-07 | `captionTracks[]` | Transcript-eligibility evidence, not `Transcript` |

## 7. Same Thing Versus Looks Similar

### 7.1 Semantic equivalence candidates

These are candidates for a later semantic layer, not executed merges:

| Candidate family | Included evidence | Required distinction before any merge |
| --- | --- | --- |
| Search-like expression | Amazon/Google/TikTok suggestions | Provider and suggestion subtype |
| Related expression | Amazon/Google related queries, Google refine/questions, Trends Top/Rising | relation subtype and metric context |
| Market product title | Amazon listing titles, Google shopping/immersive titles | seller/source/product identity |
| Creator content expression | TikTok captions, Instagram captions, YouTube titles/descriptions | platform, author, format, editorial/review intent |
| Consumer Voice text | Amazon review body, TikTok/Instagram comments | `ReviewEvidence` versus `SocialCommentEvidence` |
| Public interaction | views, likes, comments, shares, collects | platform, metric type, observation time |

Exact-string overlap has already been observed across expression sources, including two expressions present in Amazon, Google, and TikTok and three TikTok-only exact additions. No stemming, singular/plural merge, phrase reordering, fuzzy matching, or semantic merge has been run.

### 7.2 Non-equivalent metrics

| Metric | Actual semantics in current evidence | Comparable with | Not comparable with | Confidence |
| --- | --- | --- | --- | --- |
| Google Autocomplete `relevance` | Provider-returned suggestion metadata; stable business semantics unverified | Same endpoint/run order only, cautiously | Search volume, Trends values, TikTok score | `LOW` |
| TikTok suggestion `score` | Provider-returned suggestion score with unknown scale/stability | Same endpoint/run only, cautiously | Google relevance, views, demand volume | `LOW` |
| Google Trends Top `value` | Relative Top related-query value in one request | Other Top values in same query/window | Rising %, timeseries, absolute volume | `HIGH` for field identity; `MEDIUM` for broader interpretation |
| Google Trends Rising `%` | Relative growth formatting for Rising related queries | Other Rising values in same query/window | Top value, timeseries level, views | `HIGH` |
| Google Trends timeseries `value` | Relative interest point on the requested series | Other points in the same series | Absolute searches or Rising % | `HIGH` |
| Google Trending Now `search_volume` | Explicit volume for broad US/24h trending items | Same G04 response/window | Steam Cleaner query volume, social views | `HIGH` for field identity; `MEDIUM` for cross-run use |
| TikTok `play_count` | Public plays observed for a TikTok content item | TikTok plays under a controlled observation, cautiously | YouTube views, demand, sales | `HIGH` |
| Instagram like/comment count | Public interaction on a Reel | Same metric/platform and observation context | TikTok/YouTube metrics, review count, conversion | `HIGH` |
| YouTube views | Public view count for video/Short | YouTube views with format/time context | TikTok plays, demand, conversion | `HIGH` |
| Amazon rating | Average customer rating on a listing/product | Amazon rating under same scale/source | review count, views, sentiment score | `HIGH` |
| Amazon review count | Aggregate count displayed for product/listing | Amazon review counts with source/date context | Review bodies, social comment count, search demand | `HIGH` |

There is no evidence for a universal normalized metric. Numeric similarity is not semantic equivalence.

## 8. Query-expression Reality

All query-like strings can live under an umbrella of search expression evidence, but the current data requires at least conceptual subtype preservation:

| Reality subtype candidate | Current sources | Relationship |
| --- | --- | --- |
| `SuggestedQuery` | Amazon, Google, TikTok Autocomplete/Suggestions | Provider-generated completion/suggestion |
| `RelatedQuery` | Amazon and Google related searches | Provider-declared related expression |
| `Refinement` | Google `refine_this_search` | Query modifier/refinement |
| `QuestionExpression` | Google `related_questions` | Natural-language question surfaced for the seed |
| `TrendingRelatedQuery` | Google Trends Top/Rising | Seed-related query with trend-relative metadata |

These should not be flattened merely because each is a string. Exact overlap can be recorded without claiming semantic equivalence, shared intent, or equal demand.

## 9. Product-expression Reality

Three authorship/context classes are directly visible:

| Expression class | Current evidence | Boundary |
| --- | --- | --- |
| Seller/retailer-authored product expression | Amazon titles, about-item, specs/details/descriptions; Google product-card titles | Describes a market offer; claims are not independently validated |
| Creator-authored content expression | TikTok/Instagram captions; YouTube title, description, keywords, chapters | Demonstration, promotion, scenario, opinion, or creative framing |
| Editorial/review expression | Google organic/perspective cards; YouTube review/comparison titles; Amazon review text | May evaluate or discuss products; source role must remain visible |

The future system must not collapse these into an undifferentiated `ProductText`. Authorship and context determine whether a phrase is a seller claim, creator framing, editorial evaluation, or user experience.

## 10. Social-content Layer Reality

| Platform | Discovery | Caption/title | Detail | Transcript | Comments | Current factual boundary |
| --- | --- | --- | --- | --- | --- | --- |
| TikTok | TT-17: 30 posts | 30/30 captions | Search already supplied rich metadata; TT-06 not called for current product | TT-07 selected 4; 2 non-empty, 2 empty | TT-10 selected 3; 41 bodies | First result set and first comment pages only |
| Instagram | IG-12: 10 Reels | 10/10 rich captions | IG-06 not called because P0 was already rich | IG-07 selected 3; 2 non-empty, 1 empty | 137 embedded plus 30 dedicated | Google-indexed search; dedicated pages remain CTA-heavy |
| YouTube | YT-10: 20 videos, 25 Shorts | 45/45 titles | YT-07 selected 4; descriptions 3/4 non-empty | 4/4 have one caption track; YT-08 not called | No current bodies; YT-11 not called | Search descriptions absent; detail confirms eligibility only |

Discovery, caption/title, detail, transcript, and comments are different layers. A title is not a transcript, a comment count is not a comment body, and caption-track metadata is not acquired transcript text.

## 11. Consumer Voice Reality

Current body-level evidence consists of:

| Source | Body-level evidence | Interpretation boundary |
| --- | ---: | --- |
| Amazon Product | 8 author reviews + 5 other-country reviews; additionally 32 insight snippets and one summary | 13 individual review-shaped bodies; snippets and summary remain distinct |
| TikTok TT-10 | 41 non-empty comments across 3 selected posts | Includes skepticism, product questions, reactions, and scene-specific responses; not verified purchasers |
| Instagram IG-12 | 137 non-empty embedded comments | Primarily CTA/link/keyword responses with limited questions and reactions |
| Instagram IG-15 | 30 non-empty dedicated comments | Initial pages for two selected Reels; still largely CTA-shaped |
| Google | No explicit individual review/comment body collection | Ratings and review counts are not bodies |
| YouTube | No current comment bodies | YT-11 was not called |

`Amazon Review != TikTok comment`. `Instagram comment != verified purchaser review`. `Google rating/review count != review body`.

A common conceptual umbrella `ConsumerVoiceEvidence` is useful only if source-specific subtypes remain mandatory:

- `ReviewEvidence`: product-page review, summary, insight, snippet, or individual review body with its exact subtype.
- `SocialCommentEvidence`: public comment/reply associated with a content item.

The umbrella supports shared questions such as “what public feedback exists?”; the subtype prevents invalid trust, authorship, and representativeness assumptions.

## 12. Transcript Reality

### 12.1 TikTok

| Selected item | Stored length | Non-empty | Caption-to-transcript increment | Factual judgment |
| --- | ---: | --- | --- | --- |
| T1 `7669466006003207455` | 0 | No | None | `LOW / EMPTY`; rich caption remains the available expression |
| T2 `7583922571544890655` | 422 characters including terminal newline; 421 after trimming it | Yes | Adds detail-shop cost framing, engine safety, grease-removal and sale language beyond the 98-character caption | `HIGH INCREMENT` |
| T3 `7676320690919771405` | 1,363 including terminal newline; 1,362 after trimming it | Yes | Adds four modes, detergent mixing, more surfaces, grout attachment, hose cleaning and timing beyond the caption | `HIGH INCREMENT` |
| T4 `7668256982226193694` | 0 | No | None; the caption itself is long and detailed | `LOW / EMPTY` |

TikTok total: selected 4, non-empty 2, empty 2. Availability is conditional by item; a successful request does not guarantee text.

### 12.2 Instagram

| Selected item | Stored length | Non-empty | Caption-to-transcript increment | Factual judgment |
| --- | ---: | --- | --- | --- |
| I1 `3804145279163228627` | 339 | Yes | Returned English song lyrics rather than steam-cleaner speech | `LOW INCREMENT` for product evidence |
| I2 `3807655409931506530` | 0 | No | None | `LOW / EMPTY` |
| I3 `3867132140526321182` | 427 | Yes | Returned song lyrics rather than the caption's grease/stain product message | `LOW INCREMENT` for product evidence |

Instagram total: selected 3, non-empty 2, empty 1. Non-empty transcript is not equivalent to relevant product transcript.

### 12.3 YouTube

All four YT-07 details contain one `captionTracks` item, so all four are transcript-eligible at the detail-evidence level. Current-product YouTube transcript text is `NOT YET ACQUIRED`; YT-08 was not called.

## 13. Time Semantics

| Time semantic | Observed source examples | Meaning |
| --- | --- | --- |
| `published_at` / content publish date | TikTok `create_time`; Instagram `taken_at`; YouTube `publishedTime` or `publishDate` | Platform content publication/creation time |
| Review/comment creation time | Amazon review date fields; TT/IG comment timestamps where returned | Feedback event time |
| `collected_at` / `observed_at` | Provider metadata `created_at`/`processed_at`, filesystem evidence, request execution chronology | When evidence was acquired or processed |
| Trend period | G03 request `date=today 12-m`; G04 `hours=24` | Requested observation window |
| Trend point timestamp | `interest_over_time.timeline_data[].timestamp` | Individual relative-interest point time |
| Provider processing time | SerpApi `search_metadata.processed_at`; Scrape Creators response metadata where available | Provider execution time, not a market event |

Required future invariant: `collected_at != published_at`; a Google Trends point time is not content publish time; Provider processing time is not review/comment/content event time.

## 14. Region and Market Semantics

| Context | Current evidence | Actual meaning / boundary |
| --- | --- | --- |
| Amazon domain | `amazon_domain=amazon.com` | Amazon storefront/domain targeting; not author or buyer residence |
| Google localization | `gl=us`, `geo=US`, `hl=en` | Country/language request context; no city-level location in current Search |
| Google Trends region | `geo=US` | Trend scope for G03/G04 requests |
| TikTok request region | `region=US` for TT-15/TT-17 | Request targeting; returned item region may be a separate field |
| YouTube request region | `region=US` for YT-10 | Search request context, not channel residence |
| Instagram IG-12 | No region parameter in the evidenced request | No justified US-market targeting claim from this parameter |

`request market targeting`, `content author region`, `content source region`, and `buyer market` are separate concepts. The current evidence does not justify one generic Region value.

## 15. Identity Reality

| Identity type | Current identifiers | Scope |
| --- | --- | --- |
| `PRODUCT_ID` | Amazon ASIN | Amazon-native product identity |
| `PLATFORM_CONTENT_ID` | TikTok `aweme_id`; Instagram reel ID/shortcode; YouTube video ID | Native content identity within a platform |
| `CREATOR_ID` | TikTok author/user IDs; Instagram owner IDs; YouTube channel IDs | Native creator/channel identity |
| `SOURCE_NATIVE_ID` | Provider result IDs/tokens and source-specific card identity where available | Origin-system reference, not universal entity |

Google product/result cards do not provide an evidenced universal identity bridge to Amazon ASINs. Similar title, brand, URL, creator, or content topic does not prove identity. Current cross-platform unified identity support is `NO`; resolution is `DEFERRED`.

## 16. Pagination and Coverage Reality

| Source | Observed continuation | Pages collected | Broad MVP implication | Deep Dive implication |
| --- | --- | ---: | --- | --- |
| Amazon Search | page 2 link | 1 | First page supports object and boundary design | Later pages may test product/concept saturation |
| Amazon Product reviews | None in `reviews_information` | One Product response | Use bounded review evidence honestly | Browser/other method only if later justified |
| Google Search | offsets 10-40 | 1 | First page exposes all required evidence families | Later offsets can test incremental sections/yield |
| Google related questions | page tokens | Initial section only | Not required for model design | Optional question expansion |
| TikTok TT-17 | cursor 30, `has_more=1` | 1 | 26/30 direct supported representative selection | Page expansion only for diversity/saturation needs |
| Instagram IG-12 | `next_page=2` | 1 | 10/10 direct supported selection | Additional indexed Reels remain optional |
| YouTube YT-10 | continuation token | 1 | 44/45 visible video/Short resources direct | Additional discovery only if first set is insufficient |
| TikTok TT-10 | cursor/has_more; totals 97, 5, 28 | 1 per 3 items | Selective bodies establish Consumer Voice structure | Full chains/pages are deep work |
| Instagram IG-15 | cursor present | 1 per 2 items | Initial dedicated-comment behavior is known | Additional pages only if incremental value is needed |
| YouTube comments | Capability evidence only; no current request | 0 | Not required before MVP design | YT-11 optional validation/deep enrichment |

Pagination availability does not imply that Broad Core must exhaust it.

## 17. Missingness Reality

Observed states must retain different meanings:

| Missingness state | Current example | Required interpretation |
| --- | --- | --- |
| Missing field | YT-07 Y3 top-level `title`; conditional listing rating/review fields | Field absent from this response/item |
| Empty value | TikTok T1/T4 transcript; Instagram I2 transcript; YT-07 Y4 description | Field/container returned with no text |
| Not returned by endpoint | YouTube Search description/comments; Instagram IG-12 views | Endpoint response did not expose the field in current items |
| Not applicable | Transcript pagination; Consumer Voice on Autocomplete | Concept does not apply to the evidence object |
| Not yet requested | Current-product YT-08 transcript and YT-11 comments; page 2+ | Capability may exist, but current-product evidence was not acquired |
| Conditional capability | Amazon Product sections; Google Search sections; transcript availability | Presence varies by entity/query/request |
| Provider unavailable/negative result | Migrated YT-08 old seed `notFound=true` | Capability contract succeeded but positive old-seed content did not |
| Partial observation | Final Google Trends timeseries point | Point is explicitly incomplete/partial |

These states must not collapse into an unexplained `null`. The principle is established here; no enum or storage schema is designed.

## 18. Provenance Reality

Every important future evidence unit must be able to answer:

- platform;
- provider;
- endpoint/capability;
- query, seed, ASIN, or selected item;
- source-native ID where available;
- collection/processing time;
- Raw source path;
- original field path.

Any future normalized concept or output must trace back to Raw Evidence. Provider metadata links, authenticated URLs, signed media URLs, and credentials are not required for business traceability and must not be reproduced. This is a provenance invariant, not an Evidence Database design.

## 19. Broad Core, Selective Enrichment, and Deep Dive

| Layer | Current evidence-supported scope | Purpose boundary |
| --- | --- | --- |
| `BROAD CORE` | Amazon Search/Autocomplete; Google Search/Autocomplete/G03 Trends; TT-15/TT-17; IG-12; YT-10 | Product-seeded breadth across query, product, and social discovery; first result set can be sufficient for initial design/evaluation |
| `SELECTIVE ENRICHMENT` | Amazon Product/Reviews Information; TT-07/TT-10; IG-07/IG-15; YT-07 | Human-selected detail, transcript, and comments only when they add evidence missing from broad results |
| `DEEP DIVE` | Search page 2+, full comment/reply chains, larger review corpora, all transcripts, creator histories, cross-platform identity, longitudinal monitoring | Resolve important uncertainty or test saturation after Broad evidence identifies a need |

The demonstrated operating model is broad discovery plus selective depth, not “all items x all detail/comments/transcripts.”

## 20. Endpoint and Source Retention Decision

| Source / endpoint | Decision | Evidence basis and boundary |
| --- | --- | --- |
| Amazon Search | `CORE_BROAD` | Direct listing breadth and related expressions |
| Amazon Autocomplete | `CORE_BROAD` | Direct compact query expressions |
| Amazon Product | `FOLLOW_UP_ENRICHMENT` | High-value single-ASIN detail; conditional capabilities |
| Amazon Reviews Information | `FOLLOW_UP_ENRICHMENT` | Structured but bounded Consumer Voice |
| Google Search | `CORE_BROAD` | Query, product, content, and cross-web context in one response |
| Google Autocomplete | `CORE_BROAD` | Direct query expressions |
| Google Trends Related Queries / Timeseries | `CORE_BROAD` | Product-seeded related and temporal demand evidence |
| Google Trending Now | `OPTIONAL` | Broad current trend context, not product-seeded |
| TT-15 | `CORE_BROAD` | Direct TikTok query-expression increment |
| TT-17 | `CORE_BROAD` | Rich product-seeded content discovery |
| TT-18 | `OPTIONAL` | Capability evidence only for current product; Top semantics unresolved |
| TT-22 | `DEFER_TO_DEEP` | Broad feed, not product-seeded; no fixed window/growth semantics |
| TT-07 | `FOLLOW_UP_ENRICHMENT` | High increment for 2/4 selected items, empty for 2/4 |
| TT-10 | `FOLLOW_UP_ENRICHMENT` | Direct comment bodies with bounded pagination |
| IG-12 | `CORE_BROAD` | Rich Reel captions and embedded comments despite indexing boundary |
| IG-14 | `OPTIONAL` | Capability evidence only; broad trend semantics/provenance limited |
| IG-07 | `FOLLOW_UP_ENRICHMENT` | Availability validated, but current product increment was low |
| IG-15 | `FOLLOW_UP_ENRICHMENT` | Direct comments; sample remained CTA-heavy |
| YT-10 | `CORE_BROAD` | Strong long/short review/tutorial/comparison discovery |
| YT-14 | `OPTIONAL` | Capability evidence only; broad, not product-seeded |
| YT-07 | `FOLLOW_UP_ENRICHMENT` | Rich descriptions/keywords/chapters/metrics and track eligibility |
| Future YT-08 | `OPTIONAL` | Current details show eligibility; transcript text not required before design |
| Future YT-11 | `OPTIONAL` | Would add YouTube Consumer Voice, but current cross-source model already defines the object/boundary |

No investigated endpoint is declared universally useless. `DROP_FOR_CURRENT_MVP` remains appropriate for IG-09 Popular Search from the capability audit, but it is outside the endpoint list required above and returned no posts/suggestions in its frozen sample.

## 21. Information Density Consolidation

Density is evidence-family-specific and has no total score.

| Source family | Query density | Product-expression density | Content-expression density | Consumer-voice density | Trend density |
| --- | --- | --- | --- | --- | --- |
| Amazon Autocomplete/Related | `HIGH` | `LOW` | `LOW` | `LOW` | `LOW` |
| Amazon Search/Product | `MEDIUM` | `HIGH` | `LOW` | `CONDITIONAL` | `LOW` |
| Google Search/Autocomplete | `HIGH` | `HIGH` | `MEDIUM` | `LOW` | `LOW` |
| Google Trends | `HIGH` | `LOW` | `LOW` | `LOW` | `HIGH` |
| TikTok TT-15/TT-17 | `HIGH` | `MEDIUM` | `HIGH` | `LOW` until comments | `CONDITIONAL` metrics only |
| TikTok TT-07/TT-10 | `LOW` | `MEDIUM` | `CONDITIONAL` by transcript | `HIGH` for sampled comments | `LOW` |
| Instagram IG-12 | `MEDIUM` | `MEDIUM` | `HIGH` | `MEDIUM`, CTA-heavy | `CONDITIONAL` metrics only |
| Instagram IG-07/IG-15 | `LOW` | `LOW` | `LOW` in current transcript sample | `MEDIUM`, CTA-heavy | `LOW` |
| YouTube YT-10/YT-07 | `MEDIUM` | `MEDIUM` | `HIGH` | `LOW` without bodies | `CONDITIONAL` public metrics |

## 22. Final Phase 1 Four-signal Assessment

| Signal | Status | Evidence held | Still missing | Architecture-blocking? |
| --- | --- | --- | --- | --- |
| Search Demand | `STRONG INITIAL COVERAGE` | Multi-provider suggestions/related/refine/questions; G03 Top/Rising and 54-point series; TikTok incremental expressions | Absolute product-seeded query volume and multi-seed stability | No |
| Product Market | `SUFFICIENT FOR MVP DESIGN` | 48 Amazon listings, one Amazon detail, 93 Google product cards, ratings/prices/attributes and social product expression | Multi-ASIN detail consistency, later pages, dedup/relevance outcomes | No |
| Social Content | `STRONG INITIAL COVERAGE` | Product-seeded TikTok, Instagram and YouTube discovery plus selective TikTok/Instagram transcripts and YouTube details | YouTube transcript text, additional formats/pages, visual evidence | No |
| Consumer Voice | `PARTIAL` | 13 Amazon review bodies, 32 snippets, 41 TikTok comments, 167 Instagram comments | Broader usage-experience mix, YouTube comments, full review/comment depth and representativeness | No |

Consumer Voice is partial in breadth/quality, but the evidence is sufficient to define source-specific voice objects and selective enrichment boundaries. More data is a validation/enrichment need, not a blocker to MVP design.

## 23. Architecture-blocking Versus Non-blocking Gaps

### 23.1 Architecture-blocking gap

`NONE OBSERVED`

Current evidence establishes the necessary source distinctions, object families, provenance requirements, missingness semantics, metric boundaries, and broad/selective/deep separation.

### 23.2 Non-blocking / later validation

- Absolute product-seeded search volume.
- Search page 2+ and concept-yield saturation.
- Multi-ASIN Amazon Product capability consistency.
- Larger/full Amazon review access.
- Broader social comment and reply chains.
- Current-product YouTube transcripts and comments.
- Transcript relevance/availability across larger item samples.
- Cross-platform duplicate content, creator, and product identity.
- Longitudinal stability of query, trend, product, content, and metric evidence.
- Visual evidence not represented in text responses.

## 24. P1B Decision

**Verdict:** `P1B OPTIONAL VALIDATION`

P1B is not required before system design. The smallest justified candidates are:

| Candidate | What it would add | Why it does not block Broad MVP |
| --- | --- | --- |
| YT-08 for up to three eligible long videos | Actual long-form spoken transcript evidence | ContentExpression and Transcript objects/boundaries are already established by TikTok/Instagram and YT track eligibility |
| YT-11 for a bounded selected-video sample | YouTube-native comment bodies and reply pagination | Consumer Voice subtype and provenance rules are already established by Amazon, TikTok, and Instagram |

No request is authorized by this verdict.

## 25. Conceptual Data Reality Model

```mermaid
flowchart TD
    PS[ProductSeed]
    QE[QueryExpression / RelatedQuery]
    TS[TrendSignal]
    DR[DiscoveryResult]
    PL[ProductListing]
    PD[ProductDetail]
    PE[ProductExpression]
    CI[ContentItem]
    CE[ContentExpression]
    TR[Transcript]
    PR[ProductReview]
    CC[ConsumerComment]
    PM[PublicMetric]
    TC[TemporalContext]
    RC[RegionContext]
    ID[SourceIdentity]
    PG[EvidenceProvenance]

    PS --> QE
    PS --> TS
    QE --> DR
    DR --> PL
    DR --> CI
    PL --> PD
    PL --> PE
    PD --> PE
    PD --> PR
    CI --> CE
    CI --> TR
    CI --> CC

    TS -. contextualizes .-> QE
    PM -. contextualizes .-> PL
    PM -. contextualizes .-> CI
    TC -. contextualizes .-> TS
    TC -. contextualizes .-> CI
    TC -. contextualizes .-> PR
    TC -. contextualizes .-> CC
    RC -. qualifies .-> DR
    ID -. identifies .-> PL
    ID -. identifies .-> CI
    PG -. traces .-> QE
    PG -. traces .-> PL
    PG -. traces .-> PE
    PG -. traces .-> CE
    PG -. traces .-> TR
    PG -. traces .-> PR
    PG -. traces .-> CC
```

This is a conceptual Data Reality Model. It is not a table schema, ORM, class diagram, service boundary, or implementation plan.

## 26. Evidence Flow

```mermaid
flowchart LR
    S[Amazon / Google / TikTok / Instagram / YouTube]
    R[Raw Provider Evidence]
    O[Evidence Objects: Query / Product / Content / Voice / Trend]
    F[Four Signals: Search Demand / Product Market / Social Content / Consumer Voice]
    C[Future Concept Layer - NOT YET DESIGNED]

    S --> R
    R --> O
    O --> F
    F --> C

    B[Broad Core] --> R
    E[Selective Enrichment] --> R
    D[Deep Dive when justified] --> R
```

## 27. What Cleaning Will Actually Need to Solve

No Cleaning pipeline is designed here. The observed problem set is:

| Problem class | Evidence-backed problems |
| --- | --- |
| `STRING CLEANING` | Exact duplicates, case/whitespace, Unicode/formatting, safe text extraction, language identification, preserving meaningful units such as capacity/pressure/time |
| `STRUCTURAL NORMALIZATION` | Provider section differences, conditional fields, lists versus dicts, missingness states, source-native IDs, time/region semantics, pagination state, and provenance |
| `SEMANTIC NORMALIZATION` | Similar query expressions, duplicate product/content expressions, subtype preservation, seller/creator/review authorship, metric semantics, and potential cross-source overlap |

Structural normalization must not erase original field paths or turn non-equivalent metrics into a common score.

## 28. Semantic Problems for a Later Phase

The future semantic layer must define, not yet solve:

- expression equivalence versus intent difference;
- product form, use case, surface, feature, claim, benefit, pain point, objection, question, and purchase-access language;
- seller claim versus creator claim versus consumer experience;
- product entity similarity versus duplicate listing/content;
- review summary/insight/snippet/body distinctions;
- social CTA response versus product question, public reaction, claimed experience, or objection;
- transcript relevance versus mere non-empty audio text;
- evidence recurrence across products, items, sources, and time windows.

This is a candidate taxonomy problem definition, not an approved ontology.

### 28.1 Future Concept Layer requirements

Without choosing a final semantic model, any future Candidate Concept representation must preserve:

- a human-readable concept label and explicitly defined concept type;
- source expressions/variants without erasing their original wording;
- evidence subtype and authorship context;
- distinct source, product, and content-item support where applicable;
- representative evidence examples that trace to Raw path and original field path;
- source-specific trend/public metrics without universal normalization;
- uncertainty, missingness, and conflicting evidence;
- separation between candidate generation and operator acceptance.

The Future Concept Layer is `NOT YET DESIGNED`. These are evidence requirements, not a class, schema, extraction method, or ranking rule.

## 29. Ranking Evidence Reality

The evidence can support future ranking only if source semantics remain separate:

- expression presence and source diversity;
- distinct product/content coverage after later relevance/dedup work;
- source-native order or metric values under their own contracts;
- Top/Rising/timeseries context under Google Trends semantics;
- review/comment body evidence and source subtype;
- provenance-backed examples.

Current evidence does not support a ranking formula, universal normalized metric, conversion estimate, or composite opportunity score. No formula is proposed in this phase.

## 30. Minimum Business Capability Contract

A Phase 2 MVP design should, at minimum, be able to specify these business capabilities without choosing implementation technology:

| Capability | Minimum contract implied by Phase 1 |
| --- | --- |
| Accept product seed | Preserve original seed and request context |
| Acquire/ingest broad evidence | Retain full Raw evidence from approved core sources |
| Produce prepared evidence objects | Preserve provider, endpoint, native ID, field path, time, region, missingness, and metric semantics |
| Separate expression authorship/type | Keep query, seller product, creator/editorial, review, and comment evidence distinguishable |
| Support selective enrichment | Select representative products/content before detail/transcript/comment requests |
| Build candidate concepts later | Require traceable evidence across source/product/content units rather than opaque output |
| Present evidence-backed output | Show examples, source diversity, boundaries, and uncertainty for operator review |
| Compare experiment variants | Preserve reproducible inputs and allow later evaluation of incremental concept yield |

## 31. What Is Now Designable and What Is Not

### 31.1 Now designable

- The conceptual flow `Raw -> Prepared Evidence -> Candidate Concepts -> Evidence-backed Output`.
- Broad Core versus Selective Enrichment versus Deep Dive gates.
- Provenance, identity scope, time/region context, missingness, and metric-type invariants.
- Source-specific adapters at the capability level without a production Provider framework.
- Operator-visible evidence and experiment comparison requirements.
- A Phase 2 Business Capability MVP specification.

### 31.2 Not yet justified

- Final semantic ontology or canonical concept taxonomy.
- Cleaning/NLP/embedding/LLM implementation choices.
- Ranking formula, thresholds, weights, or universal metric normalization.
- Production database, services, queues, agents, or deployment architecture.
- Fixed crawl depth, full-review strategy, or final saturation threshold.
- Cross-platform identity resolution.
- Automated product-worth, GO/NO-GO, Temu validation, or Ecommerce AI OS behavior.

## 32. Ecommerce AI OS Boundary

Ecommerce AI OS remains explicitly deferred. Phase 1 supports only a product-research experiment and the evidence contract needed for a later MVP design. It does not authorize autonomous selection, opportunity scoring, workflow orchestration, agents, knowledge graphs, vector databases, RAG, or production platform design.

Future compatibility is limited to principles: clear input/output, preserved provenance, replaceable source adapters, no UI lock-in, and no Agent dependency. No Agent, Planner, Memory, Event Bus, Knowledge Graph, or Workflow Engine is designed here.

## 33. Phase 1 Exit Verdict

**Verdict:** `PHASE 1 CLOSED`

The Broad Research data loop is established at an initial representative level:

```text
Product seed
-> multi-source query expressions and trend context
-> product and content discovery
-> native identities
-> selective product/content detail
-> bounded transcript, review, and comment evidence
-> provenance-preserving conceptual evidence objects
```

The closure does not claim complete market coverage or validated candidate concepts. It means no architecture-blocking data-reality unknown remains before MVP business-capability design. P1B, deeper pages, more ASINs, more comments/reviews, and longitudinal sampling are optional validation or later Deep Dive decisions.

## 34. Next Decision Gate

The next phase should be:

> **Phase 2 - Business Capability MVP Design**

Its first design subject should be the evidence flow:

```text
Raw Evidence
-> Prepared Evidence Objects
-> Candidate Concepts
-> Evidence-backed Operator Output
```

The next phase should define business capabilities and acceptance boundaries before code. It must not begin by designing Ecommerce AI OS, agents, production infrastructure, or an opaque NLP pipeline.
