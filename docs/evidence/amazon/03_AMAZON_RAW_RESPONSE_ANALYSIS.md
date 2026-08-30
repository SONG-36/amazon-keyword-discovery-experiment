# Amazon Raw Response Analysis V0.1

**Status:** FACTUAL RAW RESPONSE ANALYSIS  
**Analysis date:** 2026-08-23  
**Query:** `Steam Cleaner`  
**Product ASIN:** `B098HZDKXW`  
**Scope:** One Amazon Search response, one Amazon Autocomplete response, and one Amazon Product response

This report records only facts observed in the three Raw JSON files. It does not perform cleaning, deduplication, relevance filtering, keyword extraction, NLP, or product-opportunity judgment. Provider URLs are intentionally omitted from metadata summaries so that no authentication material is reproduced.

## 1. Source Inventory

### 1.1 Files and response metadata

| Source | Raw file | Size | Generated time (UTC) | Provider status | Processing time |
| --- | --- | ---: | --- | --- | ---: |
| Amazon Search API | `data/raw/search/steam_cleaner_page_001.json` | 170,100 bytes | 2026-08-23 02:22:39 | `Success` | 1.16 s |
| Amazon Autocomplete API | `data/raw/autocomplete/steam_cleaner.json` | 5,849 bytes | 2026-08-23 02:22:42 | `Success` | 1.06 s |
| Amazon Product API | `data/raw/product/B098HZDKXW.json` | 72,947 bytes | 2026-08-23 02:27:39 | `Success` | 11.63 s |

The generated times are the `created_at` values in each response. In all three files, `processed_at` equals `created_at`.

### 1.2 Search response inventory

- Provider response ID: `6a8a596fe171b9138309d734`
- Top-level fields, in stored order: `search_metadata`, `search_parameters`, `search_information`, `organic_results`, `related_searches`, `categories`, `filters`, `serpapi_pagination`
- `search_parameters`: `engine=amazon`, `k=Steam Cleaner`, `amazon_domain=amazon.com`, `page=1`, `device=desktop`
- Relevant `search_metadata`: `status=Success`, `created_at=2026-08-23 02:22:39 UTC`, `processed_at=2026-08-23 02:22:39 UTC`, `total_time_taken=1.16`

### 1.3 Autocomplete response inventory

- Provider response ID: `6a8a597271a41dd973acca6b`
- Top-level fields, in stored order: `search_metadata`, `search_parameters`, `search_information`, `suggestions`
- `search_parameters`: `engine=amazon_autocomplete`, `k=Steam Cleaner`, `amazon_domain=amazon.com`
- Relevant `search_metadata`: `status=Success`, `created_at=2026-08-23 02:22:42 UTC`, `processed_at=2026-08-23 02:22:42 UTC`, `total_time_taken=1.06`

### 1.4 Product response inventory

- Provider response ID: `6a8a5a9bd3c512f0e1b44909`
- Top-level fields, in stored order: `search_metadata`, `search_parameters`, `product_results`, `purchase_options`, `protection_plan`, `item_specifications`, `about_item`, `bought_together`, `related_products`, `related_product_sections`, `sustainability_features`, `videos`, `product_description`, `product_details`, `reviews_information`
- `search_parameters`: `engine=amazon_product`, `asin=B098HZDKXW`, `amazon_domain=amazon.com`, `device=desktop`
- Relevant `search_metadata`: `status=Success`, `created_at=2026-08-23 02:27:39 UTC`, `processed_at=2026-08-23 02:27:39 UTC`, `total_time_taken=11.63`

## 2. Amazon Search API Analysis

### 2.1 Response sections

| Section | Type | Observed size or keys |
| --- | --- | --- |
| `search_metadata` | dict | 9 keys |
| `search_parameters` | dict | 5 keys |
| `search_information` | dict | 4 keys |
| `organic_results` | list | 48 items |
| `related_searches` | list | 6 items |
| `categories` | list | 11 items |
| `filters` | dict | 16 keys |
| `serpapi_pagination` | dict | 2 keys |

