# IG-06 Sanitization Report

- Endpoint ID: IG-06
- Source evidence path: `research/runtime/results/IG-06/attempt-003/bru-run.json`
- Target evidence file: `bru-run.json`
- Number of replacements: 43
- Replacement placeholder: `<REDACTED_SIGNED_CDN_URL>`
- Reason: signed/tokenized Instagram CDN URL or URL-bearing video manifest; affected target values replaced in target copy only.
- Source evidence modified: NO
- Changed non-URL field count: 0

## Replaced JSON Paths

- `$[0].results[0].response.data.data.xdt_shortcode_media.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.display_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.display_resources[0].src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.display_resources[1].src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.display_resources[2].src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.video_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[0].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[1].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[2].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[3].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[4].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[5].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[6].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[7].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_to_parent_comment.edges[8].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_preview_comment.edges[0].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_media_preview_comment.edges[1].node.owner.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[0].node.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[0].node.edge_owner_to_timeline_media.edges[0].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[0].node.edge_owner_to_timeline_media.edges[1].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[0].node.edge_owner_to_timeline_media.edges[2].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[1].node.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[1].node.edge_owner_to_timeline_media.edges[0].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[1].node.edge_owner_to_timeline_media.edges[1].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[1].node.edge_owner_to_timeline_media.edges[2].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[2].node.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[2].node.edge_owner_to_timeline_media.edges[0].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[2].node.edge_owner_to_timeline_media.edges[1].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[2].node.edge_owner_to_timeline_media.edges[2].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[3].node.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[3].node.edge_owner_to_timeline_media.edges[0].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[3].node.edge_owner_to_timeline_media.edges[1].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[3].node.edge_owner_to_timeline_media.edges[2].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[4].node.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[4].node.edge_owner_to_timeline_media.edges[0].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[4].node.edge_owner_to_timeline_media.edges[1].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[4].node.edge_owner_to_timeline_media.edges[2].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[5].node.profile_pic_url` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[5].node.edge_owner_to_timeline_media.edges[0].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[5].node.edge_owner_to_timeline_media.edges[1].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`
- `$[0].results[0].response.data.data.xdt_shortcode_media.edge_related_profiles.edges[5].node.edge_owner_to_timeline_media.edges[2].node.thumbnail_src` → `<REDACTED_SIGNED_CDN_URL>`

- `$[0].results[0].response.data.data.xdt_shortcode_media.dash_info.video_dash_manifest` → `<REDACTED_SIGNED_CDN_URL>`

No original URL, query string, signature, or token value is recorded in this report.
