# Google Raw Response Analysis V0.1

**Status:** FACTUAL RAW RESPONSE ANALYSIS  
**Analysis date:** 2026-08-23  
**Query:** `Steam Cleaner`  
**Scope:** Five Google responses: Search, Autocomplete, Trends Related Queries, Trends Interest Over Time, and Trends Trending Now

本报告只记录五份现有 Google Raw Response 中可直接观察到的事实，并在明确标注处进行有限的人工可读分类和初始信息密度判断。本报告不执行 Cleaning、NLP、Semantic Merge、Keyword Ranking、跨平台比较或未经声明的推断。Provider metadata 中的敏感 URL 和 API key 不写入报告。

## 1. Source Inventory

### 1.1 Google Search

| Item | Observed value |
| --- | --- |
| Raw file | `data/raw/google/search/steam_cleaner.json` |
| File size | 262,142 bytes |
| Provider status | `Success` |
| Response ID | `6a8a6320eb55a39b6334c89a` |
| `created_at` | `2026-08-23 03:04:00 UTC` |
| `processed_at` | `2026-08-23 03:04:00 UTC` |
| `total_time_taken` | 3.13 seconds |
| `search_parameters` | `engine=google`, `q=Steam Cleaner`, `google_domain=google.com`, `hl=en`, `gl=us`, `device=desktop` |

Top-level fields, in stored order:

```text
search_metadata
search_parameters
search_information
shopping_results
immersive_products
short_videos
related_questions
organic_results
perspectives
related_searches
refine_this_search
pagination
serpapi_pagination
```

### 1.2 Google Autocomplete

| Item | Observed value |
| --- | --- |
| Raw file | `data/raw/google/autocomplete/steam_cleaner.json` |
| File size | 4,386 bytes |
| Provider status | `Success` |
| Response ID | `6a8a63251248153cc74ac394` |
| `created_at` | `2026-08-23 03:04:05 UTC` |
| `processed_at` | `2026-08-23 03:04:05 UTC` |
| `total_time_taken` | 0.59 seconds |
| `search_parameters` | `engine=google_autocomplete`, `q=Steam Cleaner`, `gl=us`, `hl=en` |

Top-level fields, in stored order:

```text
search_metadata
search_parameters
search_information
suggestions
verbatim_relevance
```

## 2. Google Search Response Analysis

Raw JSON 的全部顶层 section 如下：

| Field | Data type | Item count / key count |
| --- | --- | ---: |
| `search_metadata` | dict | 10 keys |
| `search_parameters` | dict | 6 keys |
| `search_information` | dict | 4 keys |
| `shopping_results` | list | 33 items |
| `immersive_products` | list | 60 items |
| `short_videos` | list | 10 items |
| `related_questions` | list | 4 items |
| `organic_results` | list | 8 items |
| `perspectives` | list | 12 items |
| `related_searches` | list | 8 items |
| `refine_this_search` | list | 26 items |
| `pagination` | dict | 3 keys |
| `serpapi_pagination` | dict | 4 keys |

这些 section 名称、类型和规模均来自保存后的 Raw JSON。本响应没有顶层 `people_also_ask` 字段。

## 3. Search Information & Pagination

### 3.1 `search_information`

```yaml
query_displayed: Steam Cleaner
total_results: 253
time_taken_displayed: 0.45
organic_results_state: Results for exact spelling
```

`total_results=253` 是响应中的结果总数显示值。Raw JSON 没有把它标记为 Search Volume，因此本报告不将其解释为搜索量。

### 3.2 `pagination`

`pagination` 是包含 3 个一级 key 的 dict：`current`、`next`、`other_pages`。

```yaml
current: 1
next: PRESENT
next_start_offset: 10
other_pages:
  page_2_start: 10
  page_3_start: 20
  page_4_start: 30
  page_5_start: 40
```

### 3.3 `serpapi_pagination`

`serpapi_pagination` 是包含 4 个一级 key 的 dict：`current`、`next_link`、`next`、`other_pages`。

```yaml
current: 1
next_link: PRESENT
next: PRESENT
next_start_offset: 10
other_pages:
  page_2_start: 10
  page_3_start: 20
  page_4_start: 30
  page_5_start: 40
```

当前只保存了 `start=0` 对应的第一页响应；后续 offset 仅存在于导航结构中，未被请求。

## 4. Organic Results

### 4.1 Count, schema, and coverage

`organic_results` 包含 8 个 item。实际出现的 item 字段共 19 个：

```text
about_page_link
about_page_serpapi_link
about_this_result
date
displayed_link
duration
favicon
key_moments
link
position
read_more_link
redirect_link
rich_snippet
snippet
snippet_highlighted_words
source
thumbnail
title
video_link
```

