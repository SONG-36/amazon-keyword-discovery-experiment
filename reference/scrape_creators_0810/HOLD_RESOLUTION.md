# Scrape Creators 0810 HOLD Resolution V0.1

## 1. Purpose

This record resolves the 11 packages classified as `HOLD_FOR_REVIEW` by `MIGRATION_MANIFEST.md`.

- Source project: `/Volumes/projects/andy/0810/scrape-creators-provider-lab`
- Target project: `/Volumes/projects/andy/0821/amazon-keyword-discovery-experiment`
- Audit mode: read-only source evidence review.
- Scope: migration decision only.
- No evidence was copied.
- No redaction was executed.
- No source evidence or authoritative document was modified.
- `MIGRATION_MANIFEST.md` remains the unchanged first-stage audit record.

## 2. Resolution Policy

### Signed URL policy

A full URL value may be replaced in a future migration copy when all of the following are true:

- the value is an avatar, thumbnail, cover, image, video, audio, caption-download, media, or CDN resource URL;
- its query contains a signature, expiry, tokenized-access, cache, or comparable access parameter;
- the URL value itself is not required for the four current business-signal categories;
- replacing the URL leaves the surrounding object and non-URL business fields intact; and
- the same package contains no confirmed API credential or other unresolved secret.

The audit does not attempt to prove whether a signed URL remains valid. A token-like word is not treated as a credential without regard to its actual structure. In particular, TikTok `author.secret` is a numeric response flag in the inspected evidence, and `author.signature` is public profile-signature text; neither is an API credential. `is_audio_url_with_cookie` is a response flag, not a Cookie value.

### Redaction placeholder policy

Only these placeholders are proposed:

- `<REDACTED_SIGNED_MEDIA_URL>` for signed avatar, cover, thumbnail, image, video, audio, or caption-download URL values;
- `<REDACTED_SIGNED_CDN_URL>` for signed Instagram CDN URL values;
- `<REDACTED_SIGNED_URL>` only if a future migration cannot reliably distinguish media from CDN.

The JSON key, object, array position, and all sibling business fields must be preserved. The entire URL value must be replaced; removing only its query string is insufficient.

### Provenance-note policy

When frozen evidence establishes endpoint identity but a legacy summary has `request_file: null` and a malformed `endpoint_name: CONFIRMED`, the package is classified as having a `LEGACY_PROVENANCE_LIMITATION`, not missing evidence. A future migrated package must include `PROVENANCE_NOTE.md`; this audit does not create that note.

### Source immutability rule

No source summary, raw response, runner output, request file, or authoritative document may be rewritten. Redaction, provenance notes, and any other derived artifacts may be created only during a separately approved future migration and only in the target copy.

## 3. Endpoint Resolution Summary

| Endpoint ID | Endpoint | Old Status | Sensitive Issue | Provenance Issue | Business Data Preserved After Proposed Redaction | New Recommendation | Provenance Note Required | Remaining Blocker |
|---|---|---|---|---|---|---|---|---|
| TT-06 | Video Info | HOLD_FOR_REVIEW | Signed TikTok media URLs | NONE | YES | COPY_WITH_REDACTION | NO | NONE |
| TT-10 | Comments | HOLD_FOR_REVIEW | Signed TikTok avatar URLs | NONE | YES | COPY_WITH_REDACTION | NO | NONE |
| TT-17 | Search by Keyword | HOLD_FOR_REVIEW | Signed TikTok media URLs | Legacy pre-runner lineage is explicit and sufficient | YES | COPY_WITH_REDACTION | NO | NONE |
| TT-18 | Top Search | HOLD_FOR_REVIEW | Signed TikTok media URLs | NONE | YES | COPY_WITH_REDACTION | NO | NONE |
| TT-22 | Trending Feed | HOLD_FOR_REVIEW | Signed TikTok media URLs | LEGACY_PROVENANCE_LIMITATION | YES | COPY_WITH_REDACTION | YES | NONE |
| IG-06 | Post/Reel Info | HOLD_FOR_REVIEW | Signed Instagram CDN/media URLs | NONE | YES | COPY_WITH_REDACTION | NO | NONE |
| IG-12 | Search Reels | HOLD_FOR_REVIEW | Signed Instagram CDN/media URLs | NONE | YES | COPY_WITH_REDACTION | NO | NONE |
| IG-14 | Trending Reels | HOLD_FOR_REVIEW | Signed Instagram CDN/media URLs | LEGACY_PROVENANCE_LIMITATION | YES | COPY_WITH_REDACTION | YES | NONE |
| IG-15 | Comments | HOLD_FOR_REVIEW | Signed Instagram avatar CDN URLs | NONE | YES | COPY_WITH_REDACTION | NO | NONE |
| YT-07 | Video/Short Details | HOLD_FOR_REVIEW | Signed caption/media URL | NONE | YES | COPY_WITH_REDACTION | NO | NONE |
| YT-14 | Trending Shorts | HOLD_FOR_REVIEW | NONE OBSERVED | LEGACY_PROVENANCE_LIMITATION | Not applicable; no redaction required | READY_TO_COPY | YES | NONE |

