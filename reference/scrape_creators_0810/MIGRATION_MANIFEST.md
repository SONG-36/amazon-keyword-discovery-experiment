# Scrape Creators 0810 Evidence Migration Manifest V0.1

## 1. Purpose

- Source project: `/Volumes/projects/andy/0810/scrape-creators-provider-lab`
- Target project: `/Volumes/projects/andy/0821/amazon-keyword-discovery-experiment`
- Migration phase: Phase 1 — Multi-source Market Data Reconnaissance, source evidence audit only.
- Scope: reuse existing Runtime Evidence for the selected TikTok, Instagram, and YouTube endpoints.
- This audit made no API request and does not authorize an API re-run.
- This audit covers evidence reuse only; it does not reuse source code, business algorithms, tests, or implementation.
- No source evidence is copied by this manifest.

## 2. Source Project Resolution

`OLD_PROJECT_ROOT=/Volumes/projects/andy/0810/scrape-creators-provider-lab`

The source project was uniquely resolved from actual file structure under `/Volumes/projects/andy/0810`, not from its directory name alone. Detection evidence:

- all three authoritative documents exist under `docs/`;
- `research/runtime/results/` exists and contains the TT, IG, and YT endpoint families;
- the selected endpoint directories and the final paths cited by Runtime Calibration exist;
- no second project under `/Volumes/projects/andy/0810` was found with the same authoritative-document and runtime-result signature.

Source repository state observed during audit:

- Git branch: `main`
- HEAD: `1b1c35f22f5e3da743171e84e9d2a429409e30f7`
- HEAD subject: `docs: freeze l0 runtime calibration handoff`
- Working tree: clean when inspected.

The source project was inspected read-only. No old file was modified, moved, or copied.

## 3. Authoritative Document Inventory

| Document | Actual Path | Relative Path | Exists | Size | Modified Time | Role | Referenced By Another Authoritative Document |
|---|---|---|---:|---:|---|---|---|
| `01_97_API_资产总表.md` | `/Volumes/projects/andy/0810/scrape-creators-provider-lab/docs/01_97_API_资产总表.md` | `docs/01_97_API_资产总表.md` | YES | 204,886 bytes | 2026-08-10 12:07:30 +0800 | 97-endpoint master inventory and pre-runtime endpoint contract/source-of-truth | YES — declared as Source of Truth by `05` |
| `05_97 API L0 Candidate Classification.md` | `/Volumes/projects/andy/0810/scrape-creators-provider-lab/docs/05_97 API L0 Candidate Classification.md` | `docs/05_97 API L0 Candidate Classification.md` | YES | 46,314 bytes | 2026-08-12 15:37:35 +0800 | Candidate classification, preserved boundaries, L0 Runtime Calibration statuses, and final evidence references | NO authoritative cross-reference observed |
| `08_97_API_RUNTIME_SMOKE_RESULTS.md` | `/Volumes/projects/andy/0810/scrape-creators-provider-lab/docs/08_97_API_RUNTIME_SMOKE_RESULTS.md` | `docs/08_97_API_RUNTIME_SMOKE_RESULTS.md` | YES | 50,177 bytes | 2026-08-12 10:02:33 +0800 | Runtime smoke history, ledgers, recoveries, and final exceptions | YES — referenced by `05` for final exceptions |

All three required authoritative documents were found. For the selected 18 endpoints, `05` is the controlling source for the final Runtime Calibration evidence path; no later-looking attempt was substituted.

## 4. Selected Endpoint Scope

| Platform | Endpoint ID | Endpoint |
|---|---|---|
| TikTok | TT-06 | Video Info |
| TikTok | TT-07 | Transcript |
| TikTok | TT-10 | Comments |
| TikTok | TT-15 | Search Suggestions |
| TikTok | TT-17 | Search by Keyword |
| TikTok | TT-18 | Top Search |
| TikTok | TT-22 | Trending Feed |
| Instagram | IG-06 | Post/Reel Info |
| Instagram | IG-07 | Transcript |
| Instagram | IG-09 | Popular Search |
| Instagram | IG-12 | Search Reels |
| Instagram | IG-14 | Trending Reels |
| Instagram | IG-15 | Comments |
| YouTube | YT-07 | Video/Short Details |
| YouTube | YT-08 | Transcript |
| YouTube | YT-10 | Search |
| YouTube | YT-11 | Comments |
| YouTube | YT-14 | Trending Shorts |