`search_information` contains:

```yaml
total_results: 8561
query_displayed: Steam Cleaner
store: gateway
page: 1
```

The stored response reports 48 `organic_results`. `total_results=8561` is a Provider-returned search-level value; this report does not interpret it as search volume.

### 2.2 Related searches

`related_searches` contains 6 ordered items. Every item has `position`, `query`, and `link`.

| Position | Query |
| ---: | --- |
| 1 | `steam cleaner for carpets` |
| 2 | `steamer` |
| 3 | `steam cleaner for home` |
| 4 | `steam cleaner for cars` |
| 5 | `steam mop` |
| 6 | `steam cleaner for upholstery` |

### 2.3 Filters

`filters` is a dict with 16 top-level categories. Each category contains a list of selectable filter records.

| Filter category | Item count |
| --- | ---: |
| `popular_shopping_ideas` | 6 |
| `eligible_for_free_shipping` | 1 |
| `delivery_day` | 1 |
| `price` | 9 |
| `brands` | 24 |
| `customer_reviews` | 1 |
| `sustainability_features` | 4 |
| `capacity` | 4 |
| `subscribe_save` | 1 |
| `premium_brands` | 1 |
| `included_components` | 23 |
| `surface_recommendation` | 10 |
| `features` | 29 |
| `color` | 17 |
| `seller` | 7 |
| `smart_home_compatibility` | 1 |

### 2.4 Pagination

Only `serpapi_pagination` is present; there is no separate top-level `pagination` field. It contains `current=1` and a `next` link whose request parameters target `page=2`. No page 2 response was acquired or analyzed.

### 2.5 Organic result schema and coverage

Across the 48 records, 27 distinct fields occur. Coverage counts below treat a field as covered when it is present and non-null.

| Field | Covered | Missing |
| --- | ---: | ---: |
| `asin` | 48 | 0 |
| `delivery` | 48 | 0 |
| `extracted_price` | 48 | 0 |
| `link` | 48 | 0 |
| `link_clean` | 48 | 0 |
| `position` | 48 | 0 |
| `price` | 48 | 0 |
| `purchase_options` | 48 | 0 |
| `rating` | 48 | 0 |
| `reviews` | 48 | 0 |
| `serpapi_link` | 48 | 0 |
| `thumbnail` | 48 | 0 |
| `title` | 48 | 0 |
| `bought_last_month` | 43 | 5 |
| `extracted_old_price` | 32 | 16 |
| `old_price` | 32 | 16 |
| `more_buying_choices` | 23 | 25 |
| `more_buying_choices_link` | 23 | 25 |
| `badges` | 21 | 27 |
| `offers` | 13 | 35 |
| `climate_pledge_friendly` | 7 | 41 |
| `sustainability_features` | 7 | 41 |
| `options` | 6 | 42 |
| `options_link` | 6 | 42 |
| `save_with_coupon` | 3 | 45 |
| `small_business` | 2 | 46 |
| `stock` | 1 | 47 |

The core identity and visible listing fields requested for inspection have the following coverage: `title` 48/48, `asin` 48/48, `position` 48/48, `rating` 48/48, `reviews` 48/48, `bought_last_month` 43/48, and `price` 48/48. The most frequently absent observed fields are `stock`, `small_business`, `save_with_coupon`, `options`, `options_link`, `climate_pledge_friendly`, and `sustainability_features`; each is missing from at least 41 records.

### 2.6 Observational data-quality checks