## 4. Detailed Endpoint Review

### TT-06

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/TT-06/attempt-001/summary.json`; final runner evidence is `research/runtime/results/TT-06/attempt-001/bru-run.json`.
- Sensitive finding: signed/tokenized URL values occur under music avatar/cover, author avatar, and video cover fields.
- Actual sensitive field type: signed media URL query parameters `refresh_token`, `x-expires`, and `x-signature`.
- Credential observed?: NO. `author.secret` is numeric flag `0`; `author.signature` is public profile-signature text; neither is a credential.
- Proposed future redaction: preserve each URL key and replace the entire affected value with `<REDACTED_SIGNED_MEDIA_URL>`.
- Core business evidence affected?: NO. Video identity, caption/description, hashtags, author public identifiers, views, likes, comments count, publish time, duration, and response metadata remain unchanged.
- Legacy provenance limitation: NONE. Endpoint ID, final attempt, request reference, summary, and embedded response align.
- Provenance note required: NO.
- New recommendation: COPY_WITH_REDACTION.
- Reason: package identity is clear and the only migration issue is safely isolatable signed media URL values.
- Remaining blocker: NONE.

### TT-10

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/TT-10/attempt-001/summary.json`; final runner evidence is `research/runtime/results/TT-10/attempt-001/bru-run.json`.
- Sensitive finding: signed/tokenized URL values occur under comment-author avatar fields.
- Actual sensitive field type: signed avatar/media URL query parameters `refresh_token`, `x-expires`, and `x-signature`.
- Credential observed?: NO.
- Proposed future redaction: preserve each avatar URL key and replace the entire affected value with `<REDACTED_SIGNED_MEDIA_URL>`.
- Core business evidence affected?: NO. Comment text, comment ID, author public identifiers, like count, reply count, create time, cursor, order, and response metadata remain unchanged.
- Legacy provenance limitation: NONE. Endpoint ID, final attempt, request reference, summary, and embedded response align.
- Provenance note required: NO.
- New recommendation: COPY_WITH_REDACTION.
- Reason: redaction is confined to avatar URLs and does not remove Consumer Voice evidence.
- Remaining blocker: NONE.