| Field | Covered | Missing |
| --- | ---: | ---: |
| `position` | 8 | 0 |
| `title` | 8 | 0 |
| `link` | 8 | 0 |
| `displayed_link` | 8 | 0 |
| `source` | 8 | 0 |
| `snippet` | 8 | 0 |
| `about_page_link` | 8 | 0 |
| `about_page_serpapi_link` | 8 | 0 |
| `about_this_result` | 8 | 0 |
| `favicon` | 8 | 0 |
| `redirect_link` | 6 | 2 |
| `snippet_highlighted_words` | 6 | 2 |
| `rich_snippet` | 3 | 5 |
| `date` | 2 | 6 |
| `duration` | 2 | 6 |
| `read_more_link` | 2 | 6 |
| `thumbnail` | 2 | 6 |
| `key_moments` | 1 | 7 |
| `video_link` | 1 | 7 |

### 4.2 Stored results and simple source-type observation

| Position | Source | Title | Observed source type |
| ---: | --- | --- | --- |
| 1 | Dupray | `Shop the Best Steam Cleaners by ...` | 品牌官网 |
| 2 | Amazon.com | `Steam Cleaner` | Amazon / 电商 |
| 3 | The Spruce | `The 8 Best Steam Cleaners The Spruce Has Tested` | 评测文章 |
| 4 | BISSELL | `Steam Mops & Steam Cleaners` | 品牌官网 |
| 5 | Facebook / Clean That Up | `This Steam Cleaner is One of My Favorite Cleaning Tools of ...` | 社交内容 |
| 6 | Consumer Reports | `4 Best Handheld Steam Cleaners of 2026 From Our ...` | 评测文章 |
| 7 | The Home Depot | `Steam Cleaners` | 零售商 |
| 8 | YouTube / Clean That Up | `The Best Way to Clean Your Home with a Steam Cleaner` | YouTube 内容 |

以上分类是对域名、`source` 和标题的人工可读描述，不是分类算法。所有 8 条结果都包含标题、来源、链接和 snippet；本报告未抓取任何网页正文。

## 5. Search-demand-related Sections

### 5.1 `related_searches`

- Count: 8
- Item schema: `block_position`, `link`, `query`, `serpapi_link`
- Coverage: 4 个字段均为 8/8
- 主要文本字段: `query`

Provider 原始顺序：

1. `Steam Cleaner heavy Duty`
2. `Steam cleaner for cars`
3. `Steam cleaner carpet`
4. `Steam Cleaner vacuum`
5. `High Pressure Steam Cleaner for home`
6. `Steam Cleaner Amazon`
7. `Steam cleaner Bissell`
8. `Steam cleaner reddit`

### 5.2 `related_questions`

- Count: 4
- Item schema: `next_page_token`, `page_token`, `question`, `serpapi_ai_overview_link`, `serpapi_link`, `type`
- Coverage: 6 个字段均为 4/4
- 主要文本字段: `question`
- 所有 4 个 item 的 `type` 均为 `ai_overview`

Provider 原始顺序：

1. `Is steam cleaning really worth it?`
2. `What should you not clean with steam cleaner?`
3. `What's a steam cleaner good for?`
4. `Can I use a steam cleaner to clean my couch?`

本响应没有 `people_also_ask` 字段；实际字段名是 `related_questions`。本报告只记录 `related_questions` 的结构和问题文本，不宣称它等同于 `people_also_ask`。

### 5.3 `refine_this_search`

- Count: 26
- Item schema: `link`, `query`, `serpapi_link`
- Coverage: 3 个字段均为 26/26
- 主要文本字段: `query`

Provider 原始顺序：

```text
1. Handheld
2. Carpet Cleaners
3. Nearby
4. Upholstery
5. Tile
6. On sale
7. Get it today
8. Steam Mops
9. Canister
10. Reviews
11. Rent
12. Floor
13. Vacuums
14. Under $60
15. Couch
16. Commercial
17. Hardwood
18. Buy
19. Vacuums & Floor Care
20. Price
21. Black
22. Mattress
23. New
24. Used
25. For Sale
26. Small
```

## 6. Commercial / Product Sections

### 6.1 `shopping_results`

`shopping_results` 包含 33 个商品 item。实际 schema 和覆盖如下：

| Field | Covered | Missing |
| --- | ---: | ---: |
| `block_position` | 33 | 0 |
| `position` | 33 | 0 |
| `title` | 33 | 0 |
| `price` | 33 | 0 |
| `extracted_price` | 33 | 0 |
| `source` | 33 | 0 |
| `link` | 33 | 0 |
| `thumbnail` | 33 | 0 |
| `rating` | 15 | 18 |
| `reviews` | 15 | 18 |
| `reviews_original` | 15 | 18 |
| `shipping` | 10 | 23 |
| `extensions` | 7 | 26 |
| `old_price` | 7 | 26 |
| `extracted_old_price` | 7 | 26 |