TikTok Shop, Facebook, Reddit, Pinterest, Google, Amazon, Ads, and all other endpoints are outside this manifest. `SHOP-01` and `SHOP-04` are not included.

## 5. Runtime Evidence Resolution

`Raw` means either response data embedded in the final `bru-run.json` or a raw artifact explicitly linked by the final summary. An unrelated `responses_raw/<ID>/response.json` was not promoted when the controlling summary did not reference it. `Warnings` refers to an error/warning evidence artifact or non-null runtime error, not the separate sensitive-data review status.

| Endpoint ID | Endpoint | Platform | Old Runtime Status | Referenced Evidence | Resolved Attempt | Evidence Exists | Summary | Raw | Request/Input | Metadata | Warnings | Sensitive Status | Migration Recommendation |
|---|---|---|---|---|---|---:|---:|---|---|---:|---:|---|---|
| TT-06 | Video Info | TikTok | CONFIRMED | `research/runtime/results/TT-06/attempt-001/summary.json` | `attempt-001` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| TT-07 | Transcript | TikTok | CONFIRMED | `research/runtime/results/TT-07/attempt-001/summary.json` | `attempt-001` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | NO SENSITIVE DATA OBSERVED | READY_TO_COPY |
| TT-10 | Comments | TikTok | CONFIRMED | `research/runtime/results/TT-10/attempt-001/summary.json` | `attempt-001` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| TT-15 | Search Suggestions | TikTok | CONFIRMED | `research/runtime/results/TT-15/summary.json` | root result; no attempt directory | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | NO SENSITIVE DATA OBSERVED | READY_TO_COPY |
| TT-17 | Search by Keyword | TikTok | CONFIRMED | `research/runtime/results/TT-17/attempt-001/summary.json` | `attempt-001` | YES | YES | YES — explicitly linked | YES — referenced request file | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| TT-18 | Top Search | TikTok | CONFIRMED | `research/runtime/results/TT-18/summary.json` | root result; no attempt directory | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| TT-22 | Trending Feed | TikTok | CONFIRMED | `research/runtime/results/TT-22/attempt-001/summary.json` | `attempt-001` | YES | YES | YES — explicitly linked | NO — final summary has `request_file: null` | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| IG-06 | Post/Reel Info | Instagram | CONFIRMED | `research/runtime/results/IG-06/attempt-003/summary.json` | `attempt-003` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| IG-07 | Transcript | Instagram | CONFIRMED | `research/runtime/results/IG-07/attempt-003/summary.json` | `attempt-003` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | NO SENSITIVE DATA OBSERVED | READY_TO_COPY |
| IG-09 | Popular Search | Instagram | CONFIRMED | `research/runtime/results/IG-09/summary.json` | root result; no attempt directory | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | NO SENSITIVE DATA OBSERVED | READY_TO_COPY |
| IG-12 | Search Reels | Instagram | CONFIRMED | `research/runtime/results/IG-12/summary.json` | root result; no attempt directory | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| IG-14 | Trending Reels | Instagram | CONFIRMED | `research/runtime/results/IG-14/attempt-001/summary.json` | `attempt-001` | YES | YES | YES — explicitly linked | NO — final summary has `request_file: null` | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| IG-15 | Comments | Instagram | CONFIRMED | `research/runtime/results/IG-15/attempt-003/summary.json` | `attempt-003` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| YT-07 | Video/Short Details | YouTube | CONFIRMED | `research/runtime/results/YT-07/attempt-003/summary.json` | `attempt-003` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | SENSITIVE_REVIEW_REQUIRED | HOLD_FOR_REVIEW |
| YT-08 | Transcript | YouTube | CONFIRMED | `research/runtime/results/YT-08/attempt-002/summary.json` | `attempt-002` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | NO SENSITIVE DATA OBSERVED | READY_TO_COPY |
| YT-10 | Search | YouTube | CONFIRMED | `research/runtime/results/YT-10/attempt-004/summary.json` | `attempt-004` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | NO SENSITIVE DATA OBSERVED | READY_TO_COPY |
| YT-11 | Comments | YouTube | CONFIRMED | `research/runtime/results/YT-11/attempt-003/summary.json` | `attempt-003` | YES | YES | YES — embedded | YES — embedded + referenced request file | YES | NO | NO SENSITIVE DATA OBSERVED | READY_TO_COPY |
| YT-14 | Trending Shorts | YouTube | CONFIRMED | `research/runtime/results/YT-14/attempt-001/summary.json` | `attempt-001` | YES | YES | YES — explicitly linked | NO — final summary has `request_file: null` | YES | NO | NO SENSITIVE DATA OBSERVED | HOLD_FOR_REVIEW |

