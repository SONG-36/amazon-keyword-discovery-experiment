# Social P0 Raw Response Analysis V0.1

**Seed:** `Steam Cleaner`

**Status:** `FACTUAL PRODUCT-SEEDED P0 RAW RESPONSE ANALYSIS / HUMAN P1 DECISION SUPPORT`

> **Chronology note:** This report records the P0 analysis state before P1 human selection. Human selection was subsequently frozen in `docs/validation/steam_cleaner/10_STEAM_CLEANER_P1_SELECTION_AND_EXECUTION_PLAN.md`, and P1A was later executed according to that staged plan. References in this document to `AWAITING HUMAN SELECTION` are preserved as historical decision-state facts.

## 1. Scope and Evidence Boundary

This report analyzes exactly four existing Social P0 Raw responses. It uses factual structure inspection, descriptive statistics, exact-string comparison, and limited human-readable business relevance judgments. It does not execute an API request, follow pagination, authorize P1, modify Raw data, or implement Cleaning, NLP, Semantic Merge, Keyword Ranking, or a composite score.

Relevance labels apply only to the stored first-page samples and visible metadata:

| Label | Meaning |
|---|---|
| `DIRECT` | Steam cleaner, steam cleaning, a steam-cleaning product, or its use is clearly central. |
| `ADJACENT` | Cleaning, home, car, or equipment is relevant, but steam cleaner is not clearly central. |
| `IRRELEVANT / NOISE` | Available caption/title metadata is substantially unrelated to the current product research. |
| `UNCERTAIN` | Available text is insufficient for a reliable judgment. |

No signed media URL, CDN token URL, avatar URL, downloadable media URL, authenticated Provider URL, or credential is reproduced.

## 2. Source Inventory

The stored counts agree with the prior execution report.

| Endpoint | Platform | Raw file | Size | Provider success | Request seed | Top-level fields | Primary result | Item count | Pagination marker |
|---|---|---|---:|---|---|---|---|---:|---|
| TT-15 | TikTok | `data/raw/social/tiktok/tt15_search_suggestions/steam_cleaner.json` | 912 bytes | `true` | `Steam Cleaner`, region `US` | `success`, `credits_remaining`, `credits_charged`, `suggestions` | `suggestions` | 10 | None |
| TT-17 | TikTok | `data/raw/social/tiktok/tt17_keyword_search/steam_cleaner_page_001.json` | 2,442,598 bytes | `true` | `Steam Cleaner`, region `US` | `success`, `credits_remaining`, `credits_charged`, `search_item_list`, `cursor`, `has_more` | `search_item_list` | 30 | `cursor=30`, `has_more=1` |
| IG-12 | Instagram | `data/raw/social/instagram/ig12_search_reels/steam_cleaner_page_001.json` | 133,234 bytes | `true` | `Steam Cleaner` | `success`, `credits_remaining`, `credits_charged`, `reels`, `next_page` | `reels` | 10 | `next_page=2` |
| YT-10 | YouTube | `data/raw/social/youtube/yt10_search/steam_cleaner_page_001.json` | 20,810 bytes | `true` | `Steam Cleaner`, region `US` | `success`, `credits_remaining`, `credits_charged`, `videos`, `channels`, `playlists`, `shorts`, `shelves`, `lives`, `continuationToken` | `videos`, `shorts` | 20 videos; 25 shorts | `continuationToken` present |

YT-10 also contains 0 channels, 0 playlists, 0 shelves, and 0 lives. IG-12 contains exactly 137 embedded comment objects.

## 3. TikTok Search Suggestions

TT-15 contains 10 dictionary items. Every item has `text`, `position`, `language`, and `score`. All language values are `en`; positions are exactly 0 through 9 in Provider order.

| Order | Text | Position | Score | Language | Descriptive labels |
|---:|---|---:|---:|---|---|
| 1 | `steam cleaner for car` | 0 | 0.019586615 | `en` | Use Case / Surface |
| 2 | `steam cleaner` | 1 | 0.005631178 | `en` | Product Form |
| 3 | `steam cleaners for everything` | 2 | 0.013317652 | `en` | Use Case / Surface |
| 4 | `steam cleaner for couch` | 3 | 0.005693104 | `en` | Use Case / Surface |
| 5 | `steam cleaner carpet` | 4 | 0.0036992938 | `en` | Use Case / Surface |
| 6 | `steam cleaner for house floors` | 5 | 0.0041139578 | `en` | Use Case / Surface |
| 7 | `steam cleaner for walls` | 6 | 0.0013430741 | `en` | Use Case / Surface |
| 8 | `steam cleaner machine` | 7 | 0.0017370798 | `en` | Product Form |
| 9 | `steam cleaner vacuum` | 8 | 0.0010808377 | `en` | Product Form |
| 10 | `steam cleaner mop` | 9 | 0.00093911047 | `en` | Product Form |

The Provider `score` values are recorded without interpretation. They are not search volume, purchase demand, or market size.

### 3.1 Exact-string comparison

Comparison uses only lowercase + trimmed whitespace equality against expressions already recorded in the Amazon and Google analysis documents.

| Comparison | Count | Exact expressions |
|---|---:|---|
| Appears in TikTok + Google | 4 | `steam cleaner for couch`; `steam cleaner carpet`; `steam cleaner for walls`; `steam cleaner vacuum` |
| Appears in TikTok + Amazon | 5 | `steam cleaner for car`; `steam cleaner`; `steam cleaner for couch`; `steam cleaner vacuum`; `steam cleaner mop` |
| Appears in all three | 2 | `steam cleaner for couch`; `steam cleaner vacuum` |
| TikTok-only exact expressions | 3 | `steam cleaners for everything`; `steam cleaner for house floors`; `steam cleaner machine` |

`steam cleaner for car` versus `steam cleaner for cars`, `steam cleaner carpet` versus `steam cleaner for carpet` or `steam cleaner for carpets`, and `steam cleaner mop` versus `steam mop` are visually similar but are not merged.