### TT-17

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/TT-17/attempt-001/summary.json`; the summary explicitly links `research/runtime/responses_raw/TT-17/response.json` as authoritative raw evidence.
- Sensitive finding: signed/tokenized URL values occur under music avatar/cover/play, author avatar, video cover, thumbnail, and image fields.
- Actual sensitive field type: signed media URL query parameters `refresh_token`, `sign`, `x-expires`, and `x-signature`.
- Credential observed?: NO. Repeated `author.secret` values are numeric flag `0`.
- Proposed future redaction: preserve each URL key and replace the entire affected value with `<REDACTED_SIGNED_MEDIA_URL>`.
- Core business evidence affected?: NO. Query-result structure, captions/descriptions, hashtags, public author identifiers, engagement metrics, publish time, cursor, `has_more`, result order, and source metadata remain unchanged.
- Legacy provenance limitation: legacy pre-runner evidence, but lineage is explicit; the summary has the correct endpoint ID/name, an existing request-file reference, and an explicit raw-response path.
- Provenance note required: NO.
- New recommendation: COPY_WITH_REDACTION.
- Reason: raw role and identity are clear; signed URL replacement does not alter Search by Keyword evidence.
- Remaining blocker: NONE.

### TT-18

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/TT-18/summary.json`; final runner evidence is `research/runtime/results/TT-18/bru-run.json`.
- Sensitive finding: signed/tokenized URL values occur under author avatar, image, video cover, thumbnail, and play-address fields.
- Actual sensitive field type: signed media URL query parameters `refresh_token`, `x-expires`, and `x-signature`.
- Credential observed?: NO. Repeated `author.secret` values are numeric flag `0`.
- Proposed future redaction: preserve each URL key and replace the entire affected value with `<REDACTED_SIGNED_MEDIA_URL>`.
- Core business evidence affected?: NO. Result structure and order, captions/descriptions, public author identifiers, engagement fields, publish time, cursor, and content-type structure remain unchanged.
- Legacy provenance limitation: NONE. The root-level result is the exact frozen Runtime Calibration reference.
- Provenance note required: NO.
- New recommendation: COPY_WITH_REDACTION.
- Reason: package identity is clear and URL-only redaction preserves the Top Search sample.
- Remaining blocker: NONE. The old boundary remains mandatory: “Top” is not official fixed ranking, search volume, purchase demand, GMV, or conversion.

### TT-22

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/TT-22/attempt-001/summary.json`; the summary explicitly links `research/runtime/responses_raw/TT-22/response.json` as authoritative raw evidence.
- Sensitive finding: signed/tokenized URL values occur under author avatar, music cover, and video cover fields.
- Actual sensitive field type: signed media URL query parameters `refresh_token`, `x-expires`, and `x-signature`.
- Credential observed?: NO.
- Proposed future redaction: preserve each URL key and replace the entire affected value with `<REDACTED_SIGNED_MEDIA_URL>`.
- Core business evidence affected?: NO. Feed order, content IDs, captions/descriptions, public author identifiers, engagement metrics, publish time, video metadata, and trend-feed structure remain unchanged.
- Legacy provenance limitation: LEGACY_PROVENANCE_LIMITATION — `request_file: null` and malformed `endpoint_name: CONFIRMED` remain in the source summary.
- Provenance note required: YES.
- New recommendation: COPY_WITH_REDACTION.
- Reason: identity is sufficiently established by the `TT-22` directory, summary `endpoint_id`, `01` inventory name, `05` classification and exact Runtime Calibration reference, explicit raw path, and the raw `aweme_list` structure. Source evidence need not be rewritten.
- Remaining blocker: NONE. The old boundary remains mandatory: the feed is not guaranteed globally uniform, non-personalized, or fixed-window.

### IG-06

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/IG-06/attempt-003/summary.json`; final runner evidence is `research/runtime/results/IG-06/attempt-003/bru-run.json`.
- Sensitive finding: signed/tokenized CDN URL values occur under display resources, display/thumbnail/video URLs, profile pictures, and related-profile thumbnails.
- Actual sensitive field type: signed Instagram CDN URL query parameters including `ig_cache_key`, `_nc_ohc`, `oh`, and `oe`.
- Credential observed?: NO.
- Proposed future redaction: preserve each URL key and replace the entire affected value with `<REDACTED_SIGNED_CDN_URL>`.
- Core business evidence affected?: NO. Post/Reel identity, title/caption text, public owner identifiers, comments, likes/views/play counts, publish timestamp, duration, and response metadata remain unchanged.
- Legacy provenance limitation: NONE. Endpoint ID, final attempt, request reference, summary, and embedded response align.
- Provenance note required: NO.
- New recommendation: COPY_WITH_REDACTION.
- Reason: signed CDN URLs are structurally isolated from the detail and public-performance fields.
- Remaining blocker: NONE. Public metrics still do not prove conversion, and old view-count limitations remain.