Resolution result: 18 / 18 final paths exist, 18 / 18 summaries exist, and 18 / 18 have identifiable raw-response evidence. No `PATH_MISMATCH` was observed.

## 6. Evidence Package Detail

### TT-06

- Old role: Content Supply + Public Performance; `CONTENT / GET_DETAIL`.
- Old boundary: Public detail and performance fields cannot prove conversion or creative causality.
- Current business mapping: ③ 社交内容辅助.
- Final evidence reference: `research/runtime/results/TT-06/attempt-001/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/TT-06/attempt-001`.
- Attempt: `attempt-001`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/TT-06/attempt-001/bru-run.json` | `.json` | 109,457 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/TT-06/attempt-001/summary.json` | `.json` | 294 bytes | SUMMARY |

- Referenced request file exists: `bruno/TikTok/TT-06 Video Info.yml`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for URL query keys `refresh_token`, `x-expires`, and `x-signature`. The response key `author.secret` was observed only as numeric flag `0` and is not classified as a credential.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: Package identity and final attempt are clear; review or redact signed/tokenized media URLs before any future copy.

### TT-07

- Old role: Content Expression; `TRANSCRIPT / GET_TRANSCRIPT`.
- Old boundary: Transcript text is not an absolute ground truth of the original speech.
- Current business mapping: ③ 社交内容.
- Final evidence reference: `research/runtime/results/TT-07/attempt-001/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/TT-07/attempt-001`.
- Attempt: `attempt-001`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/TT-07/attempt-001/bru-run.json` | `.json` | 3,119 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/TT-07/attempt-001/summary.json` | `.json` | 293 bytes | SUMMARY |

- Referenced request file exists: `bruno/TikTok/TT-07 Transcript.yml`.
- Sensitive audit: NO SENSITIVE DATA OBSERVED in the scoped static inspection.
- Recommendation: READY_TO_COPY.
- Notes: No error/warning artifact; package identity is clear.

### TT-10

- Old role: Consumer Voice; `COMMENT / LIST`.
- Old boundary: Public comment samples do not represent all consumers.
- Current business mapping: ④ 用户反馈.
- Final evidence reference: `research/runtime/results/TT-10/attempt-001/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/TT-10/attempt-001`.
- Attempt: `attempt-001`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/TT-10/attempt-001/bru-run.json` | `.json` | 115,716 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/TT-10/attempt-001/summary.json` | `.json` | 292 bytes | SUMMARY |

- Referenced request file exists: `bruno/TikTok/TT-10 Comments.yml`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for URL query keys `refresh_token`, `x-expires`, and `x-signature`.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: Review or redact signed/tokenized media URLs before any future copy.

### TT-15

- Old role: Context / Discovery; `QUERY / SUGGEST`.
- Old boundary: Suggestions do not prove search volume or purchase demand.
- Current business mapping: ① 搜索需求.
- Final evidence reference: `research/runtime/results/TT-15/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/TT-15`.
- Attempt: root result; no attempt directory; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/TT-15/bru-run.json` | `.json` | 3,715 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/TT-15/summary.json` | `.json` | 300 bytes | SUMMARY |

- Referenced request file exists: `bruno/TikTok/TT-15 Search Suggestions.yml`.
- Sensitive audit: NO SENSITIVE DATA OBSERVED in the scoped static inspection.
- Recommendation: READY_TO_COPY.
- Notes: Root-level result is the exact path selected by Runtime Calibration; it was not replaced with an attempt directory.

### TT-17

- Old role: Content Supply; `CONTENT / SEARCH`.
- Old boundary: The search sample does not represent the complete market.
- Current business mapping: ① 搜索发现 + ③ 社交内容.
- Final evidence reference: `research/runtime/results/TT-17/attempt-001/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/TT-17/attempt-001`.
- Attempt: `attempt-001`; legacy pre-runner evidence; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `summary.json` | `research/runtime/results/TT-17/attempt-001/summary.json` | `.json` | 607 bytes | SUMMARY, METADATA |