**Incremental query-expression judgment:** `YES`. Three TT-15 expressions are exact-string additions relative to the recorded Amazon and Google sets. This is an expression-set observation, not demand sizing.

## 4. TikTok Keyword Search

Each `search_item_list` wrapper contains `aweme_info`. The observed `aweme_info` includes `aweme_id`, `aweme_type`, `desc`, `author`, `create_time`, `statistics`, `text_extra`, and conditional commerce/product fields such as `anchors`, `commerce_info`, `products_info`, and `shop_product_url`. The analysis does not follow or reproduce URLs.

All 30 rows provide `play_count`, `digg_count`, `comment_count`, `share_count`, and `collect_count`. Hashtags are represented through `text_extra`; all rows expose creation time. `aweme_type` is 0 for 28 rows and 55 for 2 rows.

### 4.1 Per-item relevance

| Order | Content ID | Author | Caption excerpt | Relevance | Reason | Plays | Likes | Comments | Shares | Collects | Published UTC |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | `7669414959272430881` | `life_with_amyr` | “...cleaning routine... quicker and easier with a steam cleaner...” | DIRECT | Steam cleaner routine and deep-clean benefit are central. | 1,325,061 | 3,102 | 97 | 323 | 1,036 | 2026-08-02 |
| 2 | `7667331012480765215` | `kikisdeals` | “My house smells and looks so clean... using a steam cleaner” | DIRECT | Home steam-cleaning outcome is explicit. | 672,828 | 4,372 | 74 | 639 | 1,482 | 2026-07-27 |
| 3 | `7666855010675854623` | `mothertucker00` | “#upgradedsteamcleaner #nontoxiccleaning... #powerofsteam” | DIRECT | Hashtags explicitly center an upgraded steam cleaner and non-toxic cleaning. | 975,476 | 3,021 | 92 | 687 | 1,488 | 2026-07-26 |
| 4 | `7669466006003207455` | `cleaningexpert72` | “Portable Handheld Steam Cleaner... high-temperature, pressurized steam...” | DIRECT | Product form, mechanism, and dirt-removal use are explicit. | 98,270 | 442 | 4 | 96 | 143 | 2026-08-02 |
| 5 | `7666252545609796878` | `elen_lifehacks` | “Cleaning with steam... Product link... #BeforeAndAfter” | DIRECT | Steam-cleaning demonstration and product promotion are explicit. | 3,092 | 29 | 15 | 11 | 12 | 2026-07-25 |
| 6 | `7583922571544890655` | `shinewithme9877` | “I Stopped Going to Detail Shops After This. #steamcleaner...” | DIRECT | Steam cleaner is presented as a car-detailing alternative. | 2,536,823 | 6,475 | 98 | 2,058 | 2,416 | 2025-12-15 |
| 7 | `7676320690919771405` | `trutech` | “Dreame N20... 100°C steam... carpets, upholstery, sofas...” | DIRECT | Named product, temperature, and multiple surfaces are explicit. | 24,886 | 301 | 5 | 25 | 28 | 2026-08-21 |
| 8 | `7672518418821647648` | `life_with_amyr` | “steam mop that turns into a handheld steam cleaner...” | DIRECT | Convertible product form and cleaning routine are explicit. | 106,912 | 176 | 6 | 17 | 40 | 2026-08-10 |
| 9 | `7668256982226193694` | `cleaningexpert72` | “...washing machine... Gunakan steam cleaner...” | DIRECT | Steam cleaner is used for washing-machine interior treatment and odor. | 937,785 | 2,363 | 28 | 1,547 | 1,033 | 2026-07-30 |
| 10 | `7659373495259778318` | `cleaningbabeeasy` | “You need to stand in the light... #steamcleaning... #uwantY100steam” | DIRECT | Product-specific steam-cleaning metadata is present, though caption detail is thin. | 983,652 | 5,210 | 41 | 666 | 1,938 | 2026-07-06 |
| 11 | `7665727832387030303` | `fendo625` | “This steam cleaner is literally a lifesaver and it's on sale...” | DIRECT | Product and retail language are central. | 367,183 | 4,886 | 182 | 1,279 | 1,861 | 2026-07-23 |
| 12 | `7654140708034530582` | `brizelle.uk` | “It’s actually so helpful... #deepclean... #steamcleaner” | DIRECT | Product and deep-clean context are explicit, though generic. | 2,658,853 | 23,980 | 172 | 5,348 | 7,662 | 2026-06-22 |
| 13 | `7643490734204521749` | `shoprism` | “Powerful handheld... dirt, grease, and stains... kitchen, bathroom, tiles...” | DIRECT | Product form, problems, and surfaces are explicit. | 24,900 | 121 | 2 | 94 | 38 | 2026-05-24 |
| 14 | `7654048475684064525` | `thekimberlyjeanne` | “@Phueut... without any harsh chemicals... #chemicalfree” | DIRECT | Named representative product and chemical-free use are explicit. | 5,229 | 21 | 1 | 29 | 8 | 2026-06-22 |
| 15 | `7675749391071710482` | `affordable_market_kenya` | “Multifunctional 16in1 Steam Cleaner... #greaseremover” | DIRECT | Product configuration, price context, and grease use are explicit. | 118,463 | 3,166 | 69 | 1,535 | 2,879 | 2026-08-19 |
| 16 | `7649709442111507726` | `hattyroom_easy_clean` | “hot steam can melt stains, dirt, and sticky stains... Free from... chemicals” | DIRECT | Mechanism, pain points, and chemical-free claim are explicit. | 945,745 | 1,557 | 48 | 350 | 687 | 2026-06-14 |
| 17 | `7649954118210997518` | `whitneykailyn_` | “clean smarter, not harder... Dreame N20 Steam Cleaner...” | DIRECT | Named steam cleaner and time-saving framing are explicit. | 22,789 | 256 | 21 | 16 | 82 | 2026-06-11 |
| 18 | `7669193240293297438` | `officialarsalanak` | “Busy Moms Need to See This!... @Phueut-Official #steamcleaner” | DIRECT | Named product and audience framing are explicit, though use detail is limited. | 15,480 | 2,431 | 43 | 29 | 185 | 2026-08-01 |
| 19 | `7637459492237610271` | `cqr0vf9tsr2sig7` | “High-temp steam, deep cleaning. Eco-friendly & chemical-free.” | DIRECT | Mechanism and selling-point language are explicit. | 981,891 | 2,307 | 78 | 1,325 | 1,065 | 2026-05-08 |
| 20 | `7641620778999401750` | `filar_cleaning` | “I’m so mad at these ads... #steamcleaner... #AIslop” | ADJACENT | Reaction to steam-cleaner advertising is central, not product use. | 466,768 | 12,371 | 129 | 793 | 429 | 2026-05-19 |
| 21 | `7669462054792695060` | `drew.hallgrimson` | “a few cleaning tools that every man needs...” | ADJACENT | Steam cleaner appears within a broader cleaning-tool set. | 53,105 | 4,758 | 22 | 273 | 1,760 | 2026-08-02 |
| 22 | `7662890724643376414` | `mothertucker00` | “#portablesteamcleaner #steamcleaning #nontoxiccleaning...” | DIRECT | Portable steam cleaner and non-toxic cleaning are explicit. | 244,380 | 521 | 40 | 137 | 225 | 2026-07-15 |
| 23 | `7674386309279943950` | `kikisdeals` | “The steam cleaner really makes my life so much easier...” | DIRECT | Product and convenience benefit are central. | 50,665 | 167 | 4 | 19 | 47 | 2026-08-15 |
| 24 | `7674212807092489494` | `bexfaye13` | “What?!... #steamcleaner #steamclean #cleaninghack” | UNCERTAIN | Tags are relevant but available caption does not reveal the actual use. | 938 | 2 | 0 | 0 | 3 | 2026-08-15 |
| 25 | `7672255703297379615` | `brizelle.jenna` | “5 ways to use a steam cleaner...” | DIRECT | Multi-use steam-cleaner list format is explicit. | 102,734 | 6,504 | 29 | 701 | 759 | 2026-08-10 |
| 26 | `7655142762387442975` | `sparkclean.cs` | “...steam cleaner en su compañía... nos ha ayudado...” | DIRECT | Commercial cleaning-company usage is explicit. | 92,462 | 4,814 | 762 | 612 | 1,262 | 2026-06-25 |
| 27 | `7671812703488363789` | `hannahbentley` | “we only clean our floors with this... #sharksteampickup...” | DIRECT | Floor-focused steam pickup product use is explicit. | 23,966 | 121 | 4 | 28 | 39 | 2026-08-08 |
| 28 | `7640301532591721758` | `rachel_meaders` | “Spotless!... linked in my bio... #steamcleaner #amazonfinds” | DIRECT | Steam-cleaner outcome and product access are explicit. | 1,224,072 | 28,001 | 120 | 6,085 | 7,242 | 2026-05-16 |
| 29 | `7638490102829714702` | `cleaningfairysharie33` | “deep cleaning without my steam cleaner... saves... time on tile, grout...” | DIRECT | Product, benefit, and surfaces are explicit. | 11,433 | 203 | 11 | 14 | 58 | 2026-05-11 |
| 30 | `7674705948111359254` | `alphacleaningservice` | “Book your home... #professionalcleaning #carpetcleaning #steamcleaner” | ADJACENT | Professional cleaning service is central; product use is not described. | 4,146 | 276 | 9 | 6 | 44 | 2026-08-16 |

