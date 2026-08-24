# SerpApi Google API Asset Inventory V0.1

**Provider:** SerpApi  
**Platform:** Google  
**Document status:** DOCUMENTED FROM CONFIRMED OFFICIAL EXAMPLES  
**Real response status:** G01/G02 TESTED; G03/G04 VALIDATION PENDING  
**Authentication placeholder:** `<SERPAPI_API_KEY>`

> This inventory records only API asset facts confirmed by Provider official documentation and examples. Documented response capabilities are not treated as confirmed JSON field names unless explicitly identified as such. G01 and G02 have project Raw evidence; G03 and G04 have not yet received real response validation.

## 1. Asset overview

| Asset ID | API | Engine | Parent endpoint | Core input | Status |
| --- | --- | --- | --- | --- | --- |
| G01 | Google Search API | `google` | `https://serpapi.com/search.json` | `q` | DOCUMENTED; REAL RESPONSE TESTED |
| G02 | Google Autocomplete API | `google_autocomplete` | `https://serpapi.com/search.json` | `q` | DOCUMENTED; REAL RESPONSE TESTED |
| G03 | Google Trends API | `google_trends` | `https://serpapi.com/search.json` | `q` | DOCUMENTED; REAL RESPONSE NOT YET TESTED |
| G04 | Google Trends Trending Now API | `google_trends_trending_now` | `https://serpapi.com/search.json` | `geo` | DOCUMENTED; REAL RESPONSE NOT YET TESTED |

Google Trends is represented by G03, and Trending Now is represented by G04. Google Trends Autocomplete API is not inventoried in this round.

## 2. Common request shape

Both documented assets use the SerpApi JSON endpoint and select Google behavior through `engine`:

```text
GET https://serpapi.com/search.json
```

Authentication is represented only by this placeholder:

```text
<SERPAPI_API_KEY>
```

No real API key is retained in this document.

## 3. G01 - Google Search API

### 3.1 Parent API information

| Item | Confirmed value |
| --- | --- |
| Asset ID | `G01` |
| API | Google Search API |
| Endpoint | `https://serpapi.com/search.json` |
| Engine | `google` |
| Core input | `q` |
| Document state | DOCUMENTED FROM CONFIRMED OFFICIAL EXAMPLES |
| Real response state | REAL RESPONSE TESTED |

### 3.2 Official example

```text
https://serpapi.com/search.json?engine=google&q=Coffee&location=Austin,+Texas,+United+States&google_domain=google.com&hl=en&gl=us&api_key=<SERPAPI_API_KEY>
```

### 3.3 Confirmed request parameters

#### Search Query

| Parameter | Required | Confirmed meaning |
| --- | ---: | --- |
| `q` | Yes | Search query |

#### Geographic

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `location` | No | Location input |
| `uule` | No | Encoded Google location input |
| `lat` | No | Latitude coordinate |
| `lon` | No | Longitude coordinate |
| `radius` | No | Coordinate search radius |

#### Advanced Google

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `ludocid` | No | Advanced Google parameter |
| `lsig` | No | Advanced Google parameter |
| `kgmid` | No | Advanced Google parameter |
| `si` | No | Advanced Google parameter |
| `ibp` | No | Advanced Google parameter |
| `uds` | No | Advanced Google parameter |
| `color_scheme` | No | Color-scheme selection |

#### Localization

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `google_domain` | No | Google domain |
| `gl` | No | Country localization |
| `hl` | No | Interface language |
| `cr` | No | Country restriction |
| `lr` | No | Language restriction |

#### Advanced Filters

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `tbs` | No | Advanced search filters |
| `safe` | No | Safe-search control |
| `nfpr` | No | Auto-correction control |
| `filter` | No | Similar/omitted-result filtering control |

#### Search Type

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `tbm` | No | Google search type |

#### Pagination

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `start` | No | Result offset |

#### SerpApi

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `engine` | Yes | Fixed value `google` |
| `device` | No | Device selection |
| `no_cache` | No | Bypass or disable cached result use |
| `async` | No | Asynchronous submission |
| `zero_trace` | No | Enterprise ZeroTrace |
| `api_key` | Yes | SerpApi authentication |
| `output` | No | Response output format |
| `json_restrictor` | No | Restrict returned JSON fields |

### 3.4 Confirmed parameter constraints and notes