在该 section 中，商品标题、当前价格、来源商家、链接和缩略图覆盖 33/33；rating/reviews 仅覆盖 15/33；shipping 覆盖 10/33；促销等附加文本位于 `extensions`，覆盖 7/33。没有观察到名为 `delivery`、`tag` 或 `badge` 的 item 字段。

代表性 item 显示来源包括 Walmart、Temu、Vepine、Dupray 和 Home Nordics，标题中直接包含功率、形态、压力、附件以及厨房、家具、浴室、汽车等商品表达。这是字段内容观察，不是竞争分析。

### 6.2 `immersive_products`

`immersive_products` 包含 60 个商品 item。

| Field | Covered | Missing |
| --- | ---: | ---: |
| `category` | 60 | 0 |
| `title` | 60 | 0 |
| `price` | 60 | 0 |
| `extracted_price` | 60 | 0 |
| `source` | 60 | 0 |
| `source_logo` | 60 | 0 |
| `thumbnail` | 60 | 0 |
| `immersive_product_page_token` | 60 | 0 |
| `serpapi_link` | 60 | 0 |
| `rating` | 53 | 7 |
| `reviews` | 53 | 7 |
| `location` | 48 | 12 |
| `delivery` | 25 | 35 |
| `original_price` | 23 | 37 |
| `extracted_original_price` | 23 | 37 |
| `extensions` | 21 | 39 |

该 section 的商品标题、价格、来源、类别、缩略图和 Provider 产品页 token 覆盖 60/60；rating/reviews 覆盖 53/60。它没有直接名为 `link` 的字段，而是包含 `serpapi_link` 与 `immersive_product_page_token`。代表性标题包含产品形态、功率、水箱、加热时间、附件数量等市场表达，来源包括 Home Depot、Walmart、Harbor Freight Tools 和 Target。

两类商品 section 合计提供 93 个 item，但本报告不判断二者之间是否有重复商品，也不将 item 数量解释为独立商品数或市场规模。

## 7. Content / Social-like Sections

### 7.1 `short_videos`

- Count: 10
- Item schema: `clip`, `duration`, `extensions`, `link`, `position`, `profile_name`, `source`, `source_logo`, `thumbnail`, `title`
- 10/10 覆盖: `duration`, `extensions`, `link`, `position`, `profile_name`, `source`, `source_logo`, `thumbnail`, `title`
- `clip`: 1/10
- Source distribution: Facebook 8、Instagram 1、YouTube 1
- 未观察到独立的 `text`、`snippet`、`date` 或 `author` 字段；作者/账号信息实际字段为 `profile_name`

标题中包含可读的场景或表达，例如 `Why You Should Try STEAM on Upholstery`、`Clean Your Kitchen with Steam!` 和 `4 ways I use the steam cleaner...`。因此该 section 确实包含可能用于社交内容信号的文本，但当前文本主要是标题，不是视频正文、评论或转录。

### 7.2 `perspectives`

- Count: 12
- Item schema: `author`, `date`, `duration`, `extensions`, `link`, `source`, `thumbnails`, `title`, `video`
- 12/12 覆盖: `author`, `date`, `link`, `source`, `title`
- `thumbnails`: 11/12
- `extensions`: 8/12
- `duration`: 6/12
- `video`: 2/12
- 未观察到独立的 `text` 或 `snippet` 字段

该 section 混合了 Consumer Reports、Good Housekeeping、Southern Living、New York Magazine 等编辑内容，以及 Instagram、Facebook、Reddit、YouTube 等社交或视频来源。部分 `title` 是长自然语言内容，例如购买疑问、使用场景和使用体验描述。因此它包含潜在的社交内容/用户讨论文本信号，但只是结果卡片标题及 metadata，不是完整帖子正文或评论。

## 8. Google Autocomplete Analysis

### 8.1 Response structure

Top-level fields:

```text
search_metadata
search_parameters
search_information
suggestions
verbatim_relevance
```

`search_parameters`:

```yaml
engine: google_autocomplete
q: Steam Cleaner
gl: us
hl: en
```

`search_information` 是一个包含 1 个 key 的 dict：

```yaml
autocomplete_results_state: Showing completion results.
```

### 8.2 Suggestions

- Count: 15
- Item schema: `relevance`, `serpapi_link`, `type`, `value`
- Coverage: 4 个字段均为 15/15
- 所有 `type` 均为 `QUERY`