Current first-page classification: `DIRECT=26`, `ADJACENT=3`, `IRRELEVANT / NOISE=0`, `UNCERTAIN=1`. The direct ratio is 26/30, or 86.7%. This ratio is not extrapolated to TikTok as a whole.

### 4.2 Observed content expressions

The DIRECT and ADJACENT sample visibly includes portable handheld units, steam mops convertible to handheld units, steam machines, a 16-in-1 unit, and a floor steam-pickup form. Observed scenes and surfaces include car detailing, whole-home routines, kitchen, bathroom, tile, grout, oven, washing-machine interiors, floors, carpet, upholstery, sofa, grease, dirt, sticky stains, and odors.

Observed claims or framing include high-temperature or pressurized steam, 100°C steam, chemical-free or non-toxic cleaning, time-saving, stain and grease removal, retail sale or product-link prompts, before/after framing, cleaning routines, product demonstrations, listicles, and professional-service promotion. These are expressions observed in one first-page sample, not market-frequency estimates.

### 4.3 Metric distribution

| Metric | Coverage | Min | Median | Max |
|---|---:|---:|---:|---:|
| `play_count` | 30/30 | 938 | 104,823 | 2,658,853 |
| `digg_count` | 30/30 | 2 | 2,335 | 28,001 |
| `comment_count` | 30/30 | 0 | 34.5 | 762 |
| `share_count` | 30/30 | 0 | 298 | 6,085 |
| `collect_count` | 30/30 | 3 | 558 | 7,662 |

Publish-time range is 2025-12-15 through 2026-08-21 UTC. Maximum values are `OUTLIER OBSERVED`; no causal, conversion, or product-claim inference is made from them.

## 5. TikTok P1 Candidate Shortlist

These are candidates for human review, not selected or authorized P1 work.

| Content ID | Author | Short caption | Observed use case | Why candidate | TT-06 Detail | TT-07 Transcript | TT-10 Comments |
|---|---|---|---|---|---|---|---|
| `7669466006003207455` | `cleaningexpert72` | Portable handheld, high-temperature pressurized steam | Grease, dirt, home surfaces | Rich mechanism and product-form language | YES | YES | OPTIONAL |
| `7583922571544890655` | `shinewithme9877` | Replacing detail-shop visits | Car detailing | Distinct car scene and substantial public interaction | YES | YES | YES |
| `7676320690919771405` | `trutech` | Dreame N20 at 100°C | Carpet, upholstery, sofa | Different machine form and multiple soft surfaces | YES | YES | OPTIONAL |
| `7668256982226193694` | `cleaningexpert72` | Steam treatment inside a washing machine | Odor and appliance interior | Distinct pain point and non-obvious application | YES | YES | YES |
| `7638490102829714702` | `cleaningfairysharie33` | Saves time on tile and grout | Tile and grout deep cleaning | Information-rich use case despite modest metrics | YES | YES | YES |

