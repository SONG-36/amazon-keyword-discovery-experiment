# SerpApi Amazon API Asset Inventory V0.1

**Provider:** SerpApi  
**Platform:** Amazon  
**Document status:** DOCUMENTED FROM CONFIRMED CHAT RECORDS  
**Scope:** Three parent API assets and their documented response capabilities  
**Authentication placeholder:** `<SERPAPI_API_KEY>`

> This inventory records only information explicitly confirmed in the referenced conversation. A capability listed below is a response capability/field of its parent API unless an independent API engine is shown. It is not counted as a separate endpoint.

## 1. Asset overview

| Asset ID | API                     | Engine                | Parent endpoint                   | Confirmed response capabilities | Status                                                       |
| -------- | ----------------------- | --------------------- | --------------------------------- | ------------------------------: | ------------------------------------------------------------ |
| A01      | Amazon Search API       | `amazon`              | `https://serpapi.com/search.json` |                               8 | Documented; real Search response sample previously observed, but not all capabilities are confirmed in one response |
| A02      | Amazon Autocomplete API | `amazon_autocomplete` | `https://serpapi.com/search.json` |                               1 | Visible parameters and official sample documented; completeness and real test status not confirmed |
| A03      | Amazon Product API      | `amazon_product`      | `https://serpapi.com/search.json` |                              19 | Parent API documented; real full-response test pending       |

## 2. Common request shape

All three assets use the same SerpApi JSON endpoint and select the Amazon behavior through `engine`:

```text
GET https://serpapi.com/search.json
```

Common authentication example:

```ruby
require "serpapi"

client = SerpApi::Client.new(
  engine: "<ENGINE>",
  api_key: "<SERPAPI_API_KEY>"
)

results = client.search
```

The real key shown in the source conversation is intentionally not retained.

---

## 3. A01 — Amazon Search API

### 3.1 Parent API basic information

| Item                 | Confirmed value                                              |
| -------------------- | ------------------------------------------------------------ |
| Asset ID             | `A01`                                                        |
| Provider             | SerpApi                                                      |
| Platform             | Amazon                                                       |
| API name             | Amazon Search API                                            |
| Endpoint             | `https://serpapi.com/search.json`                            |
| Engine               | `amazon`                                                     |
| Core query parameter | `k`                                                          |
| Document/test state  | Parent API documented; a real `Steam Cleaner` response sample was previously observed; capability coverage remains conditional |

### 3.2 Confirmed request parameters

| Group        | Parameter           | Required | Confirmed meaning                        |
| ------------ | ------------------- | -------: | ---------------------------------------- |
| Search       | `k`                 |       No | Amazon search query                      |
| Localization | `amazon_domain`     |       No | Amazon site/domain; default `amazon.com` |
| Localization | `language`          |       No | Language                                 |
| Advanced     | `delivery_zip`      |       No | ZIP code                                 |
| Advanced     | `shipping_location` |       No | Shipping location                        |
| Advanced     | `s`                 |       No | Sort order                               |
| Filters      | `node`              |       No | Amazon category node                     |
| Filters      | `rh`                |       No | Amazon attribute filters                 |
| Filters      | `dc`                |       No | Exclude auto-corrected results           |
| Pagination   | `page`              |       No | Page number                              |
| SerpApi      | `engine`            |      Yes | Fixed value `amazon`                     |
| SerpApi      | `device`            |       No | `desktop`, `tablet`, or `mobile`         |
| SerpApi      | `no_cache`          |       No | Bypass/disable caching                   |
| SerpApi      | `async`             |       No | Asynchronous submission                  |
| SerpApi      | `zero_trace`        |       No | Enterprise ZeroTrace                     |
| SerpApi      | `api_key`           |      Yes | SerpApi authentication                   |
| SerpApi      | `output`            |       No | `json`, `html`, or `md`                  |
| SerpApi      | `json_restrictor`   |       No | Restrict returned JSON fields            |

### 3.3 Confirmed parameter constraints and notes

- `k` and `node` must not be used together.

- `no_cache` and `async` should not be used together.

- `device` default was recorded as `desktop`.

- Confirmed `s` values:

  | Value                         | Recorded interpretation |
  | ----------------------------- | ----------------------- |
  | `relevanceblender`            | Featured / default      |
  | `price-asc-rank`              | Price: Low to High      |
  | `price-desc-rank`             | Price: High to Low      |
  | `review-rank`                 | Avg. Customer Review    |
  | `date-desc-rank`              | Newest Arrivals         |
  | `exact-aware-popularity-rank` | Best Sellers            |