- Explicitly linked raw artifact: `research/runtime/responses_raw/TT-17/response.json` (2,548,351 bytes, `.json`, RAW_RESPONSE); it exists.
- Referenced request file exists: `bruno/TikTok/TT-17 Search by Keyword.yml`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for linked raw-response URL query keys `refresh_token`, `sign`, `x-expires`, and `x-signature`. The repeated `author.secret` response field is numeric flag `0`, not classified as a credential.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: Legacy provenance is explicit and no `bru-run.json` is expected. The search sample must not be interpreted as complete market coverage.

### TT-18

- Old role: Content Supply; `CONTENT / SEARCH`.
- Old boundary: The meaning and coverage of “Top” ranking are unknown.
- Current business mapping: ① 搜索 / 热门发现候选.
- Final evidence reference: `research/runtime/results/TT-18/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/TT-18`.
- Attempt: root result; no attempt directory; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/TT-18/bru-run.json` | `.json` | 1,889,909 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/TT-18/summary.json` | `.json` | 297 bytes | SUMMARY |

- Referenced request file exists: `bruno/TikTok/TT-18 Top Search.yml`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for URL query keys `refresh_token`, `x-expires`, and `x-signature`. The repeated `author.secret` response field is numeric flag `0`, not classified as a credential.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: “Top” is not treated as search volume, an official fixed ranking, purchase demand, GMV, or conversion.

### TT-22

- Old role: Content Supply; `CONTENT / TREND`.
- Old boundary: The feed is not guaranteed to be globally uniform, non-personalized, or based on a fixed window.
- Current business mapping: ③ 社交内容趋势候选.
- Final evidence reference: `research/runtime/results/TT-22/attempt-001/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/TT-22/attempt-001`.
- Attempt: `attempt-001`; legacy pre-runner evidence; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `summary.json` | `research/runtime/results/TT-22/attempt-001/summary.json` | `.json` | 594 bytes | SUMMARY, METADATA |

- Explicitly linked raw artifact: `research/runtime/responses_raw/TT-22/response.json` (234,551 bytes, `.json`, RAW_RESPONSE); it exists.
- Request/input evidence: not linked; the final summary has `request_file: null`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for linked raw-response URL query keys `refresh_token`, `x-expires`, and `x-signature`.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: The summary's `endpoint_name` value is `CONFIRMED`, not the actual endpoint name. Preserve the legacy provenance but review metadata and missing request provenance before copy.

### IG-06

- Old role: Content Supply + Public Performance; `CONTENT / GET_DETAIL`.
- Old boundary: Public metrics do not prove conversion, and view-count semantics have known limitations.
- Current business mapping: ③ 社交内容辅助.
- Final evidence reference: `research/runtime/results/IG-06/attempt-003/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/IG-06/attempt-003`.
- Attempt: `attempt-003`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/IG-06/attempt-003/bru-run.json` | `.json` | 87,329 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/IG-06/attempt-003/summary.json` | `.json` | 301 bytes | SUMMARY |

- Referenced request file exists: `bruno/Instagram/IG-06 Post-Reel Info.yml`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for tokenized/signed-looking CDN URL query keys including `ig_cache_key`, `_nc_ohc`, `oh`, and `oe`.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: Static inspection cannot establish whether the CDN URLs are private; review or replace them before copy.

### IG-07

- Old role: Content Expression; `TRANSCRIPT / GET_TRANSCRIPT`.
- Old boundary: AI transcription can contain errors and has duration limits.
- Current business mapping: ③ 社交内容.
- Final evidence reference: `research/runtime/results/IG-07/attempt-003/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/IG-07/attempt-003`.
- Attempt: `attempt-003`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/IG-07/attempt-003/bru-run.json` | `.json` | 2,379 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/IG-07/attempt-003/summary.json` | `.json` | 296 bytes | SUMMARY |

- Referenced request file exists: `bruno/Instagram/IG-07 Transcript.yml`.
- Sensitive audit: NO SENSITIVE DATA OBSERVED in the scoped static inspection.
- Recommendation: READY_TO_COPY.
- Notes: Transcript evidence must retain the old accuracy and duration boundary.

### IG-09