- `location` cannot be used together with `uule`, `lat`, or `lon`.
- `uule` cannot be used together with `location`.
- `lat` and `lon` must be used together.
- Coordinate- or location-based targeting should be combined with `gl` when country consistency is required.
- `no_cache` and `async` should not be used together.

### 3.5 Pagination

| `start` value | Documented result page |
| ---: | --- |
| `0` | First result page |
| `10` | Second result page |
| `20` | Third result page |

These values document result offsets. The real pagination response structure has not yet been validated in this project.

### 3.6 Documented response capabilities

The Provider official documentation confirms these response capability types:

- Organic Results
- Local Results
- Ad Results
- Knowledge Graph
- Direct Answer
- Images Results
- News Results
- Shopping Results
- Video Results
- Other conditional result sections

These entries are `DOCUMENTED RESPONSE CAPABILITIES`. This inventory does not assign JSON field names to them. Actual section presence and actual field names remain pending real response validation.

### 3.7 G01 status

```text
DOCUMENTED
REAL RESPONSE TESTED
```

## 4. G02 - Google Autocomplete API

### 4.1 Parent API information

| Item | Confirmed value |
| --- | --- |
| Asset ID | `G02` |
| API | Google Autocomplete API |
| Endpoint | `https://serpapi.com/search.json` |
| Engine | `google_autocomplete` |
| Core input | `q` |
| Confirmed response field | `suggestions` |
| Document state | DOCUMENTED FROM CONFIRMED OFFICIAL EXAMPLES |
| Real response state | REAL RESPONSE TESTED |

### 4.2 Official example

```text
https://serpapi.com/search.json?engine=google_autocomplete&q=coffee&api_key=<SERPAPI_API_KEY>
```

### 4.3 Confirmed request parameters

#### Search

| Parameter | Required | Confirmed meaning |
| --- | ---: | --- |
| `q` | Yes | Autocomplete query |

#### Localization

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `gl` | No | Country localization |
| `hl` | No | Language localization |

#### Advanced

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `cp` | No | Autocomplete cursor position |
| `client` | No | Autocomplete client selection |

#### SerpApi

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `engine` | Yes | Fixed value `google_autocomplete` |
| `no_cache` | No | Bypass or disable cached result use |
| `async` | No | Asynchronous submission |
| `zero_trace` | No | Enterprise ZeroTrace |
| `api_key` | Yes | SerpApi authentication |
| `output` | No | Response output format |
| `json_restrictor` | No | Restrict returned JSON fields |

### 4.4 Confirmed constraints and conditional metadata

- `no_cache` and `async` should not be used together.
- `cp` controls the autocomplete cursor position.
- `client` controls the autocomplete client.
- Clients such as `chrome` and `chrome-omni` may provide additional omnibox metadata:
  - `suggesttype`
  - `verbatim_relevance`
  - `clientdata`

The omnibox metadata is recorded only as a conditional capability. Its presence and schema have not been validated in a real response for this project.

### 4.5 Confirmed response field

| Capability | Confirmed response field | Example extraction |
| --- | --- | --- |
| Autocomplete suggestions | `suggestions` | `results[:suggestions]` |

No suggestion-item schema is asserted before real response validation.

### 4.6 G02 status

```text
DOCUMENTED
REAL RESPONSE TESTED
```

## 5. G03 - Google Trends API

### 5.1 Parent API information

| Item | Confirmed value |
| --- | --- |
| Asset ID | `G03` |
| API | Google Trends API |
| Endpoint | `https://serpapi.com/search.json` |
| Engine | `google_trends` |
| Core input | `q` |
| Document state | DOCUMENTED FROM CONFIRMED OFFICIAL EXAMPLE |
| Real response state | REAL RESPONSE NOT YET TESTED |

### 5.2 Official example

```text
https://serpapi.com/search.json?engine=google_trends&q=quantum+computing&date=today+12-m&tz=420&data_type=TIMESERIES&api_key=<SERPAPI_API_KEY>
```

### 5.3 Confirmed request parameters

#### Search Query

| Parameter | Required | Confirmed meaning |
| --- | ---: | --- |
| `q` | Yes | Search term or encoded Topic |

Confirmed query rules:

- `q` can be a Search Term.
- `q` can be an encoded Topic.
- Each query has a maximum length of 100 characters.
- Multiple queries are comma-separated.
- The maximum of five queries applies only to `TIMESERIES` and `GEO_MAP`.
- `GEO_MAP_0`, `RELATED_TOPICS`, and `RELATED_QUERIES` each accept only one query.
- Google Trends Autocomplete API can provide encoded Topic IDs, but that API is not added to this asset inventory in this round.