| Order | Relevance | Type | Value |
| ---: | ---: | --- | --- |
| 1 | 700 | `QUERY` | `steam cleaner rental` |
| 2 | 601 | `QUERY` | `steam cleaner handheld` |
| 3 | 600 | `QUERY` | `steam cleaner for cars` |
| 4 | 561 | `QUERY` | `steam cleaner for carpet` |
| 5 | 560 | `QUERY` | `steam cleaner for couch` |
| 6 | 559 | `QUERY` | `steam cleaner near me` |
| 7 | 558 | `QUERY` | `steam cleaner for home` |
| 8 | 557 | `QUERY` | `steam cleaner rental near me` |
| 9 | 556 | `QUERY` | `steam cleaner walmart` |
| 10 | 555 | `QUERY` | `steam cleaner nearby` |
| 11 | 554 | `QUERY` | `steam cleaner for kitchen` |
| 12 | 553 | `QUERY` | `steam cleaner for walls` |
| 13 | 552 | `QUERY` | `steam cleaner for bed bugs` |
| 14 | 551 | `QUERY` | `steam cleaner vacuum` |
| 15 | 550 | `QUERY` | `steam cleaner for furniture` |

`verbatim_relevance` 的实际类型为 integer，值为 `1300`。本报告不猜测该值的业务含义或权重语义。

## 9. Search vs Autocomplete String Comparison

比较规则仅为 `lowercase + trim` 后的 exact equality。不做 stemming、单复数处理、词序处理或语义归并。

### 9.1 Exact overlap

```text
steam cleaner for cars
steam cleaner vacuum
```

### 9.2 Only in Autocomplete

```text
steam cleaner rental
steam cleaner handheld
steam cleaner for carpet
steam cleaner for couch
steam cleaner near me
steam cleaner for home
steam cleaner rental near me
steam cleaner walmart
steam cleaner nearby
steam cleaner for kitchen
steam cleaner for walls
steam cleaner for bed bugs
steam cleaner for furniture
```

### 9.3 Only in Related Searches

```text
Steam Cleaner heavy Duty
Steam cleaner carpet
High Pressure Steam Cleaner for home
Steam Cleaner Amazon
Steam cleaner Bissell
Steam cleaner reddit
```

`steam cleaner for carpet` 与 `Steam cleaner carpet` 在视觉上相似，但字符串不完全相同，因此仍分别保留。`steam cleaner for home` 与 `High Pressure Steam Cleaner for home` 同样不构成 exact overlap。

> **Assessment chronology note:** Sections 10–14 preserve the assessment made after the initial Google Search + Autocomplete reconnaissance. Google Trends runtime evidence was added later in Sections 15–17. For the current Google evidence state, Sections 18–19 supersede earlier Trends-related gaps, open questions, and conclusions in Sections 10–14.

## 10. Fit Against Four-signal Business Framework

| Signal | Status | Evidence in the two Raw responses |
| --- | --- | --- |
| ① 搜索需求信号 | PARTIALLY SUPPORTED | 15 条 Autocomplete suggestions、8 条 `related_searches`、4 条 `related_questions` 和 26 条 `refine_this_search` 提供搜索表达、问题和修饰词。响应不包含被标记为 Search Volume、Trends 或 Rising Queries 的数据。 |
| ② 商品市场信号 | PARTIALLY SUPPORTED | `shopping_results` 有 33 条商品卡片，`immersive_products` 有 60 条，提供标题、价格、来源及部分 rating/reviews、配送和促销字段；organic results 也包含品牌、电商和零售来源。当前只有一个 query 的第一页响应，93 个 item 未做重复检查。 |
| ③ 社交内容信号 | PARTIALLY SUPPORTED | `short_videos` 有 10 条，`perspectives` 有 12 条，来源包含 Facebook、Instagram、Reddit、YouTube 及编辑媒体，标题中存在使用场景、疑问和体验型自然语言。当前没有正文、转录或评论。 |
| ④ 用户反馈信号 | NOT OBSERVED | 商品 section 含 rating/review count，部分 perspectives 标题具有讨论或评测形态，但两份响应没有提供明确的 individual review body 或评论列表。数值 rating/review count 不等同于用户反馈正文。 |

上述状态只描述当前两份 Google Raw Response 的证据范围，不改变项目整体业务架构。

## 11. Observed Gaps

### 11.1 OBSERVED GAP

- 两份响应没有任何字段被 Provider 标记为真实 Search Volume。`total_results=253` 不能据此解释成搜索量。
- 当前证据没有 Google Trends 或 Related/Rising Queries 数据。
- 只保存了 Search 第一页；虽然存在 `start=10/20/30/40` 的后续导航信息，但没有后续页响应。
- `people_also_ask` 字段没有出现；实际出现的是具有独立 schema 的 `related_questions`。
- 商品 section 只有部分 item 包含 rating/reviews，且没有 individual review body 或评论列表。
- `short_videos` 和 `perspectives` 提供标题及 metadata，但不提供完整帖子正文、视频转录或评论。
- `shopping_results` 与 `immersive_products` 是否含重复商品尚未检查，因此 93 个 item 不能视为 93 个独立商品。

### 11.2 NOT YET TESTED