- Old role: Content Supply; `CONTENT / SEARCH`.
- Old boundary: Curated Popular results do not represent the full market.
- Current business mapping: ③ 热门内容发现.
- Final evidence reference: `research/runtime/results/IG-09/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/IG-09`.
- Attempt: root result; no attempt directory; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/IG-09/bru-run.json` | `.json` | 2,139 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/IG-09/summary.json` | `.json` | 299 bytes | SUMMARY |

- Referenced request file exists: `bruno/Instagram/IG-09 Popular Search.yml`.
- Sensitive audit: NO SENSITIVE DATA OBSERVED in the scoped static inspection.
- Recommendation: READY_TO_COPY.
- Notes: Root-level result is the exact Runtime Calibration reference.

### IG-12

- Old role: Content Supply; `CONTENT / SEARCH`.
- Old boundary: Google-indexed Reels are not equivalent to complete Instagram-native search results.
- Current business mapping: ③ 社交内容搜索.
- Final evidence reference: `research/runtime/results/IG-12/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/IG-12`.
- Attempt: root result; no attempt directory; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/IG-12/bru-run.json` | `.json` | 80,710 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/IG-12/summary.json` | `.json` | 299 bytes | SUMMARY |

- Referenced request file exists: `bruno/Instagram/IG-12 Search Reels.yml`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for tokenized/signed-looking CDN URL query keys including `ig_cache_key`, `_nc_ohc`, `oh`, and `oe`.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: The Google-indexed boundary is mandatory and must not be upgraded to Instagram-native full-search coverage.

### IG-14

- Old role: Content Supply; `CONTENT / TREND`.
- Old boundary: Duplicates, ordering, and the trend window may vary.
- Current business mapping: ③ 社交内容趋势.
- Final evidence reference: `research/runtime/results/IG-14/attempt-001/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/IG-14/attempt-001`.
- Attempt: `attempt-001`; legacy pre-runner evidence; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `summary.json` | `research/runtime/results/IG-14/attempt-001/summary.json` | `.json` | 594 bytes | SUMMARY, METADATA |

- Explicitly linked raw artifact: `research/runtime/responses_raw/IG-14/response.json` (478,128 bytes, `.json`, RAW_RESPONSE); it exists.
- Request/input evidence: not linked; the final summary has `request_file: null`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for tokenized/signed-looking CDN URL query keys including `ig_cache_key`, `_nc_ohc`, `oh`, and `oe`.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: The summary's `endpoint_name` value is `CONFIRMED`, not the actual endpoint name. Review metadata, missing request provenance, and CDN URLs before copy.

### IG-15

- Old role: Consumer Voice; `COMMENT / LIST`.
- Old boundary: The response does not guarantee the complete comment population; the Provider has explicitly indicated a relatively high error rate.
- Current business mapping: ④ 用户反馈.
- Final evidence reference: `research/runtime/results/IG-15/attempt-003/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/IG-15/attempt-003`.
- Attempt: `attempt-003`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/IG-15/attempt-003/bru-run.json` | `.json` | 17,915 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/IG-15/attempt-003/summary.json` | `.json` | 295 bytes | SUMMARY |

- Referenced request file exists: `bruno/Instagram/IG-15 Comments.yml`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for signed-looking CDN URL query keys including `_nc_ohc`, `oh`, and `oe`.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: Provider reliability and completeness boundaries must remain attached to any future reuse.

### YT-07

- Old role: Content Supply + Public Performance; `CONTENT / GET_DETAIL`.
- Old boundary: Public detail and performance fields do not prove conversion or creative causality.
- Current business mapping: ③ 社交内容辅助.
- Final evidence reference: `research/runtime/results/YT-07/attempt-003/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/YT-07/attempt-003`.
- Attempt: `attempt-003`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/YT-07/attempt-003/bru-run.json` | `.json` | 23,153 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/YT-07/attempt-003/summary.json` | `.json` | 304 bytes | SUMMARY |

- Referenced request file exists: `bruno/YouTube/YT-07 Video-Short Details.yml`.
- Sensitive audit: SENSITIVE_REVIEW_REQUIRED for signed media URL query keys `expire`, `ip`, `key`, and `signature`.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: Static inspection cannot establish whether the signed media URL is private; review or replace it before copy.

### YT-08