- Exact duplicate ASIN: none among the 48 records.
- Exact duplicate title: present in two title groups, covering five records.
- Positions 1 and 2 have identical titles but different ASINs: `B0FR4NZN55` and `B0FR4YR2NR`.
- Positions 4, 22, and 28 have identical titles but different ASINs: `B0DXKW5FZ4`, `B0FF4NBFDQ`, and `B0H9HYQWDN`.
- Highly similar title: position 33 (`B0H13R5FBY`) closely matches the wording of the identical position 1/2 title, including the same accessory count, six-level adjustment, 15-second heat-up claim, surfaces, and car-detailing use case. This is a string-level observation, not a deduplication decision.
- Adjacent but visibly non-core examples occur in the result page. Position 5 (`B0DJMP6T3N`) is titled as a BISSELL portable carpet cleaner; position 23 (`B0016HF5GK`) is a BISSELL multi-purpose portable carpet cleaner; position 32 (`B0DG6LZSLC`) is an upright carpet and upholstery cleaner; positions 37 and 38 (`B009ZJ2M7G`, `B0DG6M24RR`) are carpet cleaner/shampooer products. Their titles do not describe a steam cleaner.

These checks report stored strings and identifiers only. No records were removed, merged, or assigned a relevance score.

## 3. Amazon Autocomplete API Analysis

### 3.1 Suggestion structure and coverage

The response contains 10 suggestions in Provider order. A suggestion item can contain these fields: `value`, `type`, `thumbnail`, `serpapi_link`, `serpapi_amazon_link`, and `amazon_link`.

| Field | Covered | Missing |
| --- | ---: | ---: |
| `value` | 10 | 0 |
| `type` | 10 | 0 |
| `thumbnail` | 6 | 4 |
| `serpapi_link` | 10 | 0 |
| `serpapi_amazon_link` | 10 | 0 |
| `amazon_link` | 10 | 0 |

All 10 `type` values are present. This report records their schema but does not interpret or follow any links.

### 3.2 Suggestions in original order

| Position | Value |
| ---: | --- |
| 1 | `steam cleaner` |
| 2 | `steam cleaner for home` |
| 3 | `steam cleaner handheld` |
| 4 | `steam cleaner for car` |
| 5 | `steam cleaner for furniture` |
| 6 | `steam cleaner for carpets` |
| 7 | `steam cleaner mop` |
| 8 | `steam cleaner vacuum` |
| 9 | `steam cleaner for couch` |
| 10 | `steam cleaner for bathroom` |

### 3.3 Exact string comparison with Search related searches

Comparison is case-sensitive equality on the stored suggestion/query strings; no singular/plural normalization or semantic merge is applied.

**Exact overlap (2):**

- `steam cleaner for home`
- `steam cleaner for carpets`

**Only in Autocomplete (8):**

- `steam cleaner`
- `steam cleaner handheld`
- `steam cleaner for car`
- `steam cleaner for furniture`
- `steam cleaner mop`
- `steam cleaner vacuum`
- `steam cleaner for couch`
- `steam cleaner for bathroom`

**Only in Search related searches (4):**

- `steamer`
- `steam cleaner for cars`
- `steam mop`
- `steam cleaner for upholstery`

Consequently, `steam cleaner for car` and `steam cleaner for cars`, and `steam cleaner mop` and `steam mop`, remain in separate groups because their stored strings are not exact matches.

## 4. Amazon Product API Analysis

### 4.1 Product identity and `product_results`

The response is for ASIN `B098HZDKXW`. `product_results` is a dict with 23 keys:

`categories`, `asin`, `title`, `link`, `link_clean`, `serpapi_link`, `badges`, `variants`, `brand`, `thumbnail`, `rating`, `reviews`, `bought_last_month`, `discount`, `price`, `extracted_price`, `price_unit`, `extracted_price_unit`, `old_price`, `extracted_old_price`, `offers`, `delivery`, `stock`.

Observed identity fields include title `Phueut Pressurized Handheld Multi-Surface Natural Steam Cleaner with 12 pcs Accessories, Multi-Purpose Steamer for Home Use, Steamer for Cleaning Floor, Upholstery, Grout and Car (Grey)`, brand `Visit the Phueut Store`, rating `4.4`, and review count `10450`. Its category path has four entries and ends at `Handheld Steamers`.