## 6. Instagram Search Reels

IG-12 is a Google-indexed Reels source and is not equivalent to complete Instagram-native search. Each reel exposes `id`, `shortcode`, `caption`, `owner`, `taken_at`, `like_count`, `comment_count`, and an embedded `comments` list. No view/play field appears in these 10 reel items.

| Order | Reel ID / shortcode | Owner | Caption excerpt | Relevance | Reason | Views | Likes | Comment count | Embedded | Taken time |
|---:|---|---|---|---|---|---|---:|---:|---:|---|
| 1 | `3957739256859456537` / `DbstuKWufQZ` | `beyond_gray` | “This one cleaning tool does it all... Comment STEAM CLEAN...” | DIRECT | Steam-cleaner product and broad household use are explicit. | NOT AVAILABLE | 1,074 | 3,921 | 15 | 2026-08-06 |
| 2 | `3804145279163228627` / `DTLCfnmgOHT` | `diyplaybook` | “This steam cleaner has completely changed the way I clean my house...” | DIRECT | Product and repeated whole-home use are explicit. | NOT AVAILABLE | 12,239 | 5,395 | 15 | 2026-01-06 |
| 3 | `3837989870992816562` / `DVDR3QAEvmy` | `anki_di_rassoiii` | “Steam Cleaning... Kills 99.99% germs... without harsh chemicals...” | DIRECT | Steam cleaning and claim language are explicit. | NOT AVAILABLE | 28,389 | 25,213 | 15 | 2026-02-22 |
| 4 | `3807655409931506530` / `DTXgmvoD9Ni` | `carolina.mccauley` | “You don’t need a new couch. You need a deep clean...” | DIRECT | Couch steam cleaning and a replacement-avoidance pain point are explicit. | NOT AVAILABLE | 3 | 994 | 15 | 2026-01-11 |
| 5 | `3867132140526321182` / `DWq0DFfkT4e` | `urbanhomeandstylee` | “One machine... from tough grease to stubborn stains...” | DIRECT | Product and grease/stain use are explicit. | NOT AVAILABLE | 51,468 | 49,870 | 15 | 2026-04-03 |
| 6 | `3936017589976418236` / `DafiyToO8e8` | `beyond_gray` | “...comes with... [multiple attachments]... Comment STEAM CLEAN...” | DIRECT | Product configuration and access CTA are explicit. | NOT AVAILABLE | 501 | 915 | 15 | 2026-07-07 |
| 7 | `3690317427184610322` / `DM2pCXbxawS` | `sagephillipshome` | “Dupray Neat Steam Cleaner... Lightweight, chemical-free...” | DIRECT | Named product and product-form claims are explicit. | NOT AVAILABLE | 195 | 107 | 15 | 2025-08-02 |
| 8 | `3813960438346799797` / `DTt6M-7Ddq1` | `apieceofmyglamhome` | “Clean your home with JUST water... no harsh chemicals...” | DIRECT | Water-only household steam cleaning is explicit. | NOT AVAILABLE | 1,292 | 1,063 | 15 | 2026-01-20 |
| 9 | `3849456681978274796` / `DVsBHT7kaPs` | `the.stock.list` | “best steam cleaner... tank is huge... comes with a ton...” | DIRECT | Product search, tank size, and accessories are explicit. | NOT AVAILABLE | 53 | 118 | 13 | 2026-03-10 |
| 10 | `3916521008309215538` / `DZaRxs_oCEy` | `_smithhome` | “steam cleaner... lived up to all expectations... send... link” | DIRECT | Product evaluation and access CTA are explicit. | NOT AVAILABLE | 4,601 | 812 | 4 | 2026-06-10 |

Current first-page classification: `DIRECT=10`, `ADJACENT=0`, `IRRELEVANT / NOISE=0`, `UNCERTAIN=0`. This is not extrapolated beyond the stored Google-indexed first page.

### 6.1 Metric observation

| Metric | Coverage | Min | Median | Max |
|---|---:|---:|---:|---:|
| Views/plays | 0/10 | NOT AVAILABLE | NOT AVAILABLE | NOT AVAILABLE |
| Likes | 10/10 | 3 | 1,183 | 51,468 |
| Comment count | 10/10 | 107 | 1,028.5 | 49,870 |

Taken-time range is 2025-08-02 through 2026-08-06. These public metrics are contextual observations, not conversion evidence.

## 7. Instagram Embedded Consumer Voice

The Raw contains exactly 137 embedded comment objects, and all 137 contain non-empty text. Distribution by reel is:

| Reel ID | Embedded comments |
|---|---:|
| `3957739256859456537` | 15 |
| `3804145279163228627` | 15 |
| `3837989870992816562` | 15 |
| `3807655409931506530` | 15 |
| `3867132140526321182` | 15 |
| `3936017589976418236` | 15 |
| `3690317427184610322` | 15 |
| `3813960438346799797` | 15 |
| `3849456681978274796` | 13 |
| `3916521008309215538` | 4 |

Most bodies are one- or two-word responses such as “Steam,” “Steam clean,” “Link,” or “Shop,” directly matching caption prompts. They provide real public interaction bodies, but the strong call-to-action shape limits independent problem, usage-experience, and objection evidence.

| Consumer Voice role | Observed evidence |
|---|---|
| Question | “What brand” |
| Usage Experience | NOT OBSERVED in the embedded sample |
| Positive Reaction | “This is the best”; “Veramente bello e comodi” |
| Negative / Objection | NOT OBSERVED in the embedded sample |
| Product Request / Purchase Intent Expression | “How to order”; “I need the link”; “okay I think I need this”; repeated “Link” or “Shop” requests |
| Use-case Suggestion | NOT OBSERVED in the embedded sample |
| Comparison | NOT OBSERVED in the embedded sample |
| Other | Caption-trigger keywords such as “Steam clean” and “Steam” |