#### Geographic / Localization

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `hl` | No | Language localization |
| `geo` | No | Geographic targeting |
| `region` | No | Region breakdown level for supported data types |

Confirmed geographic rules:

- When `geo` is unset or empty, the default scope is Worldwide.
- `region` is used only with `GEO_MAP` and `GEO_MAP_0`.
- Supported `region` options are `COUNTRY`, `REGION`, `DMA`, and `CITY`.
- Not every `geo` supports every `region` option.

#### Search Type

| `data_type` value | Documented capability | Query rule |
| --- | --- | --- |
| `TIMESERIES` | Interest over time; default | Single or multiple queries |
| `GEO_MAP` | Compared breakdown by region | Multiple queries only |
| `GEO_MAP_0` | Interest by region | Single query only |
| `RELATED_TOPICS` | Related topics | Single query only |
| `RELATED_QUERIES` | Related queries | Single query only |

`data_type` is optional. This inventory does not assert the actual JSON schema for `RELATED_QUERIES`; in particular, it does not assert fields such as `top_queries`, `rising_queries`, `value`, or `percentage` before real response validation.

#### Advanced Google Trends

| Parameter | Required | Confirmed role and constraints |
| --- | ---: | --- |
| `tz` | No | Timezone offset in minutes; default `420`; allowed range `-1439..1439` |
| `cat` | No | Google Trends search category; default `0` / All categories |
| `gprop` | No | Google search property; default Web Search |
| `date` | No | Predefined or custom date range |
| `csv` | No | CSV behavior control |
| `include_low_search_volume` | No | Effective only for `GEO_MAP` and `GEO_MAP_0`; ignored by other data types |

The `cat` taxonomy belongs to Google Trends and is not treated as the same taxonomy as Trending Now `category_id`.

Confirmed `gprop` values:

| Value | Search property |
| --- | --- |
| Default / unset | Web Search |
| `images` | Image Search |
| `news` | News Search |
| `froogle` | Google Shopping |
| `youtube` | YouTube Search |

Confirmed predefined `date` values:

```text
now 1-H
now 4-H
now 1-d
now 7-d
today 1-m
today 3-m
today 12-m
today 5-y
all
```

Custom date ranges are also supported.

#### SerpApi

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `engine` | Yes | Fixed value `google_trends` |
| `no_cache` | No | Bypass or disable cached result use |
| `async` | No | Asynchronous submission |
| `zero_trace` | No | Enterprise ZeroTrace |
| `api_key` | Yes | SerpApi authentication |
| `output` | No | Response output format |
| `json_restrictor` | No | Restrict returned JSON fields |

`no_cache` and `async` should not be used together.

### 5.4 Documented response capabilities

The following capability labels are confirmed by official documentation:

- Interest over time
- Compared breakdown by region
- Interest by region
- Related queries
- Related topics

The official `TIMESERIES` example confirms this extraction:

```ruby
results[:interest_over_time]
```

Therefore, `interest_over_time` is a confirmed response field for the official `TIMESERIES` example. No response field name is assigned here to the other documented capabilities.

### 5.5 G03 status

```text
DOCUMENTED
REAL RESPONSE NOT YET TESTED
```

## 6. G04 - Google Trends Trending Now API

### 6.1 Parent API information

| Item | Confirmed value |
| --- | --- |
| Asset ID | `G04` |
| API | Google Trends Trending Now API |
| Endpoint | `https://serpapi.com/search.json` |
| Engine | `google_trends_trending_now` |
| Core input | `geo` |
| Document state | DOCUMENTED FROM CONFIRMED OFFICIAL EXAMPLE |
| Real response state | REAL RESPONSE NOT YET TESTED |

### 6.2 Official example

```text
https://serpapi.com/search.json?engine=google_trends_trending_now&geo=US&api_key=<SERPAPI_API_KEY>
```

### 6.3 Confirmed request parameters

| Parameter | Required | Confirmed role and constraints |
| --- | ---: | --- |
| `geo` | Yes | Defines the Trending Now location; documented default behavior is US when omitted or empty |
| `hours` | No | Trending time window; default `24` |
| `category_id` | No | Filters by Trending Now category |
| `only_active` | No | Keeps only currently active results |
| `hl` | No | Language localization |

Google predefined `hours` values:

| Value | Window |
| ---: | --- |
| `4` | Past 4 hours |
| `24` | Past 24 hours |
| `48` | Past 48 hours |
| `168` | Past 7 days |

The Trending Now `category_id` taxonomy is not treated as the same taxonomy as the regular Google Trends `cat` parameter.

#### SerpApi

| Parameter | Required | Confirmed role |
| --- | ---: | --- |
| `engine` | Yes | Fixed value `google_trends_trending_now` |
| `no_cache` | No | Bypass or disable cached result use |
| `async` | No | Asynchronous submission |
| `zero_trace` | No | Enterprise ZeroTrace |
| `api_key` | Yes | SerpApi authentication |
| `output` | No | Response output format |
| `json_restrictor` | No | Restrict returned JSON fields |

`no_cache` and `async` should not be used together.

### 6.4 Confirmed response

The official Ruby example confirms this extraction:

```ruby
trending_searches = results[:trending_searches]
```

Therefore, the confirmed response field is:

```text
trending_searches
```

This inventory does not assert any Trending Now item fields such as `rank`, `search_volume`, `traffic`, `trend_percentage`, `started_at`, or `ended_at`. The item schema remains pending real response validation.

### 6.5 G04 status

```text
DOCUMENTED
REAL RESPONSE NOT YET TESTED
```

## 7. Current business mapping

```text
G01 Google Search API
-> Search-result context / related-search-demand candidate source

G02 Google Autocomplete API
-> User search-expression candidate source

G03 Google Trends API
-> Search-demand trend / relative-interest / related-demand candidate source

G03 RELATED_QUERIES
-> Related-demand discovery candidate

G03 TIMESERIES
-> Interest-over-time candidate

G04 Google Trends Trending Now API
-> Broad current trending-search discovery candidate
```

Google Search API is not treated as Google Trends. G04 has no `q` parameter and is not described as a `Steam Cleaner` related-query API.

## 8. Current status

| Asset | Documentation status | Real response status |
| --- | --- | --- |
| G01 Google Search API | DOCUMENTED | REAL RESPONSE TESTED |
| G02 Google Autocomplete API | DOCUMENTED | REAL RESPONSE TESTED |
| G03 Google Trends API | DOCUMENTED | REAL RESPONSE NOT YET TESTED |
| G03 `RELATED_QUERIES` capability | DOCUMENTED | REAL RESPONSE SCHEMA NOT YET TESTED |
| G04 Google Trends Trending Now API | DOCUMENTED | REAL RESPONSE NOT YET TESTED |
| Google Trends Autocomplete API | NOT INVENTORIED IN THIS ROUND | NOT TESTED |
| Absolute Search Volume | NOT SOURCED / NOT CONFIRMED | NOT TESTED |

## 9. Open verification items

The following questions are recorded but not answered in this document:

- Which Google Search response sections actually appear for a `Steam Cleaner` query?
- Does the real response contain `related_searches`?
- Does the real response contain `people_also_ask`?
- What is the real pagination structure?
- What is the actual Autocomplete suggestion-item schema?
- What does the real result look like with US and English parameters?
- What is the actual contribution of Search and Autocomplete to keyword discovery?
- What schema does `Steam Cleaner` + `RELATED_QUERIES` actually return?
- Do Top and Rising groups actually appear, and what are their field names?
- What is the actual `interest_over_time` schema for `Steam Cleaner` + `TIMESERIES`?
- How do Google Trends values actually represent relative interest?
- What result does `geo=US` return for the current `Steam Cleaner` test?
- What is the item schema inside Trending Now `trending_searches`?
- Does Trending Now contain rank, search volume, trend-time, or related fields?
- Does Trending Now provide practical value for product-seeded keyword discovery?

## 10. Inventory boundary

- G01 and G02 have real Raw response validation elsewhere in this project; this documentation update makes no API request.
- No Google Trends API request was made in this documentation round.
- No Trending Now API request was made.
- No Amazon API response is analyzed or changed here.
- No Raw JSON evidence is created.
- G01 capability names are documented capability labels, not inferred JSON field names.
- G02 has one officially confirmed response field, `suggestions`; its project Raw response is analyzed separately.
- No actual `RELATED_QUERIES` schema is asserted.
- No Top/Rising field schema is asserted.
- No Trending Now item schema is asserted.
- No absolute search-volume claim is made.
- Google Trends Autocomplete API is not inventoried in this round.