### 4.2 All top-level section types and sizes

| Section | Type | Size / principal fields |
| --- | --- | --- |
| `search_metadata` | dict | 9 keys |
| `search_parameters` | dict | 4 keys |
| `product_results` | dict | 23 keys; identity, category, listing, price, rating, review-count, offer, delivery, and stock fields |
| `purchase_options` | dict | 1 key: `single_offer` |
| `protection_plan` | list | 3 items; position, ASIN, title, price, and link fields |
| `item_specifications` | dict | 5 keys: `brand`, `special_feature`, `surface_recommendation`, `model_name`, `included_components` |
| `about_item` | list | 7 string items |
| `bought_together` | list | 3 product items |
| `related_products` | list | 6 product items |
| `related_product_sections` | list | 1 section with `title` and `items` |
| `sustainability_features` | dict | 4 keys: `summary`, `climate_pledge_friendly`, `learn_more_link`, `features` |
| `videos` | list | 10 items; title, position, duration, vendor, date, link, and thumbnail fields |
| `product_description` | list | 7 items; position plus title/image/carousel-image fields where present |
| `product_details` | dict | 33 keys covering technical, physical, identity, rank, rating, and review-count details |
| `reviews_information` | dict | 3 keys: `summary`, `authors_reviews`, `other_countries_reviews` |

### 4.3 Documented Product capability presence matrix

Presence means only that the capability exists as a top-level field in this one stored Product response.

| Documented capability | Status | Response path | Type and observed scale | Principal fields/content shape |
| --- | --- | --- | --- | --- |
| `about_item` | PRESENT | `about_item` | list, 7 items | Strings |
| `bought_together` | PRESENT | `bought_together` | list, 3 items | `position`, `asin`, `title`, price, delivery, stock, and link fields |
| `compare_with_similar` | ABSENT | - | - | - |
| `item_ingredients` | ABSENT | - | - | - |
| `item_specifications` | PRESENT | `item_specifications` | dict, 5 keys | `brand`, `special_feature`, `surface_recommendation`, `model_name`, `included_components` |
| `other_sellers` | ABSENT | - | - | - |
| `prices` | ABSENT | - | - | - |
| `product_description` | PRESENT | `product_description` | list, 7 items | `position`, `title`, `image`, `carousel_images` where present |
| `product_details` | PRESENT | `product_details` | dict, 33 keys | Specifications, dimensions, care, model/manufacturer, rank, ASIN, rating, and review count |
| `product_features` | ABSENT | - | - | - |
| `product_results` | PRESENT | `product_results` | dict, 23 keys | Product identity, listing, pricing, rating, offers, delivery, and stock |
| `protection_plan` | PRESENT | `protection_plan` | list, 3 items | `position`, `asin`, `title`, `price`, `extracted_price`, `link` |
| `purchase_options` | PRESENT | `purchase_options` | dict, 1 key | `single_offer` |
| `related_products` | PRESENT | `related_products` | list, 6 items | `position`, `asin`, `title`, `rating`, `reviews`, badges, thumbnail, and links |
| `reviews_information` | PRESENT | `reviews_information` | dict, 3 keys | `summary`, `authors_reviews`, `other_countries_reviews` |
| `similar_product_videos` | ABSENT | - | - | - |
| `sponsored_brands` | ABSENT | - | - | - |
| `sustainability_features` | PRESENT | `sustainability_features` | dict, 4 keys | `summary`, `climate_pledge_friendly`, `learn_more_link`, `features` |
| `videos` | PRESENT | `videos` | list, 10 items | Position, title, duration, vendor, date, thumbnail, and link |

For the specifically prioritized content sections: `about_item`, `item_specifications`, `product_details`, `product_description`, and `reviews_information` are present; `product_features` is absent. This is a presence result for ASIN `B098HZDKXW`, not a general statement that the Product API always or never returns a capability.