Representative, higher-information excerpts are listed without usernames. These are public comments, not verified-purchaser reviews.

| Reel ID | Comment excerpt | Observed role |
|---|---|---|
| `3867132140526321182` | “How to order” | Product Request / Purchase Intent Expression |
| `3690317427184610322` | “This is the best” | Positive Reaction |
| `3690317427184610322` | “Veramente bello e comodi” | Positive Reaction |
| `3690317427184610322` | “okay I think I need this” | Product Request / Purchase Intent Expression |
| `3813960438346799797` | “I need the link” | Product Request / Purchase Intent Expression |
| `3849456681978274796` | “What brand” | Question |
| `3849456681978274796` | “Can I get the link?” | Product Request / Purchase Intent Expression |
| `3849456681978274796` | “Send it to me please” | Product Request / Purchase Intent Expression |

**Consumer Voice readiness:** `READY FOR INITIAL EVIDENCE`, specifically for CTA response, product-access interest, a brand question, and limited positive reaction. It is not ready as rich usage-experience, objection, or verified-purchaser evidence.

## 8. Instagram P1 Candidate Shortlist

| Reel ID / shortcode | Owner | Observed use case | Why candidate | IG-06 Detail | IG-07 Transcript | IG-15 Comments |
|---|---|---|---|---|---|---|
| `3804145279163228627` / `DTLCfnmgOHT` | `diyplaybook` | Whole-home repeat use | Rich caption and substantial public interaction | YES | YES | YES |
| `3807655409931506530` / `DTXgmvoD9Ni` | `carolina.mccauley` | Couch deep cleaning | Distinct surface and replacement-avoidance framing | YES | YES | OPTIONAL |
| `3867132140526321182` / `DWq0DFfkT4e` | `urbanhomeandstylee` | Grease and stubborn stains | Highest observed likes/comments; current embedded text is CTA-heavy | YES | YES | YES |
| `3849456681978274796` / `DVsBHT7kaPs` | `the.stock.list` | Large tank and accessories | Product-configuration detail plus brand/link questions | YES | YES | OPTIONAL |

## 9. YouTube Videos

Video items expose `type`, `id`, `title`, `channel`, `viewCountText`, `viewCountInt`, `publishedTimeText`, `publishedTime`, `lengthText`, and `lengthSeconds`. `DESCRIPTION NOT AVAILABLE IN SEARCH RESPONSE`. Likes and comments are also `NOT AVAILABLE` in this Search response.

| Order | Video ID | Title | Channel | Views | Publish time | Duration | Relevance | Reason |
|---:|---|---|---|---:|---|---|---|---|
| 1 | `n9s9iRsYx7E` | The Best Way to Clean Your Home with a Steam Cleaner | Clean That Up | 629,984 | 1 year ago | 9:32 | DIRECT | Home steam-cleaning tutorial is explicit. |
| 2 | `AoY2tOr9GYg` | Steam Cleaner Tutorial: Setup, Use & Real-World Results | Gautye | 33,038 | 1 year ago | 3:40 | DIRECT | Setup, use, and results are explicit. |
| 3 | `cOk2cGrOuEc` | Can You Use a Steam Cleaner on Every Item in Your House? | Lifehacker | 517,516 | 5 years ago | 4:04 | DIRECT | Surface/applicability question is explicit. |
| 4 | `GH3pilq9IIQ` | We Tested The Top 5 Steam Cleaners on Amazon | Top Pick Zone | 40,932 | 11 months ago | 6:07 | DIRECT | Multi-product test/comparison is explicit. |
| 5 | `P4eVeKeUM-M` | Karcher Steam Cleaner Review: Do you really need it? | Hex Yeah Pottery | 527,155 | 1 year ago | 17:55 | DIRECT | Named-product review is explicit. |
| 6 | `ns-v60_7fGE` | Dupray Neat Steam Cleaner Review: Pros, Cons & Real Examples | Actually Helpful Reviews | 70,027 | 1 year ago | 3:44 | DIRECT | Review, pros/cons, and examples are explicit. |
| 7 | `s3bN2cAzGl0` | Steamer vs Extractor: Which Should You Get? (For Car Detailing) | Auto Care HQ Extra | 607,159 | 1 year ago | 4:30 | DIRECT | Steam equipment comparison for detailing is central. |
| 8 | `U94qcQXmKUw` | Steam Cleaner for Your Car: McCulloch vs Wagner vs Harbor Freight | IMJOSHV | 417,343 | 3 years ago | 26:16 | DIRECT | Car-use multi-brand comparison is explicit. |
| 9 | `r3ctIqwEBnc` | Spring Cleaning Trick... Steamshot Clean 101 | Do It On A Dime | 955,238 | 5 years ago | 7:08 | DIRECT | SteamShot tutorial framing is explicit. |
| 10 | `e5muqmoIkgA` | Steam Cleaning Car Engine: How To | Power Source Tool | 123,309 | 5 years ago | 3:55 | DIRECT | Car-engine use case is explicit. |
| 11 | `9NhkJ9Nn9k8` | Avoid Buying Into Gimmicks: Dupray Neat Steaming Cleaner | The Gizmo Garage | 14,824 | 2 years ago | 8:18 | DIRECT | Product objection/critical review is explicit. |
| 12 | `RzTSmuxhoME` | Karcher SC2 Steam Cleaner Review: Worth Buying? | TechNicola | 427,533 | 2 years ago | 4:30 | DIRECT | Named-product purchase evaluation is explicit. |
| 13 | `sKf9lQvb894` | Handheld Steam Cleaner: Comforday Review and Demo | Meem Reviews | 280,219 | 5 years ago | 4:48 | DIRECT | Handheld review and demonstration are explicit. |
| 14 | `hX06f6kR3Uo` | Best Handheld Steam Cleaner: Top 5 Review 2025 | Elite 5 Picks | 8,301 | 1 year ago | 3:27 | DIRECT | Handheld best-of comparison is explicit. |
| 15 | `Hjd3mOao1TI` | EVERYONE Will Want One After Watching THIS | Clean Freak & Germaphobe | 247,349 | 3 years ago | 6:47 | UNCERTAIN | Title does not identify the product and no description is present. |
| 16 | `mLPp4yIHQTA` | How to Steam Clean a Car Interior: McCulloch MC1375 Review | CLEAN CAR CHRIS | 111,043 | 1 year ago | 11:07 | DIRECT | Car-interior guide and product review are explicit. |
| 17 | `_ilJdUQH5aQ` | McCulloch Steam Cleaners Review & Comparison: MC1275 vs MC1375 vs MC1385 | Vacuum Wars Extra | 79,635 | 2 years ago | 6:12 | DIRECT | Model comparison is explicit. |
| 18 | `n_cX0jc3Tuc` | McCulloch MC1385 Deluxe Canister Steam Cleaner | Jay Reviews | 37,959 | 1 year ago | 5:48 | DIRECT | Canister product review is explicit. |
| 19 | `lZeXADhf8NA` | Dupray Neat Steam Cleaner vs McCulloch | Clean Freak & Germaphobe | 371,809 | 5 years ago | 20:10 | DIRECT | Cross-brand comparison is explicit. |
| 20 | `kfMHxiDng3E` | Karcher SC3 Unboxing & Detailed Cleaning Demo / Applications | PLIDD | 259,033 | 4 years ago | 10:07 | DIRECT | Unboxing, demonstration, and applications are explicit. |