- `start=10` 或更后页面是否改变 section、来源或表达覆盖。
- `shopping_results`、`immersive_products`、`short_videos`、`perspectives` 等 section 是否随 query、时间或其他参数条件出现。
- `gl=us`、`hl=en` 且无 city-level `location` 的单次响应是否能够代表 US-wide demand。
- `related_questions` 的 page token 是否能扩展问题集合；本轮没有使用 token。
- Autocomplete `relevance` 和顶层 `verbatim_relevance` 是否具有可用于业务排序的稳定语义。
- Google Trends / Rising Queries 应由何种已确认数据源提供。
- 后续页面或其他 Google response 是否能提供用户评论正文。

## 12. Initial Information-density Assessment

这是第一轮 reconnaissance judgment，不是最终数据源选择。

### 12.1 HIGH INFORMATION DENSITY

| Section | Basis |
| --- | --- |
| `suggestions` | 15 条直接搜索表达，均含 `value`、`type` 和 `relevance`。 |
| `related_searches` | 8 条完整 query，直接提供搜索表达候选。 |
| `refine_this_search` | 26 条简洁修饰表达，覆盖形态、表面、购买意图、价格和状态等文本。 |
| `shopping_results` | 33 条商品自然语言标题，且标题、价格、来源均全覆盖。 |
| `immersive_products` | 60 条商品标题和价格，53 条带 rating/reviews，并含来源、类别和部分配送/促销信息。 |
| `organic_results` | 8 条均有标题、source、displayed link 和 snippet，来源类型跨品牌、电商、评测、社交、视频和零售。 |

### 12.2 MEDIUM INFORMATION DENSITY

| Section | Basis |
| --- | --- |
| `related_questions` | 4 条自然语言问题直接反映疑问形态，但样本量小，且当前类型为 `ai_overview`。 |
| `short_videos` | 10 条标题提供使用场景和社交来源，但无正文、转录或评论。 |
| `perspectives` | 12 条标题、作者、日期和来源，部分标题文本丰富，但混合编辑与社交内容且无完整正文。 |
| `search_information` | 提供 query、结果显示数和状态，但不提供需求表达集合或 Search Volume。 |

### 12.3 LOW / UNCLEAR INFORMATION DENSITY

| Section | Basis |
| --- | --- |
| `pagination` / `serpapi_pagination` | 对采集导航有用，但本身主要是页码和链接 metadata，不直接提供需求、商品或内容表达。 |
| `search_metadata` / `search_parameters` | 对来源追溯与复现有用，但主要是执行 metadata。 |
| `verbatim_relevance` | 当前只有 integer `1300`，其业务语义未经验证。 |

## 13. Open Questions

- `related_questions` 是否值得进入后续候选词来源？
- `refine_this_search` 对当前业务的实际价值是什么？
- `shopping_results` / `immersive_products` 与 Amazon 商品市场信号有多少重复？
- `short_videos` / `perspectives` 是否值得作为社交内容补充？
- 是否仍必须寻找 Google Trends / Rising Queries 数据源？
- Google Search 是否需要采集 `start=10` 的第二页？
- Autocomplete `relevance` 和 `verbatim_relevance` 是否具有可用且稳定的排序语义？
- `related_questions` 的 token 是否值得单独验证？
- 当前缺少用户反馈正文，是否需要另行寻找已确认的数据来源？

本报告不替用户回答这些问题。

## 14. Conclusion

1. G01 实际提供了 organic results、shopping results、immersive products、short videos、related questions、perspectives、related searches、refine-this-search 以及两套 pagination 结构。
2. G02 实际提供 15 条带 `relevance`、`type` 和 `value` 的 suggestions，并提供 integer 类型的 `verbatim_relevance=1300`。
3. 当前 Google 数据对搜索需求、商品市场和社交内容三类信号形成部分支持；未观察到用户评论正文，因此用户反馈信号未被当前证据支持。
4. 最值得关注的新增能力是单个 Search response 同时暴露 93 条商品卡片、22 条 short-video/perspective 内容卡片，以及 38 条 related/refine/question 表达项。
5. 当前明显缺口是真实 Search Volume、Trends/Rising 数据、后续页事实、用户评论正文，以及 section 稳定性与商品重复情况。
6. 下一轮需要决定是否验证第二页、questions token、Autocomplete relevance、Google Trends 数据源，以及商品和社交 section 的后续价值。

## 15. Google Trends - Related Queries

### 15.1 Source and request

| Item | Observed value |
| --- | --- |
| Source file | `data/raw/google/trends/steam_cleaner_related_queries_12m.json` |
| File size | 16,143 bytes |
| HTTP status | `200` |
| Provider status | `Success` |
| Parameters | `engine=google_trends`, `q=Steam Cleaner`, `geo=US`, `hl=en`, `date=today 12-m`, `tz=420`, `data_type=RELATED_QUERIES` |

Top-level fields and types:

| Field | Type | Size |
| --- | --- | ---: |
| `search_metadata` | dict | 10 keys |
| `search_parameters` | dict | 7 keys |
| `related_queries` | dict | 2 keys |

