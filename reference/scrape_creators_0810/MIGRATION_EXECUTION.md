# Scrape Creators 0810 Controlled Migration Execution V0.1

## 1. Purpose

- Reuse frozen Scrape Creators Runtime Evidence in the current project.
- No API was rerun and no API credits were consumed.
- The source repository was treated as read-only.
- All copies and target-only redactions are confined to the current project.
- No business analysis, Cleaning, NLP, Keyword Ranking, or cross-platform analysis was performed.

## 2. Source Freeze

- SOURCE_PROJECT: `/Volumes/projects/andy/0810/scrape-creators-provider-lab`
- Branch: `main`
- HEAD: `1b1c35f22f5e3da743171e84e9d2a429409e30f7`
- Source worktree status at preflight: clean.

## 3. Imported Authoritative Documents

| File | Source SHA256 | Target SHA256 | Match |
|---|---|---|---|
| `01_97_API_资产总表.md` | `35731302e7f6dd5f82e29befe0eb3baef3ae5705ec0f7a0abed2b78b16d82fa0` | `35731302e7f6dd5f82e29befe0eb3baef3ae5705ec0f7a0abed2b78b16d82fa0` | YES |
| `05_97 API L0 Candidate Classification.md` | `60d208ed9c8eda3f86c29106220a3c853bc2f0911052cc3cace91018a3a4f1b5` | `60d208ed9c8eda3f86c29106220a3c853bc2f0911052cc3cace91018a3a4f1b5` | YES |
| `08_97_API_RUNTIME_SMOKE_RESULTS.md` | `c8c072baedd5cf85f3d6046ce96f0ef57eee5cc30eb56284173169943873ca2f` | `c8c072baedd5cf85f3d6046ce96f0ef57eee5cc30eb56284173169943873ca2f` | YES |

## 4. Imported Endpoint Scope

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

## 5. Migration Outcome

| Endpoint | Recommendation | Source Evidence | Target Directory | Redaction Applied | Replacement Count | Provenance Note | Verification Result |
|---|---|---|---|---|---:|---|---|
| TT-06 | COPY_WITH_REDACTION | `research/runtime/results/TT-06/attempt-001/summary.json` + `research/runtime/results/TT-06/attempt-001/bru-run.json` | `runtime/TT-06/` | YES | 48 | NO | PASS |
| TT-07 | READY_TO_COPY | `research/runtime/results/TT-07/attempt-001/summary.json` + `research/runtime/results/TT-07/attempt-001/bru-run.json` | `runtime/TT-07/` | NO | 0 | NO | PASS |
| TT-10 | COPY_WITH_REDACTION | `research/runtime/results/TT-10/attempt-001/summary.json` + `research/runtime/results/TT-10/attempt-001/bru-run.json` | `runtime/TT-10/` | YES | 60 | NO | PASS |
| TT-15 | READY_TO_COPY | `research/runtime/results/TT-15/summary.json` + `research/runtime/results/TT-15/bru-run.json` | `runtime/TT-15/` | NO | 0 | NO | PASS |
| TT-17 | COPY_WITH_REDACTION | `research/runtime/results/TT-17/attempt-001/summary.json` + `research/runtime/responses_raw/TT-17/response.json` | `runtime/TT-17/` | YES | 1875 | NO | PASS |
| TT-18 | COPY_WITH_REDACTION | `research/runtime/results/TT-18/summary.json` + `research/runtime/results/TT-18/bru-run.json` | `runtime/TT-18/` | YES | 1466 | NO | PASS |
| TT-22 | COPY_WITH_REDACTION | `research/runtime/results/TT-22/attempt-001/summary.json` + `research/runtime/responses_raw/TT-22/response.json` | `runtime/TT-22/` | YES | 270 | YES | PASS |
| IG-06 | COPY_WITH_REDACTION | `research/runtime/results/IG-06/attempt-003/summary.json` + `research/runtime/results/IG-06/attempt-003/bru-run.json` | `runtime/IG-06/` | YES | 43 | NO | PASS |
| IG-07 | READY_TO_COPY | `research/runtime/results/IG-07/attempt-003/summary.json` + `research/runtime/results/IG-07/attempt-003/bru-run.json` | `runtime/IG-07/` | NO | 0 | NO | PASS |
| IG-09 | READY_TO_COPY | `research/runtime/results/IG-09/summary.json` + `research/runtime/results/IG-09/bru-run.json` | `runtime/IG-09/` | NO | 0 | NO | PASS |
| IG-12 | COPY_WITH_REDACTION | `research/runtime/results/IG-12/summary.json` + `research/runtime/results/IG-12/bru-run.json` | `runtime/IG-12/` | YES | 73 | NO | PASS |
| IG-14 | COPY_WITH_REDACTION | `research/runtime/results/IG-14/attempt-001/summary.json` + `research/runtime/responses_raw/IG-14/response.json` | `runtime/IG-14/` | YES | 585 | YES | PASS |
| IG-15 | COPY_WITH_REDACTION | `research/runtime/results/IG-15/attempt-003/summary.json` + `research/runtime/results/IG-15/attempt-003/bru-run.json` | `runtime/IG-15/` | YES | 15 | NO | PASS |
| YT-07 | COPY_WITH_REDACTION | `research/runtime/results/YT-07/attempt-003/summary.json` + `research/runtime/results/YT-07/attempt-003/bru-run.json` | `runtime/YT-07/` | YES | 1 | NO | PASS |
| YT-08 | READY_TO_COPY | `research/runtime/results/YT-08/attempt-002/summary.json` + `research/runtime/results/YT-08/attempt-002/bru-run.json` | `runtime/YT-08/` | NO | 0 | NO | PASS |
| YT-10 | READY_TO_COPY | `research/runtime/results/YT-10/attempt-004/summary.json` + `research/runtime/results/YT-10/attempt-004/bru-run.json` | `runtime/YT-10/` | NO | 0 | NO | PASS |
| YT-11 | READY_TO_COPY | `research/runtime/results/YT-11/attempt-003/summary.json` + `research/runtime/results/YT-11/attempt-003/bru-run.json` | `runtime/YT-11/` | NO | 0 | NO | PASS |
| YT-14 | READY_TO_COPY | `research/runtime/results/YT-14/attempt-001/summary.json` + `research/runtime/responses_raw/YT-14/response.json` | `runtime/YT-14/` | NO | 0 | YES | PASS |

## 6. Sanitization Summary

- Total redacted packages: 10
- Total URL values replaced: 4436
- TikTok URL values replaced: 3719
- Instagram URL values replaced: 716
- YouTube URL values replaced: 1
- No original URL or signed parameter value is recorded in this execution record.

## 7. Provenance Notes

- `runtime/TT-22/PROVENANCE_NOTE.md`
- `runtime/IG-14/PROVENANCE_NOTE.md`
- `runtime/YT-14/PROVENANCE_NOTE.md`

These notes document legacy `request_file` and `endpoint_name` limitations without rewriting source evidence.

## 8. Integrity Verification

- READY byte-identical packages: 8
- Redacted packages: 10
- Non-URL unexpected changes: 0
- Sensitive scan result: PASS
- Object keys, array lengths, array order, and all non-redacted scalar values were preserved.

## 9. Explicit Non-Migration Scope

Not migrated:

- source code
- tests
- `.venv`
- `.env`
- `.git`
- unrelated endpoints
- failed attempts
- caches
- temporary scripts
- API credentials

## 10. Current State

18 / 18 selected evidence packages imported.

## 11. Next Decision Gate

After controlled migration review,
the next phase may perform a current-business
TikTok / Instagram / YouTube evidence re-audit
against the four-signal framework.