Videos classification: `DIRECT=19`, `ADJACENT=0`, `IRRELEVANT / NOISE=0`, `UNCERTAIN=1`.

## 10. YouTube Shorts

Short items expose `type`, `id`, `title`, `viewCountText`, and `viewCountInt`. Channel, publish time, duration, description, likes, and comments are not available in these 25 Search items.

| Order | Short ID | Title | Channel | Views | Publish time | Relevance | Reason |
|---:|---|---|---|---:|---|---|---|
| 1 | `7rx76vQtrNA` | Best Steam Cleaner on Amazon Under $100 | NOT AVAILABLE | 383,000 | NOT AVAILABLE | DIRECT | Price/product recommendation is explicit. |
| 2 | `HPavJgOZl7E` | 6 Ways You Can Use Your Steam Cleaner | NOT AVAILABLE | 600,000 | NOT AVAILABLE | DIRECT | Multi-use demonstration is explicit. |
| 3 | `sh9f_5I_HFQ` | Powerful Handheld Steam Cleaner Removes Stubborn Stains | NOT AVAILABLE | 190,000 | NOT AVAILABLE | DIRECT | Form and stain-removal claim are explicit. |
| 4 | `waLmX_RCOI0` | Effortless Cleaning with a Handheld Steam Cleaner | NOT AVAILABLE | 169,000 | NOT AVAILABLE | DIRECT | Product use is explicit. |
| 5 | `o8Qs1LL5Tb0` | Handheld Steam Cleaner Review & Demo: Clean Without Chemicals | NOT AVAILABLE | 76,000 | NOT AVAILABLE | DIRECT | Review, demo, and chemical-free claim are explicit. |
| 6 | `n7_el5mQdcs` | Useful or Useless? Steam Cleaner for Car Detailing | NOT AVAILABLE | 451,000 | NOT AVAILABLE | DIRECT | Car-detailing evaluation is explicit. |
| 7 | `Bxrt8Gb6_lM` | Steam Clean My House with Me | NOT AVAILABLE | 202,000 | NOT AVAILABLE | DIRECT | Whole-home use is explicit. |
| 8 | `bexHIC6cpmA` | 5 Surfaces You Need to Spring Clean with the Neat | NOT AVAILABLE | 291,000 | NOT AVAILABLE | DIRECT | Multi-surface use is explicit. |
| 9 | `waiIyndqQm0` | Steam Shot Worth It? | NOT AVAILABLE | 603,000 | NOT AVAILABLE | DIRECT | Product evaluation is explicit. |
| 10 | `llgTCRmscA8` | Steam Cleaner Honest Review | NOT AVAILABLE | 94,000 | NOT AVAILABLE | DIRECT | Product review is explicit. |
| 11 | `bZyCtjtoSUg` | Steam Cleaning Bathroom: Wagner 915e | NOT AVAILABLE | 7,500,000 | NOT AVAILABLE | DIRECT | Bathroom and named product are explicit. |
| 12 | `SnUX-8A9bP4` | 2500W Steam Cleaner Kit for Kitchen & Car | NOT AVAILABLE | 104,000 | NOT AVAILABLE | DIRECT | Power, kit form, and two use cases are explicit. |
| 13 | `vRFVcS6f1y4` | Home Steam Cleaning with Dirt Devil Handheld Steamer | NOT AVAILABLE | 49,000 | NOT AVAILABLE | DIRECT | Named handheld product and home use are explicit. |
| 14 | `b_Nyftg8kl0` | In-car Steam Cleaning Machine | NOT AVAILABLE | 994,000 | NOT AVAILABLE | DIRECT | Car product form is explicit. |
| 15 | `RfgD-lf_x6A` | Dupray Neat: Compact, Lightweight, 20% Off | NOT AVAILABLE | 171,000 | NOT AVAILABLE | DIRECT | Product form, attributes, and retail framing are explicit. |
| 16 | `JHHCCI8etao` | The Bissell Steam Shot Is Insane | NOT AVAILABLE | 142,000 | NOT AVAILABLE | DIRECT | Named product reaction is explicit. |
| 17 | `E-pH6mPbrRQ` | Bissell SteamShot Hard Surface Steam Cleaner | NOT AVAILABLE | 175,000 | NOT AVAILABLE | DIRECT | Product and hard-surface use are explicit. |
| 18 | `5yN93w7H9XI` | Steam Cleaning the Car with Dupray Nest Plus | NOT AVAILABLE | 4,100,000 | NOT AVAILABLE | DIRECT | Car use and named product are explicit. |
| 19 | `-hsznDDJj-w` | Clean Your Kitchen with Steam | NOT AVAILABLE | 453,000 | NOT AVAILABLE | DIRECT | Kitchen steam-cleaning use is explicit. |
| 20 | `G3j8maohiTs` | PHUEUT Steam Cleaner for Upholstery Cleaning | NOT AVAILABLE | 623,000 | NOT AVAILABLE | DIRECT | Representative product and upholstery use are explicit. |
| 21 | `VZC8xz0CW4E` | You Have to Get a Steam Cleaner | NOT AVAILABLE | 2,100,000 | NOT AVAILABLE | DIRECT | Product recommendation is explicit. |
| 22 | `nY7DG4li0vA` | Handheld Steam Cleaner for Home & Office | NOT AVAILABLE | 26,000 | NOT AVAILABLE | DIRECT | Product form and locations are explicit. |
| 23 | `Cbz68N7kwDY` | Under $40 Grant's Handheld Steam Cleaner | NOT AVAILABLE | 482,000 | NOT AVAILABLE | DIRECT | Price, brand, and form are explicit. |
| 24 | `02fI35Ki9Wk` | How to Use Karcher SC1 Steam Cleaner | NOT AVAILABLE | 1,100,000 | NOT AVAILABLE | DIRECT | Named-product tutorial is explicit. |
| 25 | `lYECyIsV9S8` | Steamers We Think Are Best for Detailing | NOT AVAILABLE | 234,000 | NOT AVAILABLE | DIRECT | Detailing best-of framing is explicit. |