The actual Related Queries response field is `related_queries`. It contains two observed groups in stored order: `rising` and `top`.

### 15.2 Actual group and item schema

| Group path | Type | Item count | Item schema |
| --- | --- | ---: | --- |
| `related_queries.rising` | list | 15 | `query`, `value`, `extracted_value`, `link`, `serpapi_link` |
| `related_queries.top` | list | 25 | `query`, `value`, `extracted_value`, `link`, `serpapi_link` |

All five fields cover every item in both groups. No `Breakout` value occurs in this response.

### 15.3 Rising group in Provider order

| Order | Query | Stored `value` | `extracted_value` |
| ---: | --- | ---: | ---: |
| 1 | `mini steam cleaner` | `+450%` | 450 |
| 2 | `portable steam cleaner` | `+190%` | 190 |
| 3 | `dry steam cleaner` | `+150%` | 150 |
| 4 | `steam cleaner for home` | `+140%` | 140 |
| 5 | `dupray neat steam cleaner` | `+100%` | 100 |
| 6 | `dupray neat` | `+100%` | 100 |
| 7 | `neat steam cleaner` | `+90%` | 90 |
| 8 | `steam cleaner for car` | `+80%` | 80 |
| 9 | `steam cleaner machine` | `+70%` | 70 |
| 10 | `steam machine` | `+70%` | 70 |
| 11 | `steam cleaner handheld` | `+60%` | 60 |
| 12 | `shark` | `+50%` | 50 |
| 13 | `home steam cleaner` | `+50%` | 50 |
| 14 | `vacuum steam cleaner` | `+50%` | 50 |
| 15 | `steam vacuum` | `+40%` | 40 |

### 15.4 Top group in Provider order

| Order | Query | Stored `value` | `extracted_value` |
| ---: | --- | ---: | ---: |
| 1 | `best steam cleaner` | `100` | 100 |
| 2 | `carpet steam cleaner` | `88` | 88 |
| 3 | `steam cleaner handheld` | `87` | 87 |
| 4 | `carpet cleaner` | `86` | 86 |
| 5 | `home steam cleaner` | `61` | 61 |
| 6 | `bissell` | `55` | 55 |
| 7 | `vacuum steam cleaner` | `55` | 55 |
| 8 | `steam vacuum` | `54` | 54 |
| 9 | `bissell steam cleaner` | `53` | 53 |
| 10 | `vacuum cleaner` | `53` | 53 |
| 11 | `steam floor cleaner` | `51` | 51 |
| 12 | `steam cleaner mop` | `49` | 49 |
| 13 | `portable steam cleaner` | `48` | 48 |
| 14 | `steam mop` | `48` | 48 |
| 15 | `car steam cleaner` | `45` | 45 |
| 16 | `dupray` | `42` | 42 |
| 17 | `steamer` | `41` | 41 |
| 18 | `dupray steam cleaner` | `41` | 41 |
| 19 | `steam cleaner for home` | `37` | 37 |
| 20 | `steam cleaner machine` | `34` | 34 |
| 21 | `steam machine` | `34` | 34 |
| 22 | `shark` | `33` | 33 |
| 23 | `steam cleaner shark` | `31` | 31 |
| 24 | `steam cleaner rental` | `29` | 29 |
| 25 | `steam cleaner for carpet` | `28` | 28 |

### 15.5 Factual interpretation boundary

This response confirms that `RELATED_QUERIES` can return actual `rising` and `top` groups for `Steam Cleaner` under the specified US, English, and 12-month parameters. The `rising.value` strings are percentage-formatted in this response, while `top.value` strings are unadorned numeric text. Neither group is treated as absolute search volume, monthly searches, or query-count data.

## 16. Google Trends - Interest Over Time

### 16.1 Source and request

| Item | Observed value |
| --- | --- |
| Source file | `data/raw/google/trends/steam_cleaner_timeseries_12m.json` |
| File size | 14,625 bytes |
| HTTP status | `200` |
| Provider status | `Success` |
| Parameters | `engine=google_trends`, `q=Steam Cleaner`, `geo=US`, `hl=en`, `date=today 12-m`, `tz=420`, `data_type=TIMESERIES` |

Top-level fields are `search_metadata`, `search_parameters`, and `interest_over_time`. The actual structure is:

```text
interest_over_time                     dict, 1 key
└── timeline_data                      list, 54 points
    ├── date                           string, 54/54
    ├── timestamp                      string, 54/54
    ├── partial_data                   boolean, 1/54
    └── values                         list, 54/54
        └── item fields                query, value, extracted_value
```

### 16.2 Observed time and value range

| Metric | Observed value |
| --- | --- |
| Point count | 54 |
| First date | `Aug 17–23, 2025` |
| First timestamp | `1755388800` |
| First value | `47` |
| Last date | `Aug 23–29, 2026` |
| Last timestamp | `1787443200` |
| Last value | `37` |
| Minimum `extracted_value` | 37 |
| Maximum `extracted_value` | 100 |
| Numeric values observed | 54 |