### IG-12

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/IG-12/summary.json`; final runner evidence is `research/runtime/results/IG-12/bru-run.json`.
- Sensitive finding: signed/tokenized CDN URL values occur under Reel display/thumbnail/video, owner profile-picture, and comment-author profile-picture fields.
- Actual sensitive field type: signed Instagram CDN URL query parameters including `ig_cache_key`, `_nc_ohc`, `oh`, and `oe`.
- Credential observed?: NO.
- Proposed future redaction: preserve each URL key and replace the entire affected value with `<REDACTED_SIGNED_CDN_URL>`.
- Core business evidence affected?: NO. Query context, Reel IDs, captions, comment text, public owner identifiers, engagement fields, duration, result order, and `next_page` remain unchanged.
- Legacy provenance limitation: NONE. The root-level result is the exact frozen Runtime Calibration reference.
- Provenance note required: NO.
- New recommendation: COPY_WITH_REDACTION.
- Reason: URL-only redaction preserves all current content-discovery evidence.
- Remaining blocker: NONE. Mandatory boundary: Google-indexed Reels are not complete Instagram-native search results.

### IG-14

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/IG-14/attempt-001/summary.json`; the summary explicitly links `research/runtime/responses_raw/IG-14/response.json` as authoritative raw evidence.
- Sensitive finding: signed/tokenized CDN URL values occur under image, image-version candidate, profile-picture, video, and video-version fields.
- Actual sensitive field type: signed Instagram CDN URL query parameters including `ig_cache_key`, `_nc_ohc`, `oh`, and `oe`.
- Credential observed?: NO.
- Proposed future redaction: preserve each URL key and replace the entire affected value with `<REDACTED_SIGNED_CDN_URL>`.
- Core business evidence affected?: NO. Reel IDs, captions, public user identity, likes/comments/play counts, result order, and trend response structure remain unchanged.
- Legacy provenance limitation: LEGACY_PROVENANCE_LIMITATION — `request_file: null` and malformed `endpoint_name: CONFIRMED` remain in the source summary.
- Provenance note required: YES.
- New recommendation: COPY_WITH_REDACTION.
- Reason: identity is sufficiently established by the `IG-14` directory, summary `endpoint_id`, `01` inventory name, `05` classification and exact Runtime Calibration reference, explicit raw path, and the raw `reels` structure. Source evidence need not be rewritten.
- Remaining blocker: NONE. Duplicate, order, and trend-window variability remain mandatory boundaries.

### IG-15

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/IG-15/attempt-003/summary.json`; final runner evidence is `research/runtime/results/IG-15/attempt-003/bru-run.json`.
- Sensitive finding: signed/tokenized CDN URL values occur only under comment-author profile-picture fields.
- Actual sensitive field type: signed Instagram CDN URL query parameters including `_nc_ohc`, `oh`, and `oe`.
- Credential observed?: NO.
- Proposed future redaction: preserve each profile-picture URL key and replace the entire affected value with `<REDACTED_SIGNED_CDN_URL>`.
- Core business evidence affected?: NO. Comment text, comment ID, public user identity, like/reply counts, cursor, and response metadata remain unchanged.
- Legacy provenance limitation: NONE. Endpoint ID, final attempt, request reference, summary, and embedded response align.
- Provenance note required: NO.
- New recommendation: COPY_WITH_REDACTION.
- Reason: URL-only redaction preserves Consumer Voice evidence.
- Remaining blocker: NONE. Comment completeness is not guaranteed and the Provider reliability warning must remain attached.

### YT-07

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/YT-07/attempt-003/summary.json`; final runner evidence is `research/runtime/results/YT-07/attempt-003/bru-run.json`.
- Sensitive finding: a signed URL value occurs at the caption-track `baseUrl` field.
- Actual sensitive field type: signed downloadable caption/media URL query parameters `expire`, `ip`, `key`, and `signature`.
- Credential observed?: NO.
- Proposed future redaction: preserve the `baseUrl` key and replace the entire affected value with `<REDACTED_SIGNED_MEDIA_URL>`.
- Core business evidence affected?: NO. Video/Short identity, title, description, keywords, public counts, publish time, duration, caption-track metadata, and related-video structure remain unchanged.
- Legacy provenance limitation: NONE. Endpoint ID, final attempt, request reference, summary, and embedded response align.
- Provenance note required: NO.
- New recommendation: COPY_WITH_REDACTION.
- Reason: the downloadable URL is not needed for the current business mapping, while all detail and public-performance evidence remains available.
- Remaining blocker: NONE. Public metrics do not prove conversion or creative causality.

### YT-14