Shorts classification: `DIRECT=25`, `ADJACENT=0`, `IRRELEVANT / NOISE=0`, `UNCERTAIN=0`.

Videos provide reviews, tutorials, demonstrations, model and brand comparisons, household use, car detailing, car-engine cleaning, and critical purchase evaluation. Shorts add compact hooks around price, product form, surfaces, bathroom, kitchen, car, upholstery, chemical-free use, and quick how-to framing. Titles are not treated as transcripts.

### 10.1 Metric observation

| Resource | View coverage | Min | Median | Max | Publish-time coverage | Likes/comments |
|---|---:|---:|---:|---:|---:|---|
| Videos | 20/20 | 8,301 | 253,191 | 955,238 | 20/20 | NOT AVAILABLE |
| Shorts | 25/25 | 26,000 | 291,000 | 7,500,000 | 0/25 | NOT AVAILABLE |

The Short maximum is `OUTLIER OBSERVED`. No causal or conversion interpretation is attached.

## 11. YouTube P1 Candidate Shortlist

| ID | Type | Title | Channel | Relevance | Why candidate | YT-07 Detail | YT-08 Transcript | YT-11 Comments |
|---|---|---|---|---|---|---|---|---|
| `n9s9iRsYx7E` | Video | Best Way to Clean Your Home with a Steam Cleaner | Clean That Up | DIRECT | Broad household tutorial and long-form context | YES | YES | OPTIONAL |
| `mLPp4yIHQTA` | Video | How to Steam Clean a Car Interior | CLEAN CAR CHRIS | DIRECT | Distinct car scene and detailed guide format | YES | YES | OPTIONAL |
| `_ilJdUQH5aQ` | Video | McCulloch MC1275 vs MC1375 vs MC1385 | Vacuum Wars Extra | DIRECT | Product-model comparison and decision language | YES | YES | OPTIONAL |
| `HPavJgOZl7E` | Short | 6 Ways You Can Use Your Steam Cleaner | NOT AVAILABLE | DIRECT | Compact multi-use expression | YES | OPTIONAL | OPTIONAL |
| `G3j8maohiTs` | Short | PHUEUT Steam Cleaner for Upholstery Cleaning | NOT AVAILABLE | DIRECT | Representative ASIN brand and distinct upholstery use | YES | OPTIONAL | OPTIONAL |

Any future YT-08 execution remains conditional on YT-07 confirming that a caption track exists.

## 12. Cross-platform Current-product Comparison

| Platform / endpoint | First-page yield | Direct | Adjacent | Noise | Uncertain | Text richness | Comment bodies | Performance metrics | Pagination | Current-product usefulness |
|---|---:|---:|---:|---:|---:|---|---|---|---|---|
| TikTok TT-15 | 10 suggestions | N/A | N/A | N/A | N/A | Short query expressions | No | Provider score, not interpreted | No | Adds product-form and surface query candidates |
| TikTok TT-17 | 30 posts | 26 | 3 | 0 | 1 | Medium-rich captions, hashtags, product metadata | No; counts only | Plays, likes, comments, shares, collects | `has_more=1` | Strong scene, product-form, claim, and creative-framing evidence |
| Instagram IG-12 | 10 reels | 10 | 0 | 0 | 0 | Rich captions and owner metadata | Yes, 137 embedded | Likes and comment counts; views absent | `next_page=2` | Strong product captions plus initial CTA-shaped Consumer Voice |
| YouTube YT-10 Videos | 20 videos | 19 | 0 | 0 | 1 | Titles only; long-form duration/context signals | No | Views; likes/comments absent | Token present | Strong review, tutorial, and comparison candidate discovery |
| YouTube YT-10 Shorts | 25 shorts | 25 | 0 | 0 | 0 | Titles only; compact hooks | No | Views; likes/comments and time absent | Token present | Strong short-form use-case and hook discovery |

### 12.1 Platform complementarity

TikTok adds current query expressions through TT-15 and short-form scene, claim, retail, and creative framing through TT-17. Instagram adds caption-rich Google-indexed product demonstrations and the only P0 comment bodies, although most comments respond to link/keyword CTAs. YouTube adds long-form tutorial, review, critical evaluation, model comparison, and car-detailing candidates, plus a separate short-form hook layer.