## 5. Reviews Information Deep Inspection

### 5.1 Top-level structure

`reviews_information` is a dict with three first-level keys:

| First-level key | Type | Observed size / fields |
| --- | --- | --- |
| `summary` | dict | 4 keys: `text`, `insights`, `images`, `customer_reviews` |
| `authors_reviews` | list | 8 review records |
| `other_countries_reviews` | list | 5 review records |

The section contains the following structures:

- Review summary: PRESENT at `reviews_information.summary.text` as one summary string.
- Review insights: PRESENT at `reviews_information.summary.insights` as 8 items. Each insight can contain `title`, `sentiment`, `summary`, `mentions`, and `examples`.
- Insight examples/snippets: PRESENT. The 8 insights contain 32 example records in total; each example has `position`, `snippet`, and `link`.
- Customer review distribution: PRESENT at `reviews_information.summary.customer_reviews` as a five-key dict (`5 star` through `1 star`). It is a rating distribution, not a list of individual reviews.
- `authors_reviews`: PRESENT as 8 records.
- `other_countries_reviews`: PRESENT as 5 records.
- Review pagination/cursor/next-page information: ABSENT from `reviews_information`; no navigation-like field was found in the section.

### 5.2 Review-like text counts and distinctions

| Content class | Observed count | Interpretation limited to stored structure |
| --- | ---: | --- |
| Aggregate rating/review count | 1 product-level pair | `rating=4.4`, `reviews=10450`; numeric aggregate, not review text |
| Review summary text | 1 | Summary narrative at `summary.text`; not an individual review |
| Review insights | 8 | Structured topic/sentiment summaries; not individual reviews |
| Review snippets | 32 | `snippet` strings nested under insight examples; not described as full reviews |
| Author review records with `text` | 8 | Individual review-shaped records with author, date, rating, title, text, and related fields |
| Other-country review records with `text` | 5 | Individual review-shaped records with country/language plus rating, title, and text |

There are **46** review-like text units in total (`1` summary + `32` snippets + `8` author-review texts + `5` other-country-review texts). These units are not interchangeable. Only the 13 records in `authors_reviews` and `other_countries_reviews` have the stored schema of individual reviews with review body text. The 32 insight examples are explicitly named `snippet` and are therefore not treated as full individual reviews.

The response does not expose a top-level `customer_reviews` list. Its nested `summary.customer_reviews` value is a star-percentage dict: `5 star=63`, `4 star=12`, `3 star=7`, `2 star=5`, `1 star=13`.

## 6. Cross-API Relationship

- Amazon Autocomplete provides 10 ordered search-box expressions around `Steam Cleaner`, including use-case, form-factor, and surface wording in the stored strings.
- Amazon Search provides page-1 market listings (48 organic results), six related-search strings, category/filter structures, and a path to page 2. Its listing records connect search wording to ASINs and visible listing attributes.
- Amazon Product provides one ASIN's product-page structure: product identity, specifications/details, about-item copy, description sections, related/bought-together products, media, purchase data, and review information.

The observed data chain is:

```text
Steam Cleaner
-> 10 autocomplete suggestions
-> 48 page-1 organic search results + 6 related searches
-> selected ASIN B098HZDKXW
-> product details/specifications/about/description + review summary/insights/snippets/individual review records
```

This describes only relationships present in the three stored responses.

## 7. Fit Against Current Business Goal

The Baseline goal is to help an operator understand recurring Amazon-market demand, scenario, selling-point, attribute, and user-pain-point expressions around a candidate product, producing evidence for later human judgment.