- Old role: Content Expression; `TRANSCRIPT / GET_TRANSCRIPT`.
- Old boundary: Captions/transcripts are not guaranteed to be absolutely accurate or complete.
- Current business mapping: ③ 社交内容.
- Final evidence reference: `research/runtime/results/YT-08/attempt-002/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/YT-08/attempt-002`.
- Attempt: `attempt-002`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/YT-08/attempt-002/bru-run.json` | `.json` | 2,076 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/YT-08/attempt-002/summary.json` | `.json` | 293 bytes | SUMMARY |

- Referenced request file exists: `bruno/YouTube/YT-08 Transcript.yml`.
- Sensitive audit: NO SENSITIVE DATA OBSERVED in the scoped static inspection.
- Recommendation: READY_TO_COPY.
- Notes: Preserve the old accuracy and completeness boundary.

### YT-10

- Old role: Context / Discovery + Content Supply; `MIXED / SEARCH`.
- Old boundary: Coverage and ranking across multiple result types are unknown.
- Current business mapping: ③ 内容发现.
- Final evidence reference: `research/runtime/results/YT-10/attempt-004/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/YT-10/attempt-004`.
- Attempt: `attempt-004`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/YT-10/attempt-004/bru-run.json` | `.json` | 50,788 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/YT-10/attempt-004/summary.json` | `.json` | 291 bytes | SUMMARY |

- Referenced request file exists: `bruno/YouTube/YT-10 Search.yml`.
- Sensitive audit: NO SENSITIVE DATA OBSERVED in the scoped static inspection.
- Recommendation: READY_TO_COPY.
- Notes: Runtime Calibration classifies this response as `MIXED`; videos, channels, playlists, Shorts, shelves, and lives are not assumed complete or stably ranked.

### YT-11

- Old role: Consumer Voice; `COMMENT / LIST`.
- Old boundary: The Provider has an explicit maximum number of comments it can scrape; the response is not a complete comment population.
- Current business mapping: ④ 用户反馈.
- Final evidence reference: `research/runtime/results/YT-11/attempt-003/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/YT-11/attempt-003`.
- Attempt: `attempt-003`; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `bru-run.json` | `research/runtime/results/YT-11/attempt-003/bru-run.json` | `.json` | 25,859 bytes | REQUEST, RAW_RESPONSE, METADATA |
  | `summary.json` | `research/runtime/results/YT-11/attempt-003/summary.json` | `.json` | 293 bytes | SUMMARY |

- Referenced request file exists: `bruno/YouTube/YT-11 Comments.yml`.
- Sensitive audit: NO SENSITIVE DATA OBSERVED in the scoped static inspection.
- Recommendation: READY_TO_COPY.
- Notes: The Provider quantity cap must remain explicit in any future use.

### YT-14

- Old role: Content Supply; `CONTENT / TREND`.
- Old boundary: The endpoint does not guarantee a fixed chart or a complete population.
- Current business mapping: ③ 社交内容趋势.
- Final evidence reference: `research/runtime/results/YT-14/attempt-001/summary.json`.
- Resolved absolute evidence directory: `/Volumes/projects/andy/0810/scrape-creators-provider-lab/research/runtime/results/YT-14/attempt-001`.
- Attempt: `attempt-001`; legacy pre-runner evidence; runtime payload reports `SUCCESS`, HTTP 200.
- Files:

  | File | Relative Path | Extension | Size | Role |
  |---|---|---|---:|---|
  | `summary.json` | `research/runtime/results/YT-14/attempt-001/summary.json` | `.json` | 593 bytes | SUMMARY, METADATA |

- Explicitly linked raw artifact: `research/runtime/responses_raw/YT-14/response.json` (94,570 bytes, `.json`, RAW_RESPONSE); it exists.
- Request/input evidence: not linked; the final summary has `request_file: null`.
- Sensitive audit: NO SENSITIVE DATA OBSERVED in the scoped static inspection.
- Recommendation: HOLD_FOR_REVIEW.
- Notes: The summary's `endpoint_name` value is `CONFIRMED`, not the actual endpoint name. Review metadata and missing request provenance before copy.

## 7. Sensitive Data Findings

No API key, Authorization header, Bearer token, Cookie, session token, password, private credential, or actual secret value was observed in the scoped final evidence packages. The following URL fields require review because static inspection cannot establish whether the signed/tokenized media URLs are private. No URL value or token value is reproduced here.