- `rh` was recorded as a composable Amazon filter expression in the form `key:value,key:value`.

- A request can return different response sections depending on the query and page; the conversation explicitly cautioned that one request does not guarantee all eight sections.

### 3.4 Official parent request

```text
https://serpapi.com/search.json?engine=amazon&k=Coffee&amazon_domain=amazon.com&api_key=<SERPAPI_API_KEY>
```

Equivalent Ruby example:

```ruby
require "serpapi"

client = SerpApi::Client.new(
  engine: "amazon",
  k: "Coffee",
  amazon_domain: "amazon.com",
  api_key: "<SERPAPI_API_KEY>"
)

results = client.search
organic_results = results[:organic_results]
```

### 3.5 Confirmed response capabilities and official examples

These are documented response capabilities of A01, not separate endpoints.

| Capability        | Response field      | Official sample query | Special parameter(s)                 | Example extraction                                  |
| ----------------- | ------------------- | --------------------- | ------------------------------------ | --------------------------------------------------- |
| Featured Products | `featured_products` | `k=air filter`        | `device=desktop`                     | `results[:featured_products]`                       |
| Filters           | `filters`           | `k=coffee`            | `rh=p_76:1249146011,p_90:8308921011` | `results[:filters]`                                 |
| Organic Results   | `organic_results`   | `k=garden gnome`      | —                                    | `results[:organic_results]`                         |
| Product Ads       | `product_ads`       | `k=moose hat`         | —                                    | `results[:product_ads]`                             |
| Related Searches  | `related_searches`  | `k=coffee`            | —                                    | `results[:related_searches]`                        |
| Spell Check       | TO VERIFY           | `k=cofee`             | `dc=true`                            | No field extraction was shown in the source example |
| Sponsored Brands  | `sponsored_brands`  | `k=moose hat`         | —                                    | `results[:sponsored_brands]`                        |
| Video Results     | `video_results`     | `k=moose hat`         | `device=desktop`                     | `results[:video_results]`                           |

The corresponding request URLs are:

```text
https://serpapi.com/search.json?engine=amazon&k=air+filter&device=desktop&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon&k=coffee&rh=p_76:1249146011,p_90:8308921011&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon&k=garden+gnome&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon&k=moose+hat&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon&k=coffee&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon&k=cofee&dc=true&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon&k=moose+hat&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon&k=moose+hat&device=desktop&api_key=<SERPAPI_API_KEY>
```

### 3.6 A01 status and attention points

- The parent request, parameter inventory, constraints, sort values, filter syntax, and eight documented response capabilities are recorded.
- A real `Steam Cleaner` Search response had previously confirmed at least `organic_results`, `related_searches`, and `filters`; the source conversation also described pagination in that sample.
- `Spell Check` has no confirmed response field in the supplied code and is deliberately marked `TO VERIFY`.
- Conditional capabilities such as featured products, ads, sponsored brands, videos, and spell check must not be assumed to appear for every query.

---

## 4. A02 — Amazon Autocomplete API

### 4.1 Parent API basic information

| Item                     | Confirmed value                                              |
| ------------------------ | ------------------------------------------------------------ |
| Asset ID                 | `A02`                                                        |
| Provider                 | SerpApi                                                      |
| Platform                 | Amazon                                                       |
| API name                 | Amazon Autocomplete API                                      |
| Endpoint                 | `https://serpapi.com/search.json`                            |
| Engine                   | `amazon_autocomplete`                                        |
| Core query parameter     | `k`                                                          |
| Confirmed response field | `suggestions`                                                |
| Document/test state      | Visible parameters and official sample recorded; parameter completeness and real test status not confirmed |

### 4.2 Confirmed request parameters

| Parameter           | Required | Confirmed meaning                          |
| ------------------- | -------: | ------------------------------------------ |
| `k`                 |      Yes | Search query                               |
| `amazon_domain`     |       No | Amazon domain; default `amazon.com`        |
| `amazon_department` |       No | Amazon department; default All Departments |
| `engine`            |      Yes | Fixed value `amazon_autocomplete`          |
| `no_cache`          |       No | Disable caching                            |
| `async`             |       No | Asynchronous submission                    |
| `zero_trace`        |       No | Enterprise ZeroTrace                       |
| `api_key`           |      Yes | Authentication                             |
| `output`            |       No | `json`, `html`, or `md`                    |
| `json_restrictor`   |       No | Restrict returned JSON fields              |

> The source conversation explicitly recorded these as visible parameters and did not claim that the list was complete.

### 4.3 Official parent request