- Old recommendation: HOLD_FOR_REVIEW.
- Evidence path: `research/runtime/results/YT-14/attempt-001/summary.json`; the summary explicitly links `research/runtime/responses_raw/YT-14/response.json` as authoritative raw evidence.
- Sensitive finding: NONE OBSERVED. No recognized signed/tokenized URL query-key pattern was found in the final raw artifact.
- Actual sensitive field type: NONE OBSERVED.
- Credential observed?: NO.
- Proposed future redaction: NONE.
- Core business evidence affected?: Not applicable; no redaction is proposed.
- Legacy provenance limitation: LEGACY_PROVENANCE_LIMITATION — `request_file: null` and malformed `endpoint_name: CONFIRMED` remain in the source summary.
- Provenance note required: YES.
- New recommendation: READY_TO_COPY.
- Reason: identity is sufficiently established by the `YT-14` directory, summary `endpoint_id`, `01` inventory name, `05` classification and exact Runtime Calibration reference, explicit raw path, and the raw `shorts` structure. The limitation can be documented without changing source evidence.
- Remaining blocker: NONE. The old boundary remains mandatory: the response is not a guaranteed fixed chart or complete population.

## 5. Proposed Future Redaction Rules

| URL Field Class | Recognized Sensitive Query-Key Patterns | Replacement Placeholder |
|---|---|---|
| TikTok avatar, cover, thumbnail, image, video, audio, or play URL | `refresh_token`, `sign`, `x-expires`, `x-signature` | `<REDACTED_SIGNED_MEDIA_URL>` |
| Instagram display, thumbnail, image, video, profile-picture, or CDN candidate URL | `ig_cache_key`, `_nc_ohc`, `oh`, `oe` | `<REDACTED_SIGNED_CDN_URL>` |
| YouTube downloadable caption/media URL | `expire`, `ip`, `key`, `signature` | `<REDACTED_SIGNED_MEDIA_URL>` |
| Ambiguous signed URL, only if encountered during future controlled migration | recognized signature/token/expiry pattern but media/CDN class cannot be established | `<REDACTED_SIGNED_URL>` |

Future migration behavior must:

- replace the entire signed URL value;
- preserve the original JSON key;
- preserve the containing object and array position;
- preserve all sibling business and provenance fields;
- avoid altering query, caption, title, description, transcript, comment text, hashtag, public author identity, engagement metrics, publish time, rank/order, pagination, source, or trend metadata;
- never write changes back to the 0810 source evidence.

This section defines future migration behavior only. No redaction was executed in this round.

## 6. Provenance Note Requirements

Future `PROVENANCE_NOTE.md` files are required for:

- TT-22 Trending Feed
- IG-14 Trending Reels
- YT-14 Trending Shorts

Each note must preserve these fact types:

- endpoint ID;
- endpoint name established by the authoritative inventory/classification;
- source project: `/Volumes/projects/andy/0810/scrape-creators-provider-lab`;
- source commit: `1b1c35f22f5e3da743171e84e9d2a429409e30f7`;
- source summary and raw evidence paths;
- exact Runtime Calibration reference;
- known legacy limitations;
- `request_file` unavailable;
- malformed legacy `endpoint_name: CONFIRMED`;
- explicit statement that source evidence was not rewritten.

No `PROVENANCE_NOTE.md` was created in this round.

## 7. Resolution Counts

| New Recommendation | Count |
|---|---:|
| READY_TO_COPY | 1 |
| COPY_WITH_REDACTION | 10 |
| HOLD_FOR_REVIEW | 0 |
| MISSING_EVIDENCE | 0 |
| Total | 11 |

`TOTAL RESOLVED = 11 / 11`

Remaining blockers: NONE.

## 8. Combined Migration Readiness

- Existing READY from Manifest = 7
- Resolved HOLD results:
  - READY_TO_COPY = 1
  - COPY_WITH_REDACTION = 10
  - HOLD_FOR_REVIEW = 0

Overall 18-package readiness:

| Recommendation | Count |
|---|---:|
| READY_TO_COPY | 8 |
| COPY_WITH_REDACTION | 10 |
| HOLD_FOR_REVIEW | 0 |
| MISSING_EVIDENCE | 0 |
| Total | 18 |

These are readiness counts only. No migration was executed.

## 9. Next Decision Gate

HOLD count = 0:
→ next step may be controlled migration execution.