Each point contains a `values` list. For this single-query request, each observed value item contains:

```yaml
query: Steam Cleaner
value: numeric text
extracted_value: integer
```

Only the final timeline point contains `partial_data`, with the value `true`. No other partial/isPartial-style key occurs in `interest_over_time`.

**Boundary:** Google Trends interest values are not treated as absolute Search Volume, monthly searches, or number of searches. The response provides a bounded time series whose observed numeric range is 37–100; this report does not reinterpret that scale beyond relative trend evidence.

## 17. Google Trends - Trending Now

### 17.1 Source and request

| Item | Observed value |
| --- | --- |
| Source file | `data/raw/google/trending_now/us_24h.json` |
| File size | 534,951 bytes |
| HTTP status | `200` |
| Provider status | `Success` |
| Parameters | `engine=google_trends_trending_now`, `geo=US`, `hl=en`, `hours=24` |

Top-level fields are `search_metadata`, `search_parameters`, and `trending_searches`. `trending_searches` is a list with 640 items.

### 17.2 Actual item schema and coverage

| Field | Covered | Missing | Observed type/content role |
| --- | ---: | ---: | --- |
| `query` | 640 | 0 | Trend text |
| `start_timestamp` | 640 | 0 | Integer epoch timestamp |
| `active` | 640 | 0 | Boolean active marker |
| `search_volume` | 640 | 0 | Numeric field explicitly named by Provider |
| `increase_percentage` | 640 | 0 | Numeric increase field |
| `categories` | 640 | 0 | List of category objects containing `id` and `name` |
| `news_page_token` | 640 | 0 | Navigation token |
| `serpapi_google_trends_link` | 640 | 0 | Provider link |
| `serpapi_news_link` | 640 | 0 | Provider link |
| `end_timestamp` | 536 | 104 | Integer epoch timestamp where present |
| `trend_breakdown` | 193 | 447 | List of related/breakdown query strings where present |

No explicit field containing `rank` appears in the item schema. The order below is the Provider array order and is not labeled Google official rank.

### 17.3 First 20 items in Provider order

| Array order | Query | Search volume | Increase % | Category | Active | Start timestamp |
| ---: | --- | ---: | ---: | --- | --- | ---: |
| 1 | `fever vs liberty` | 200000 | 1000 | Sports | true | 1787436000 |
| 2 | `espanyol vs real madrid` | 200000 | 1000 | Sports | true | 1787422800 |
| 3 | `guadalajara - tijuana` | 200000 | 1000 | Sports | true | 1787437200 |
| 4 | `fromm and oma's pride recalls` | 50000 | 1000 | Hobbies and Leisure; Pets and Animals | true | 1787438400 |
| 5 | `cruz azul - atlas` | 50000 | 1000 | Sports | true | 1787451000 |
| 6 | `teofimo vs rolly` | 100000 | 900 | Sports | true | 1787418000 |
| 7 | `rcd espanyol - real madrid` | 200000 | 1000 | Sports | true | 1787424000 |
| 8 | `ed markey seth moulton primary` | 100000 | 1000 | Politics | true | 1787414400 |
| 9 | `hawk fire` | 50000 | 800 | Other | true | 1787425800 |
| 10 | `save america` | 20000 | 1000 | Politics; Law and Government | true | 1787416800 |
| 11 | `buckcherry` | 50000 | 1000 | Other | true | 1787416200 |
| 12 | `cowboys vs cardinals` | 200000 | 800 | Sports | true | 1787419200 |
| 13 | `bigx arrested` | 50000 | 1000 | Entertainment | true | 1787412600 |
| 14 | `jake lang` | 50000 | 1000 | Other | true | 1787424600 |
| 15 | `ed oliver son` | 100000 | 1000 | Sports | true | 1787413200 |
| 16 | `dream vs mercury` | 20000 | 1000 | Sports | true | 1787447400 |
| 17 | `larry wheels vs vitaly` | 50000 | 300 | Sports | true | 1787410200 |
| 18 | `american airlines flight smoke dallas` | 20000 | 800 | Other | true | 1787434800 |
| 19 | `toronto vs inter miami` | 50000 | 1000 | Sports | true | 1787438400 |
| 20 | `extreme heat watch` | 20000 | 900 | Climate | true | 1787430600 |

`search_volume`, `increase_percentage`, `categories`, `start_timestamp`, `active`, optional `end_timestamp`, and optional `trend_breakdown` are therefore directly observed fields. `trend_breakdown` contains related query strings where present. Trending Now is broad US trend discovery for the past 24 hours; it has no `q` request parameter and is not a `Steam Cleaner` related-query response.

## 18. Updated Google Evidence Assessment

### 18.1 Four-signal business framework