```text
https://serpapi.com/search.json?engine=amazon_autocomplete&k=coffee&amazon_domain=amazon.com&api_key=<SERPAPI_API_KEY>
```

Equivalent Ruby example:

```ruby
require "serpapi"

client = SerpApi::Client.new(
  engine: "amazon_autocomplete",
  k: "coffee",
  amazon_domain: "amazon.com",
  api_key: "<SERPAPI_API_KEY>"
)

results = client.search
suggestions = results[:suggestions]
```

### 4.4 Confirmed response capability

| Capability               | Response field | Official sample query | Special parameter(s)       | Example extraction      |
| ------------------------ | -------------- | --------------------- | -------------------------- | ----------------------- |
| Autocomplete suggestions | `suggestions`  | `k=coffee`            | `amazon_domain=amazon.com` | `results[:suggestions]` |

### 4.5 A02 status and attention points

- A02 is a separate API engine from A01; it is not an A01 response section.
- The confirmed output field is `suggestions`.
- No additional response fields, pagination behavior, or parameter constraints were confirmed in the source conversation.
- The visible parameter list is not declared complete until the remaining documentation or a real response is checked.

---

## 5. A03 — Amazon Product API

### 5.1 Parent API basic information

| Item                             | Confirmed value                                              |
| -------------------------------- | ------------------------------------------------------------ |
| Asset ID                         | `A03`                                                        |
| Provider                         | SerpApi                                                      |
| Platform                         | Amazon                                                       |
| API name                         | Amazon Product API                                           |
| Endpoint                         | `https://serpapi.com/search.json`                            |
| Engine                           | `amazon_product`                                             |
| Core input                       | `asin`                                                       |
| Purpose recorded in conversation | Retrieve structured information for an Amazon product page by ASIN |
| Document/test state              | Parent API and 19 response capabilities documented; real full-response test pending |

### 5.2 Confirmed request parameters

| Group           | Parameter           | Required | Confirmed meaning                           |
| --------------- | ------------------- | -------: | ------------------------------------------- |
| Search query    | `asin`              |      Yes | Amazon product ASIN                         |
| Localization    | `amazon_domain`     |       No | Amazon country/domain; default `amazon.com` |
| Localization    | `language`          |       No | Response/search language                    |
| Advanced Amazon | `delivery_zip`      |       No | ZIP postal code                             |
| Advanced Amazon | `shipping_location` |       No | Shipping country                            |
| Advanced Amazon | `other_sellers`     |       No | Include other seller results                |
| SerpApi         | `engine`            |      Yes | Fixed value `amazon_product`                |
| SerpApi         | `device`            |       No | `desktop`, `tablet`, or `mobile`            |
| SerpApi         | `no_cache`          |       No | Bypass/disable caching                      |
| SerpApi         | `async`             |       No | Asynchronous submission                     |
| SerpApi         | `zero_trace`        |       No | Enterprise ZeroTrace                        |
| SerpApi         | `api_key`           |      Yes | SerpApi authentication                      |
| SerpApi         | `output`            |       No | `json`, `html`, or `md`                     |
| SerpApi         | `json_restrictor`   |       No | Restrict returned JSON fields               |

### 5.3 Confirmed parameter constraints and notes

- `no_cache` and `async` should not be used together.
- `device` default was recorded as `desktop`.
- The `other_sellers=true`, `device=desktop`, and `device=mobile` values below are official sample parameters for specific capabilities. The conversation did not establish that they are universally required for those capabilities.
- `json_restrictor` was recorded as an available SerpApi parameter; its practical use was not tested in the conversation.

### 5.4 Official parent request

```text
https://serpapi.com/search.json?engine=amazon_product&asin=B072MQ5BRX&amazon_domain=amazon.com&api_key=<SERPAPI_API_KEY>
```

Equivalent Ruby example:

```ruby
require "serpapi"

client = SerpApi::Client.new(
  engine: "amazon_product",
  asin: "B072MQ5BRX",
  amazon_domain: "amazon.com",
  api_key: "<SERPAPI_API_KEY>"
)

results = client.search
```

This parent example reads the overall `results` object and does not extract a single capability.

### 5.5 Confirmed response capabilities and official examples

These are documented response capabilities of A03, not separate engines/endpoints.