| File | Field/Key | Type | Action Required |
|---|---|---|---|
| `research/runtime/results/TT-06/attempt-001/bru-run.json` | URL query: `refresh_token`, `x-expires`, `x-signature` | SIGNED_MEDIA_URL_PARAMETERS | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/results/TT-10/attempt-001/bru-run.json` | URL query: `refresh_token`, `x-expires`, `x-signature` | SIGNED_MEDIA_URL_PARAMETERS | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/responses_raw/TT-17/response.json` | URL query: `refresh_token`, `sign`, `x-expires`, `x-signature` | SIGNED_MEDIA_URL_PARAMETERS | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/results/TT-18/bru-run.json` | URL query: `refresh_token`, `x-expires`, `x-signature` | SIGNED_MEDIA_URL_PARAMETERS | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/responses_raw/TT-22/response.json` | URL query: `refresh_token`, `x-expires`, `x-signature` | SIGNED_MEDIA_URL_PARAMETERS | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/results/IG-06/attempt-003/bru-run.json` | URL query: `ig_cache_key`, `_nc_ohc`, `oh`, `oe` | SIGNED_CDN_URL_PARAMETERS_UNCERTAIN | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/results/IG-12/bru-run.json` | URL query: `ig_cache_key`, `_nc_ohc`, `oh`, `oe` | SIGNED_CDN_URL_PARAMETERS_UNCERTAIN | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/responses_raw/IG-14/response.json` | URL query: `ig_cache_key`, `_nc_ohc`, `oh`, `oe` | SIGNED_CDN_URL_PARAMETERS_UNCERTAIN | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/results/IG-15/attempt-003/bru-run.json` | URL query: `_nc_ohc`, `oh`, `oe` | SIGNED_CDN_URL_PARAMETERS_UNCERTAIN | Review privacy; redact or replace URL fields before copy if access-bearing |
| `research/runtime/results/YT-07/attempt-003/bru-run.json` | URL query: `expire`, `ip`, `key`, `signature` | SIGNED_MEDIA_URL_PARAMETERS | Review privacy; redact or replace URL fields before copy if access-bearing |

These findings are `SENSITIVE_REVIEW_REQUIRED`, not confirmation that a credential is present. This was a scoped static audit, not a comprehensive security certification.

## 8. Migration Readiness Summary

| Recommendation | Count |
|---|---:|
| READY_TO_COPY | 7 |
| COPY_WITH_REDACTION | 0 |
| HOLD_FOR_REVIEW | 11 |
| MISSING_EVIDENCE | 0 |
| NOT_RECOMMENDED | 0 |
| Total | 18 |

`HOLD_FOR_REVIEW` covers unresolved signed/tokenized URL sensitivity and/or legacy package metadata/request-provenance ambiguity. It does not negate the old `CONFIRMED` Runtime Calibration status.

## 9. Proposed Destination Layout

Proposal only; these directories are not created in this round:

```text
reference/scrape_creators_0810/
├── docs/
├── runtime/
│   ├── TT-06/
│   ├── TT-07/
│   ├── TT-10/
│   ├── TT-15/
│   ├── TT-17/
│   ├── TT-18/
│   ├── TT-22/
│   ├── IG-06/
│   ├── IG-07/
│   ├── IG-09/
│   ├── IG-12/
│   ├── IG-14/
│   ├── IG-15/
│   ├── YT-07/
│   ├── YT-08/
│   ├── YT-10/
│   ├── YT-11/
│   └── YT-14/
└── MIGRATION_MANIFEST.md
```

A future runtime import should retain Endpoint ID and final-attempt structure. Root-level evidence selected by the old Runtime Calibration should remain explicitly labeled as root-level rather than assigned an invented attempt ID.

## 10. Explicit Non-Migration Scope

NOT MIGRATED IN THIS ROUND:

- old source code
- tests
- virtual environments
- `.env`
- `.git`
- API credentials
- unrelated 79 endpoints
- duplicate failed attempts
- temporary scripts
- caches
- build artifacts
- authoritative source documents
- any Runtime Evidence package

No Cleaning, NLP, data transformation, business algorithm work, or implementation migration was performed.

## 11. Next Decision Gate

After Manifest review:
decide which READY_TO_COPY / COPY_WITH_REDACTION packages
will be imported into the current experiment.