| Signal | Updated status | Current G01-G04 evidence |
| --- | --- | --- |
| ① 搜索需求信号 | SUPPORTED | G01/G02 provide expression candidates; G03 adds 25 Top related queries, 15 Rising related queries, and 54 relative-interest time points; G04 adds broad current trend discovery. Boundaries remain around absolute candidate-keyword volume. |
| ② 商品市场信号 | PARTIALLY SUPPORTED | G01 provides 33 shopping and 60 immersive-product items with product titles, prices, sources, and partial rating/review coverage. G03/G04 do not add product-listing evidence. |
| ③ 社交内容信号 | PARTIALLY SUPPORTED | G01 provides 10 short-video and 12 perspective cards with source/title metadata but not full bodies, transcripts, or comments. G03/G04 do not add social-content bodies. |
| ④ 用户反馈信号 | NOT OBSERVED | The current Google responses still contain no explicit individual review-body collection. Product rating/review counts and Trends values are not user-feedback text. |

### 18.2 Search Demand Strength / Trend Evidence

This is an evidence dimension, not a fifth source category.

| Evidence dimension | Status | Raw evidence and boundary |
| --- | --- | --- |
| Expression discovery | SUPPORTED | G02 has 15 suggestions; G01 has 8 related searches, 4 related questions, and 26 refine expressions. |
| Related demand | SUPPORTED | G03 `related_queries.top` has 25 items and `.rising` has 15 items for `Steam Cleaner`. |
| Relative trend | SUPPORTED | G03 `interest_over_time.timeline_data` has 54 points with observed values 37–100 and one partial final point. |
| Rising demand | SUPPORTED | G03 exposes an actual `rising` group with percentage-formatted values for 15 related queries. |
| Broad trending discovery | SUPPORTED | G04 exposes 640 US/24h `trending_searches`, including query, volume, increase, category, time, and active fields. |
| Absolute search volume | PARTIALLY SUPPORTED | G04 has an explicit `search_volume` field for broad Trending Now items. No current response provides absolute search volume for `Steam Cleaner` or its product-seeded candidate queries. G03 values are not absolute volume. |

No composite score is assigned.

## 19. Updated Open Questions and Conclusion

### 19.1 Answers established by runtime evidence

1. **Does `RELATED_QUERIES` add related/rising demand evidence?** Yes for this request. It returned 25 `top` and 15 `rising` query items tied to `Steam Cleaner` under US, English, and 12-month parameters.
2. **Do Top and Rising actually exist?** Yes. The actual paths are `related_queries.top` and `related_queries.rising`.
3. **Can TIMESERIES provide meaningful trend-strength evidence?** It provides relative temporal evidence: 54 dated points with values ranging from 37 to 100 and a partial final point. It does not provide absolute search counts.
4. **What is Trending Now's value to the Product -> Demand workflow?** It supports broad US current-trend discovery and includes explicit volume/time/category fields, but it is not product-seeded and does not answer `Steam Cleaner` related demand directly. Its direct workflow value remains narrower and requires a later product-relevance decision.
5. **Is absolute Search Volume still missing?** It remains missing for `Steam Cleaner` and its candidate keywords. G04's `search_volume` belongs to broad Trending Now items; G03 Top/Rising/TIMESERIES values are not treated as absolute query volume.
6. **Is the first Google reconnaissance sufficient to consider the next evidence source?** G01-G04 now establish the real structures for Search, Autocomplete, Related Queries, Interest Over Time, and Trending Now. This is sufficient to close the first Google reconnaissance and place TikTok / Scrape Creators evidence reuse at the next decision gate. No TikTok or Scrape Creators work is performed here.

### 19.2 Remaining open questions

- Is G04 broad trend discovery sufficiently connected to product-seeded demand to retain in this experiment?
- Does a different Google data source provide absolute search volume for candidate keywords?
- Should G03 Top and Rising values be sampled across more candidate products before judging stability?
- Is the final partial TIMESERIES point acceptable evidence or should it be excluded in later analysis?
- Should TikTok / Scrape Creators evidence reuse begin after this Google reconnaissance review?

### 19.3 Updated conclusion

1. G03 materially expands Google evidence by confirming both related-demand groups and a dated relative-interest series for `Steam Cleaner`.
2. The real `RELATED_QUERIES` schema contains `rising` and `top`; the real TIMESERIES schema contains 54 `timeline_data` points and one partial marker.
3. G04 confirms a broad, high-volume current-trend feed with 640 items and explicit `search_volume`, increase, category, time, active, and optional trend-breakdown fields, but no explicit rank.
4. Search-demand expression, related-demand, relative-trend, rising-demand, and broad-trend evidence are now observed; absolute product-seeded keyword volume remains incomplete.
5. Google reconnaissance is sufficiently developed for a decision on the next evidence source, while Cleaning, NLP, ranking, and source-integration design remain outside this report.