For search-expression discovery, TikTok provides incremental exact strings. For scenario discovery, all three add evidence, with TikTok and YouTube showing the broadest visible variety. For product/selling-point expression, TikTok and Instagram captions are richer at P0. For Consumer Voice, Instagram is the only platform with bodies. For long-form depth, YouTube is the clear source, while TikTok and YouTube Shorts provide compact framing. All three provide some public performance context, but the fields and coverage differ and are not directly normalized.

## 13. Search-expression Incremental Value

TT-15 has 4 exact overlaps with the recorded Google expression set, 5 with Amazon, 2 present in all three, and 3 TikTok-only exact expressions. Therefore TikTok adds incremental query expressions: `YES`. No stemming, singular/plural merge, word-order merge, or semantic similarity was used.

## 14. Consumer Voice Readiness

| Platform | Status | Evidence |
|---|---|---|
| TikTok | `P1 REQUIRED` | TT-17 contains comment counts but no comment bodies. |
| Instagram | `READY FOR INITIAL EVIDENCE` | IG-12 contains 137 non-empty bodies, primarily CTA responses plus limited link/order/brand questions and positive reactions. |
| YouTube | `P1 REQUIRED` | YT-10 Search contains no comment bodies. |

Instagram is ready only for initial public interaction evidence. It is not a substitute for verified-purchaser reviews or broad usage-experience evidence.

## 15. Pagination Decision

| Endpoint | Marker | Decision | Reason |
|---|---|---|---|
| TT-17 | `cursor=30`, `has_more=1` | `FIRST PAGE SUFFICIENT FOR P1 DECISION` | 26 direct items and diverse scenes already support a candidate shortlist. |
| IG-12 | `next_page=2` | `FIRST PAGE SUFFICIENT FOR P1 DECISION` | All 10 reels are direct and four distinct candidates are available. |
| YT-10 | `continuationToken` present | `FIRST PAGE SUFFICIENT FOR P1 DECISION` | 44 of 45 visible resources are direct and both long/short formats support selection. |

No second page was requested. Pagination may be reconsidered only after human selection if candidate diversity proves insufficient.

## 16. P1 Decision Table

**Current status:** `AWAITING HUMAN SELECTION`

| Platform | Candidate count | Detail need | Transcript need | Comments need | Reason | Current unresolved question |
|---|---:|---|---|---|---|---|
| TikTok | 5 | YES | YES | YES / OPTIONAL by candidate | Visual/audio context and comment bodies are absent from Search Raw | Which scenes and product forms should receive the limited P1 budget? |
| Instagram | 4 | YES | YES | YES / OPTIONAL by candidate | Captions are rich, but embedded comments are CTA-heavy and capped per reel | Which candidates need comments beyond the embedded preview? |
| YouTube | 5 | YES | Conditional | OPTIONAL | Search has titles and views but no description, comments, or transcript | Which video has a usable caption track, and which format best fills the evidence gap? |

This table prepares a decision; it does not state `P1 AUTHORIZED`.

## 17. Updated Four-signal Coverage

| Signal | Current status | Current implication |
|---|---|---|
| Search demand | `STRONG INITIAL COVERAGE` | Existing Amazon/Google expressions plus TT-15 provide multi-source query evidence. |
| Product market | `STRONG INITIAL COVERAGE` | Existing Amazon evidence is supplemented by Social product forms, claims, and comparisons. |
| Social content | `STRONG INITIAL COVERAGE` | TT-17, IG-12, and YT-10 provide product-seeded content across short and long forms. |
| User feedback | `PARTIAL COVERAGE` | Instagram provides public bodies, but they are mostly CTA-shaped; TikTok and YouTube bodies require P1. |

Social P0 materially fills signal 3. It partially fills signal 4, rather than fully closing it.

## 18. Limitations and Unknowns

### Observed limitations

- IG-12 is Google-indexed Reels evidence, not complete Instagram-native search.
- All content search evidence is first-page or initial-result only.
- Instagram embedded comments are not verified-purchaser reviews and are strongly shaped by caption CTAs.
- TikTok and YouTube Search provide comment counts or no comment field, not comment bodies.
- YouTube Search provides no full description; Shorts also lack channel and publish-time fields.
- Search/public interaction metrics are not conversion, market size, or causal evidence.
- Relevance is a human-readable judgment from available P0 text, not automated semantic classification.

### Not yet tested

- Dedicated comments for selected Steam Cleaner TikToks, Instagram reels, or YouTube videos.
- Transcripts for selected Steam Cleaner content.
- Detail responses and caption-track availability for selected YouTube videos.
- Second-page incremental relevance and scene yield.
- Cross-platform duplicate creators or duplicated content.

## 19. Conclusion

1. TT-15 adds three TikTok-only exact expressions: `steam cleaners for everything`, `steam cleaner for house floors`, and `steam cleaner machine`.
2. TT-17 first-page relevance is high for this sample: 26 direct, 3 adjacent, 0 noise, and 1 uncertain out of 30.
3. IG-12 first-page relevance is 10 direct out of 10, within the Google-indexed boundary.
4. The 137 embedded comments provide initial Consumer Voice around links, ordering, brand questions, need statements, and limited positive reaction, but little usage experience or objection detail.
5. YouTube Videos provide long-form tutorial, review, comparison, and critical-evaluation candidates; Shorts provide concise product, surface, price, and use-case hooks.
6. TikTok and YouTube jointly expose the broadest scene variety in this P0 evidence; the platforms contribute different short-form and long-form views.
7. Instagram currently has the richest Social P0 Consumer Voice because it alone contains comment bodies, although information density is limited.
8. YouTube needs P1 transcript work most for long-form depth, conditional on caption-track confirmation; TikTok also benefits from transcript evidence because captions do not capture demonstrations.
9. The first page is sufficient to decide P1 candidates on all three platforms.
10. The next action is `HUMAN SELECTION` from the documented candidate lists, not page 2, Cleaning, NLP, or automatic P1 execution.
