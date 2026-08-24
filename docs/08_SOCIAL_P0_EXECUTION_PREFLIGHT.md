# Steam Cleaner Social P0 Execution Preflight

**Query:** `Steam Cleaner`

**Status:** `EXECUTION_PREFLIGHT_PASS`

**Current blocker:** `NONE`

## 1. Purpose

This preflight closes the Raw Git safety and Scrape Creators runtime-resolution gates before any Social P0 request is executed. It records configuration facts only. No API request or Social Raw acquisition is performed here.

## 2. Raw Git Safety

The repository recursively ignores downloaded payloads under `data/raw/**` while preserving `.gitkeep` files as trackable directory placeholders.

Required existing Raw paths:

| Raw path | Expected Git state |
|---|---|
| `data/raw/search/steam_cleaner_page_001.json` | Ignored |
| `data/raw/autocomplete/steam_cleaner.json` | Ignored |
| `data/raw/product/B098HZDKXW.json` | Ignored |

Required future Social Raw paths:

| Raw path | Expected Git state |
|---|---|
| `data/raw/social/tiktok/tt15_search_suggestions/steam_cleaner.json` | Ignored |
| `data/raw/social/tiktok/tt17_keyword_search/steam_cleaner_page_001.json` | Ignored |
| `data/raw/social/instagram/ig12_search_reels/steam_cleaner_page_001.json` | Ignored |
| `data/raw/social/youtube/yt10_search/steam_cleaner_page_001.json` | Ignored |

Existing tracked `.gitkeep` files remain unchanged and trackable.

## 3. Provider Runtime Resolution

The migrated Scrape Creators runtime evidence resolves the following shared provider configuration:

| Setting | Resolved value |
|---|---|
| Provider | Scrape Creators |
| Base URL | `https://api.scrapecreators.com` |
| Authentication header | `x-api-key` |

Resolved P0 endpoint paths:

| Asset | Endpoint path |
|---|---|
| TT-15 TikTok Search Suggestions | `/v1/tiktok/search/suggestions` |
| TT-17 TikTok Keyword Search | `/v1/tiktok/search/keyword` |
| IG-12 Instagram Search Reels | `/v2/instagram/reels/search` |
| YT-10 YouTube Search | `/v1/youtube/search` |

No network request was used to resolve these values.

## 4. Credential Convention

The project-local environment variable is frozen as:

```text
SCRAPE_CREATORS_API_KEY
```

At request time, its value is supplied through the Provider authentication header `x-api-key`. The variable name is a project-local convention, not a Provider request field.

`.env.example` contains an empty `SCRAPE_CREATORS_API_KEY=` placeholder. No real credential is recorded in repository files.

Credential availability after local configuration:

```text
SCRAPE_CREATORS_API_KEY=True
```

No historical credential was searched, copied, or exposed.

## 5. Frozen P0 Requests

| Request | Endpoint | Frozen input | Raw destination |
|---|---|---|---|
| TT-15 | `/v1/tiktok/search/suggestions` | query=`Steam Cleaner`; region=`US` | `data/raw/social/tiktok/tt15_search_suggestions/steam_cleaner.json` |
| TT-17 | `/v1/tiktok/search/keyword` | query=`Steam Cleaner`; region=`US` | `data/raw/social/tiktok/tt17_keyword_search/steam_cleaner_page_001.json` |
| IG-12 | `/v2/instagram/reels/search` | query=`Steam Cleaner` | `data/raw/social/instagram/ig12_search_reels/steam_cleaner_page_001.json` |
| YT-10 | `/v1/youtube/search` | query=`Steam Cleaner`; region=`US` | `data/raw/social/youtube/yt10_search/steam_cleaner_page_001.json` |

These entries freeze request intent only; they do not execute requests.

## 6. Request Budget

| Request | Maximum calls |
|---|---:|
| TT-15 | 1 |
| TT-17 | 1 |
| IG-12 | 1 |
| YT-10 | 1 |
| **Total** | **4** |

No retry and no pagination are permitted in the P0 execution budget.

## 7. Execution Gate

| Gate | Result | Evidence |
|---|---|---|
| Recursive Raw Git safety | `PASS` | Existing Amazon and future Social Raw JSON paths resolve to ignore rules; `.gitkeep` exceptions are preserved. |
| Provider base URL | `PASS` | Resolved as `https://api.scrapecreators.com` from migrated runtime evidence. |
| Authentication header | `PASS` | Resolved as `x-api-key` from migrated runtime evidence. |
| Credential availability | `PASS` | `SCRAPE_CREATORS_API_KEY=True`. |

**Final execution gate:** `EXECUTION_PREFLIGHT_PASS`

**Blocking condition:** `NONE`

## Preflight Recheck

- Previous status: `BLOCKED`
- Previous blocker: `CREDENTIAL_NOT_CONFIGURED`
- Credential availability after local configuration: `YES`
- No credential value recorded
- No API request executed
- Final execution preflight: `PASS`