| Capability              | Response field            | Official sample ASIN | Special parameter(s) | Example extraction                  |
| ----------------------- | ------------------------- | -------------------- | -------------------- | ----------------------------------- |
| About Item              | `about_item`              | `B07VFY4MXM`         | —                    | `results[:about_item]`              |
| Bought Together         | `bought_together`         | `B0FSB8V9NK`         | —                    | `results[:bought_together]`         |
| Compare With Similar    | `compare_with_similar`    | `B0GR6JMY9W`         | —                    | `results[:compare_with_similar]`    |
| Item Ingredients        | `item_ingredients`        | `B00HSRNHHG`         | —                    | `results[:item_ingredients]`        |
| Item Specifications     | `item_specifications`     | `B07VFY4MXM`         | —                    | `results[:item_specifications]`     |
| Other Sellers           | `other_sellers`           | `B09CM8Y9RW`         | `other_sellers=true` | `results[:other_sellers]`           |
| Prices                  | `prices`                  | `B00006JMD2`         | —                    | `results[:prices]`                  |
| Product Description     | `product_description`     | `B00HSRNHHG`         | —                    | `results[:product_description]`     |
| Product Details         | `product_details`         | `B0CZ4GN5YT`         | —                    | `results[:product_details]`         |
| Product Features        | `product_features`        | `B0DYWKL3Z7`         | —                    | `results[:product_features]`        |
| Product Results         | `product_results`         | `B072MQ5BRX`         | —                    | `results[:product_results]`         |
| Protection Plan         | `protection_plan`         | `B07VFY4MXM`         | —                    | `results[:protection_plan]`         |
| Purchase Options        | `purchase_options`        | `B09LNW3CY2`         | `device=desktop`     | `results[:purchase_options]`        |
| Related Products        | `related_products`        | `B072MQ5BRX`         | —                    | `results[:related_products]`        |
| Reviews Information     | `reviews_information`     | `B07VFY4MXM`         | `device=mobile`      | `results[:reviews_information]`     |
| Similar Product Videos  | `similar_product_videos`  | `B0DWK1Y2GF`         | —                    | `results[:similar_product_videos]`  |
| Sponsored Brands        | `sponsored_brands`        | `B00HSRNHHG`         | —                    | `results[:sponsored_brands]`        |
| Sustainability Features | `sustainability_features` | `B072MQ5BRX`         | —                    | `results[:sustainability_features]` |
| Videos                  | `videos`                  | `B072MQ5BRX`         | —                    | `results[:videos]`                  |

The corresponding request URLs are:

```text
https://serpapi.com/search.json?engine=amazon_product&asin=B07VFY4MXM&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B0FSB8V9NK&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B0GR6JMY9W&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B00HSRNHHG&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B07VFY4MXM&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B09CM8Y9RW&other_sellers=true&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B00006JMD2&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B00HSRNHHG&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B0CZ4GN5YT&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B0DYWKL3Z7&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B072MQ5BRX&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B07VFY4MXM&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B09LNW3CY2&device=desktop&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B072MQ5BRX&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B07VFY4MXM&device=mobile&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B0DWK1Y2GF&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B00HSRNHHG&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B072MQ5BRX&api_key=<SERPAPI_API_KEY>
https://serpapi.com/search.json?engine=amazon_product&asin=B072MQ5BRX&api_key=<SERPAPI_API_KEY>
```

### 5.6 A03 status and attention points

- The 19 items above are response capabilities documented under one `engine=amazon_product`; they are not 19 independent Product APIs.
- The source conversation did not provide a complete real Product API response. The capability fields therefore remain documented examples pending real-response verification.
- The official samples demonstrate different ASINs and, for three capabilities, special parameters. They do not by themselves prove that each capability is present for every ASIN.
- `other_sellers`, `purchase_options`, and `reviews_information` should be tested with and without their documented sample parameters before any requirement is inferred.

---

## 6. Confirmed asset-level cautions

1. **Do not count response capability menus as separate HTTP endpoints.** The confirmed asset count is three parent API engines.
2. **Do not assume every capability appears in every response.** Presence can depend on query, ASIN, device, domain, and the underlying Amazon page.
3. **Do not preserve the exposed credential.** All examples in this document use `<SERPAPI_API_KEY>`.
4. **Documented does not mean fully tested.** The status labels distinguish documented examples from confirmed real-response coverage.
5. **Do not add unconfirmed response fields.** In particular, the Search API Spell Check field remains `TO VERIFY` because no extraction field was shown in the supplied example.

## 7. Next verification work

The following items remain explicitly open based on the conversation:

- Run real requests for A02 and A03 and save the complete raw JSON responses.
- Verify which A01 capabilities appear for representative queries.
- Verify the actual response field for Search API Spell Check.
- Confirm whether the A02 visible parameter list is complete.
- Compare the documented special parameters for Product capabilities against real responses.