| Business evidence class | Status | Raw JSON evidence |
| --- | --- | --- |
| A. Search demand expression | PARTIALLY SUPPORTED | Autocomplete supplies 10 ordered expressions and Search supplies 6 related-search expressions. The exact-overlap set has 2 strings. None of the three responses contains a field identified as search volume, so expression presence is observed but quantitative demand is not established. |
| B. Product market expression | PARTIALLY SUPPORTED | Search page 1 supplies 48 listing titles and attributes across 48 ASINs; Product supplies detailed copy/specification sections for one selected ASIN. Duplicate titles and adjacent non-steam carpet-cleaner listings are also present, and no second page or second Product ASIN is available in the evidence set. |
| C. User feedback expression | PARTIALLY SUPPORTED | Product contains one summary, 8 insights, 32 snippets, 8 author reviews, and 5 other-country reviews for one ASIN. No review pagination/cursor is present in this response, so the observed feedback is structured but not shown to be complete or representative of the category. |

No status in this section evaluates whether the product is worth selling.

## 8. Observed Gaps

### 8.1 OBSERVED GAP

- No field identified as search volume appears in the three stored responses. `Search.search_information.total_results=8561` is recorded separately and is not labeled search volume by the response.
- The Search page contains two exact duplicate-title groups across distinct ASINs, plus another strongly similar title, so title-level repetition exists before any analysis.
- The Search page includes visibly adjacent non-steam carpet cleaner/shampooer products among the 48 organic results.
- `bought_last_month` is absent in 5 of 48 organic records; many optional listing fields have substantially lower coverage.
- The one Product response lacks 7 of the 19 documented top-level capabilities: `compare_with_similar`, `item_ingredients`, `other_sellers`, `prices`, `product_features`, `similar_product_videos`, and `sponsored_brands`.
- The one `reviews_information` section has no pagination, cursor, next-page field, or equivalent navigation structure. It exposes 13 individual review-shaped records and 32 insight snippets, not a demonstrated full review corpus.
- The evidence inventory contains only Search page 1 and only one Product ASIN response.

### 8.2 NOT YET TESTED

- Whether Search page 2 or later pages materially change product, phrase, duplicate, or adjacent-result coverage.
- Whether multiple Product ASINs expose the same capability set; capability variation by ASIN has not been sampled.
- Whether another Product request mode or separate Provider flow can paginate reviews; only the stored response structure was checked.
- Whether the observed suggestions, related searches, and listings are stable across time, device, locale, or delivery location.
- Whether Browser-based review access adds review text or navigation unavailable in this Product response.
- Whether the current evidence remains representative after any cleaning, deduplication, or relevance process; none has been implemented or run.

## 9. Open Questions

- Is Search page 1 sufficient for the next experiment decision, or should page 2+ be sampled?
- Is one Product ASIN sufficient to assess section/capability consistency, or is multi-ASIN sampling required?
- Are the 8 insights, 32 snippets, and 13 individual review records in `reviews_information` sufficient for the intended evidence standard?
- Does the absence of review navigation in this response justify a separate Browser review investigation?
- Should exact duplicate titles across different ASINs be retained as market repetition evidence, grouped, or treated another way in a later phase?
- What evidence rule should distinguish core steam cleaners from adjacent carpet cleaners, shampooers, steam mops, and accessories?
- Is quantitative search-demand evidence required beyond expressions and Provider-reported total result count?
- After this report is reviewed, should the next decision gate allow entry into Cleaning?

## 10. Report Conclusion

1. The three APIs confirm complementary capabilities: Autocomplete provides ordered demand expressions; Search connects a query to related searches, filters, listings, ASINs, and pagination; Product exposes one ASIN's detailed product-page and review-information structures.
2. The most visible data-quality issues are duplicate titles across distinct ASINs, highly similar listing wording, adjacent non-steam products in Search results, and uneven optional-field coverage.
3. Missing facts include quantitative search volume, later-page Search behavior, capability consistency across ASINs, and whether review access can extend beyond the 13 individual review records and 32 snippets currently visible.
4. The next-round decisions are whether to sample more Search pages or Product ASINs, whether current review evidence is sufficient, whether Browser review inspection is warranted, and whether the evidence is ready for a separate Cleaning decision.
