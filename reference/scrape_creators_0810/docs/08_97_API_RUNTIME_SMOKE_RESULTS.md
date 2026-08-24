# 97 API Runtime Smoke Results

## Latest Project Status

- Total = 97
- SUCCESS = 92
- HTTP_ERROR = 1
- BLOCKED_PROVIDER = 1
- NOT_RUN = 3
- Runtime Coverage = 94 / 97
- Input Readiness after Runtime Round 5:
- READY = 92
- NEEDS_SEED = 4
- NEEDS_INPUT = 0
- BLOCKED_PROVIDER = 1

Final Disposition Counts:

| Final Disposition | Count |
|---|---:|
| SUCCESS | 92 |
| BLOCKED_PROVIDER | 1 |
| BLOCKED_RESOURCE_UNAVAILABLE | 1 |
| BLOCKED_SEED_UNDISCOVERABLE | 3 |
| PROVIDER_CONTRACT_FAILURE | 0 |
| RESOURCE_CONDITION | 0 |
| UNRESOLVED | 0 |
| Total | 97 |

Observed Fact: Runtime Round 5 establishes final Reconnaissance disposition for 97 / 97 endpoints. Round 1, Round 2, Round 3, and Round 4 history remains below.

Next Action: stop Runtime Reconnaissance. Proceed to L0 Runtime Calibration without modifying docs/05 in this round.

## Runtime Round 5 — Final Exception Resolution

### Round 5 Execution Summary

| Metric | Value |
|---|---:|
| Runtime Calls This Round | 46 |
| Seed Hunt Calls | 40 |
| Consumer Calls | 5 |
| Recovery Calls | 1 |
| Newly Successful Endpoints | 3 |
| Total Credits Charged | 35 |
| Last Credits Remaining | 23820 |

### Newly Successful Endpoints

AD-02, FBM-02, PIN-02

### Final Exceptions

| Endpoint | Final Disposition | Evidence | Attempts | Why Not Success | Future Retest Trigger |
|---|---|---|---|---|---|
| TT-04 | BLOCKED_SEED_UNDISCOVERABLE | G-01 attempts 009-013 and 014-018; existing TikTok response scan | Existing response scan plus 10 total Round 5 G-01 collection/shop-related searches, including final 5 TT-04 collection searches | No real tiktok.com /collection/ URL observed; URL construction is prohibited. | A real public TikTok /collection/ URL becomes available from Runtime evidence or manual approved seed. |
| TT-09 | BLOCKED_RESOURCE_UNAVAILABLE | TT-08 attempts 011-030 | 20 real creator handles checked through TT-08 | No active live room_id > 0 with matching user_id was observed. | A known active TikTok Live resource becomes available. |
| TT-19 | BLOCKED_PROVIDER | research/runtime/responses_raw/TT-19/response.json | Existing runtime evidence only; not rerun in Round 5 | Provider explicitly reports TikTok Creative Center creator page/API is down. | Provider restores the endpoint. |
| SHOP-02 | BLOCKED_SEED_UNDISCOVERABLE | G-01 attempts 014-018; existing SHOP-01/03/04/05 scan | Existing Shop response scan plus final 5 G-01 shop/store searches | No acceptable real TikTok shop/store URL observed; SHOP-02 contract requires url. | A real TikTok shop/store URL accepted by provider becomes available. |
| RD-05 | BLOCKED_SEED_UNDISCOVERABLE | RD-05 attempt-002; RD-06 attempts 004-007 | Existing Reddit scan plus final 4 RD-06 video searches | v.redd.it seed is rejected for consumer; no is_video=true item with real reddit.com comments URL was observed. | A real reddit.com comments URL for a video post is observed from Reddit runtime evidence. |

### Round 5 Success Recoveries

| Endpoint | Seed | Evidence | Result |
|---|---|---|---|
| AD-02 | seed_tiktok_ad_final_01 | AD-01 attempt-007 ads[0].id | SUCCESS |
| FBM-02 | seed_fbm_location_final_01 | FBM-01 attempt-007 locations[0].lat/lng | SUCCESS |
| PIN-02 | seed_pinterest_pin_final_01 | PIN-01 pins[].url third Round 5 candidate | SUCCESS |

### Latest Runtime Ledger After Round 5

| Runtime State | Count |
|---|---:|
| SUCCESS | 92 |
| HTTP_ERROR | 1 |
| BLOCKED_PROVIDER | 1 |
| NOT_RUN | 3 |
| Total | 97 |

Runtime Coverage = 94 / 97

## Runtime Ledger

| Endpoint ID | Endpoint Name | Runtime State | HTTP Status | Credits Charged | Response Saved | Error Category | Error Summary | New Seeds | Next Action |
|---|---|---|---|---|---|---|---|---|---|
| TT-01 | Profile | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or user_id | NONE | Review observed error before retry. |
| TT-02 | Profile Region | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle | NONE | Review observed error before retry. |
| TT-03 | User's Audience Demographics | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'handle' | NONE | Review observed error before retry. |
| TT-04 | Collection Videos | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| TT-05 | Profile Videos | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or a user_id | NONE | Review observed error before retry. |
| TT-06 | Video Info | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| TT-07 | Transcript | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| TT-08 | Live | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'handle' | NONE | Review observed error before retry. |
| TT-09 | Live Info | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| TT-10 | Comments | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| TT-11 | Comment Replies | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| TT-12 | Following | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle | NONE | Review observed error before retry. |
| TT-13 | Followers | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or user_id | NONE | Review observed error before retry. |
| TT-14 | Search Users | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| TT-15 | Search Suggestions | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| TT-16 | Search by Hashtag | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| TT-17 | Search by Keyword | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| TT-18 | Top Search | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| TT-19 | Get Popular Creators | BLOCKED_PROVIDER | 400 | 0 | YES | PROVIDER_ENDPOINT | error=bad_request ; errorStatus=400 ; message=Sorry, this endpoint isn't working right now because TikTok's Creative Center creator page/API is down. We're watching it and will ... | NONE | Wait for provider endpoint recovery. |
| TT-20 | Get Song Details | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'clipId' | NONE | Review observed error before retry. |
| TT-21 | TikToks Using Song | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a clipId | NONE | Review observed error before retry. |
| TT-22 | Trending Feed | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| SHOP-01 | Shop Search | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| SHOP-02 | Shop Products | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| SHOP-03 | Product Details | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a product_id or url | NONE | Review observed error before retry. |
| SHOP-04 | Product Reviews | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'product_id' or 'url' | NONE | Review observed error before retry. |
| SHOP-05 | User Showcase | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle | NONE | Review observed error before retry. |
| AD-01 | Ad Library Search | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| AD-02 | Ad Library Ad | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| IG-01 | Profile | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a 'handle' | NONE | Review observed error before retry. |
| IG-02 | Basic Profile | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| IG-03 | Posts | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle | NONE | Review observed error before retry. |
| IG-04 | User Tagged Posts | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| IG-05 | Reels | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a user_id or handle | NONE | Review observed error before retry. |
| IG-06 | Post/Reel Info | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a url | NONE | Review observed error before retry. |
| IG-07 | Transcript | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a url | NONE | Review observed error before retry. |
| IG-08 | Search Instagram | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_instagram_profile_02 | Record schema and extract seeds. |
| IG-09 | Popular Search | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| IG-10 | Search Hashtag Posts | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_instagram_reel_02, seed_instagram_audio_01, seed_instagram_comment_01 | Record schema and extract seeds. |
| IG-11 | Search Instagram Profiles | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| IG-12 | Search Reels | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| IG-13 | Get Reels By Audio Id | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| IG-14 | Trending Reels | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| IG-15 | Comments | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a url | NONE | Review observed error before retry. |
| IG-16 | Comment Replies | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| IG-17 | Story Highlights | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| IG-18 | Highlights Details | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| IG-19 | Embed HTML | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a handle | NONE | Review observed error before retry. |
| YT-01 | Channel Details | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or a channelId | NONE | Review observed error before retry. |
| YT-02 | Channel Videos | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or a channelId | NONE | Review observed error before retry. |
| YT-03 | Channel Playlists | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle, channelId, or continuationToken | NONE | Review observed error before retry. |
| YT-04 | Channel Lives | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle, channelId, or continuationToken | NONE | Review observed error before retry. |
| YT-05 | Channel Community Posts | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle, channelId, or continuationToken | NONE | Review observed error before retry. |
| YT-06 | Channel Shorts | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'handle' or a 'channelId' | NONE | Review observed error before retry. |
| YT-07 | Video/Short Details | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a url | NONE | Review observed error before retry. |
| YT-08 | Transcript | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a url | NONE | Review observed error before retry. |
| YT-09 | Video Sponsors | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a url | NONE | Review observed error before retry. |
| YT-10 | Search | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_youtube_video_02, seed_youtube_channel_02, seed_youtube_continuation_01 | Record schema and extract seeds. |
| YT-11 | Comments | HTTP_ERROR | 400 | 0 | YES | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a url | NONE | Review observed error before retry. |
| YT-12 | Search by Hashtag | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| YT-13 | Comment Replies | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| YT-14 | Trending Shorts | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| YT-15 | Playlist | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| YT-16 | Community Post Details | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| FB-01 | Profile | HTTP_ERROR | 500 | 0 | YES | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=Invalid URL | NONE | Review observed error before retry. |
| FB-02 | Profile Reels | HTTP_ERROR | 500 | 0 | YES | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=Invalid URL | NONE | Review observed error before retry. |
| FB-03 | Profile Photos | HTTP_ERROR | 500 | 0 | YES | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=Invalid URL | NONE | Review observed error before retry. |
| FB-04 | Profile Posts | HTTP_ERROR | 500 | 0 | YES | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=The URL (https%3A//www.facebook.com/fanttikofficial/) couldn't be parsed. | NONE | Review observed error before retry. |
| FB-05 | Profile Events | HTTP_ERROR | 500 | 0 | YES | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=The URL (https%3A//www.facebook.com/fanttikofficial/events) couldn't be parsed. | NONE | Review observed error before retry. |
| FB-06 | Post | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| FB-07 | Transcript | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| FB-08 | Comments | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| FB-09 | Comment Replies | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| FB-10 | Facebook Group Info | HTTP_ERROR | 400 | 0 | YES | INVALID_INPUT | error=invalid_parameter ; errorStatus=400 ; message=You must provide a valid Facebook group URL | NONE | Review observed error before retry. |
| FB-11 | Facebook Group Posts | HTTP_ERROR | 500 | 0 | YES | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=The URL (https%3A//www.facebook.com/groups/canadiandetailing/) couldn't be parsed. | NONE | Review observed error before retry. |
| FBM-01 | Marketplace Location Search | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| FBM-02 | Marketplace Search | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| FBA-01 | Ad Details | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| FBA-02 | Ad Transcript | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| FBA-03 | Search | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_facebook_ad_01 | Record schema and extract seeds. |
| FBA-04 | Company Ads | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| FBA-05 | Search for Companies | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_facebook_ad_page_01 | Record schema and extract seeds. |
| G-01 | Search | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_facebook_post_01 | Record schema and extract seeds. |
| GAD-01 | Company Ads | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| GAD-02 | Ad Details | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| GAD-03 | Advertiser Search | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_google_advertiser_01 | Record schema and extract seeds. |
| AMZ-01 | Amazon Shop page | HTTP_ERROR | 400 | 0 | YES | INVALID_INPUT | error=bad_request ; errorStatus=400 ; message=Invalid url. Must be an https Amazon shop URL like 'https://www.amazon.com/shop' or 'https://www.amazon.com/shop/<shop-name>'. | NONE | Review observed error before retry. |
| RD-01 | Subreddit Details | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| RD-02 | Subreddit Posts | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_reddit_video_post_01 | Record schema and extract seeds. |
| RD-03 | Subreddit Search | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_reddit_post_01 | Record schema and extract seeds. |
| RD-04 | Post Comments | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| RD-05 | Post Transcript | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| RD-06 | Search | SUCCESS | 200 | 1 | YES | NONE | NONE | NONE | Record schema and extract seeds. |
| PIN-01 | Search | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_pinterest_pin_01 | Record schema and extract seeds. |
| PIN-02 | Pin | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |
| PIN-03 | User Boards | SUCCESS | 200 | 1 | YES | NONE | NONE | seed_pinterest_board_01 | Record schema and extract seeds. |
| PIN-04 | Board | NOT_RUN | NONE | NONE | NO | NONE | NONE | NONE | Run after required seed is available. |

## Runtime Error Summary

| Error Category | Endpoint Count | Endpoint IDs | Evidence Pattern | Likely Next Action |
|---|---|---|---|---|
| INVALID_INPUT | 7 | FB-01, FB-02, FB-03, FB-04, FB-05, FB-11, AMZ-01 | `Invalid URL`, `could not be parsed`, or `valid Facebook group URL` message in response body. | Inspect URL value format and provider-specific accepted URL contract before retry. |
| PARAMETER_CONTRACT | 30 | TT-01, TT-02, TT-03, TT-05, TT-08, TT-12, TT-13, TT-20, TT-21, SHOP-03, SHOP-04, SHOP-05, IG-01, IG-03, IG-05, IG-06, IG-07, IG-15, IG-19, YT-01, YT-02, YT-03, YT-04, YT-05, YT-06, YT-07, YT-08, YT-09, YT-11, FB-10 | `missing_parameter` or `You must provide ...` in response body. | Check Bruno query/body parameter enablement and seed value wiring before retry. |

## Successful Response Summary

| Endpoint | HTTP Status | Credits Charged | Credits Remaining | Response Saved | Top-Level Response Structure |
|---|---|---|---|---|---|
| TT-14 | 200 | 1 | 23996 | YES | success:bool, credits_remaining:int, credits_charged:int, challenge_list:NoneType, cursor:int, extra:object, feedback_type:str, global_doodle_config:object, has_more:int, input_keyword:str, log_pb:object, music_list:NoneType, qc:str, rid:str, status_code:int, type:int, user_list:list[30] |
| TT-15 | 200 | 1 | 23995 | YES | success:bool, credits_remaining:int, credits_charged:int, suggestions:list[10] |
| TT-16 | 200 | 1 | 23994 | YES | success:bool, credits_remaining:int, credits_charged:int, has_more:int, status_code:int, cursor:int, aweme_list:list[20] |
| TT-17 | 200 | 1 | 24013 | YES | success:bool, credits_remaining:int, credits_charged:int, search_item_list:list[30], cursor:int, has_more:int |
| TT-18 | 200 | 1 | 23993 | YES | success:bool, credits_remaining:int, credits_charged:int, items:list[45], cursor:int |
| TT-22 | 200 | 1 | 24000 | YES | success:bool, credits_remaining:int, credits_charged:int, aweme_list:list[16] |
| SHOP-01 | 200 | 1 | 23999 | YES | success:bool, credits_remaining:int, credits_charged:int, query:str, total_products:int, products:list[29] |
| AD-01 | 200 | 1 | 23992 | YES | success:bool, credits_remaining:int, credits_charged:int, source:str, advertiser_name:str, ads:list[0], total:int, has_more:bool, cursor:NoneType |
| IG-08 | 200 | 1 | 23991 | YES | success:bool, credits_remaining:int, credits_charged:int, query:str, users:list[4], hashtags:list[0], places:list[27], keywords:list[0], rank_token:str |
| IG-09 | 200 | 1 | 23990 | YES | success:bool, credits_remaining:int, credits_charged:int, query:str, title:str, total_media_count:int, description:NoneType, suggested_terms:list[0], posts:list[0], cursor:NoneType, has_more:bool, end_of_pagination:bool |
| IG-10 | 200 | 1 | 23989 | YES | success:bool, credits_remaining:int, credits_charged:int, hashtag:str, media_type:str, posts:list[10], cursor:str |
| IG-11 | 200 | 1 | 23988 | YES | success:bool, credits_remaining:int, credits_charged:int, query:str, profiles:list[7], cursor:str |
| IG-12 | 200 | 1 | 23987 | YES | success:bool, credits_remaining:int, credits_charged:int, reels:list[10], next_page:int |
| IG-14 | 200 | 1 | 23998 | YES | success:bool, credits_remaining:int, credits_charged:int, reels:list[32] |
| YT-10 | 200 | 1 | 23986 | YES | success:bool, credits_remaining:int, credits_charged:int, videos:list[17], channels:list[0], playlists:list[0], shorts:list[27], shelves:list[0], lives:list[1], continuationToken:str |
| YT-12 | 200 | 1 | 23985 | YES | success:bool, credits_remaining:int, credits_charged:int, videos:list[9], channels:list[0], playlists:list[0], shorts:list[25], shelves:list[0], lives:list[0], continuationToken:str |
| YT-14 | 200 | 1 | 23997 | YES | success:bool, credits_remaining:int, credits_charged:int, shorts:list[55] |
| FBM-01 | 200 | 1 | 23984 | YES | success:bool, credits_remaining:int, credits_charged:int, locations:list[0] |
| FBA-03 | 200 | 1 | 23983 | YES | success:bool, credits_remaining:int, credits_charged:int, searchResults:list[30], searchResultsCount:int, cursor:str |
| FBA-04 | 200 | 1 | 23982 | YES | success:bool, credits_remaining:int, credits_charged:int, results:list[0], searchResultsCount:int, cursor:NoneType |
| FBA-05 | 200 | 1 | 23981 | YES | success:bool, credits_remaining:int, credits_charged:int, searchResults:list[15] |
| G-01 | 200 | 1 | 23980 | YES | success:bool, credits_remaining:int, credits_charged:int, results:list[10], next_page:int |
| GAD-03 | 200 | 1 | 23979 | YES | success:bool, credits_remaining:int, credits_charged:int, advertisers:list[2], websites:list[3] |
| RD-01 | 200 | 1 | 23978 | YES | success:bool, credits_remaining:int, credits_charged:int, subreddit_id:str, display_name:str, weekly_active_users:int, weekly_contributions:int, rules:str, description:str, header_img:NoneType, icon_img:str, subscribers:NoneType, advertiser_category:str, created_at:str, submit_text:str |
| RD-02 | 200 | 1 | 23977 | YES | success:bool, credits_remaining:int, credits_charged:int, posts:list[24], after:str |
| RD-03 | 200 | 1 | 23976 | YES | success:bool, credits_remaining:int, credits_charged:int, posts:list[7], cursor:str |
| RD-06 | 200 | 1 | 23975 | YES | success:bool, credits_remaining:int, credits_charged:int, posts:list[7], after:str |
| PIN-01 | 200 | 1 | 23974 | YES | success:bool, credits_remaining:int, credits_charged:int, pins:list[16], cursor:str |
| PIN-03 | 200 | 1 | 23973 | YES | success:bool, credits_remaining:int, credits_charged:int, boards:list[10], cursor:str |

## Remaining Unexecuted Endpoints

| Endpoint | Missing Seed | New Seed Found | New Readiness | Blocking Dependency |
|---|---|---|---|---|
| TT-04 | collection URL | NO | NEEDS_SEED | No collection URL found in current responses. |
| TT-06 | video URL | PARTIAL | NEEDS_SEED | Raw TikTok share_url exists but was not copied because observed URLs include query parameters; no clean URL frozen. |
| TT-07 | video URL | PARTIAL | NEEDS_SEED | Same TikTok video URL blocker as TT-06. |
| TT-09 | room_id and user_id | NO | NEEDS_SEED | Observed TikTok room_id values are 0, not usable live room seeds. |
| TT-10 | video URL with comments | PARTIAL | NEEDS_SEED | Video/comment_count exists, but no clean copied video URL. |
| TT-11 | comment_id and video URL | NO | NEEDS_SEED | No TikTok comment_id from TT-10 because TT-10 has not succeeded. |
| SHOP-02 | shop URL or supported shop identity | PARTIAL | NEEDS_SEED | SHOP-01 returned seller_id/shop_name but no directly usable shop URL. |
| AD-02 | ad_id | NO | NEEDS_SEED | AD-01 succeeded but ads array is empty. |
| IG-02 | userId | YES: seed_instagram_profile_02 | READY | IG-08 users[0].id. |
| IG-04 | user_id | YES: seed_instagram_profile_02 | READY | IG-08 users[0].id. |
| IG-13 | audio_id | YES: seed_instagram_audio_01 | READY | IG-10 posts[0].clips_music_attribution_info.audio_id. |
| IG-16 | post URL and comment_id | YES: seed_instagram_comment_01 | READY | IG-10 posts[0].url and posts[0].comments[0].id. |
| IG-17 | user_id or handle | YES: seed_instagram_profile_02 | READY | IG-08 users[0].username. |
| IG-18 | highlight id | NO | NEEDS_SEED | No highlight fields found in IG success responses. |
| YT-13 | continuationToken | YES: seed_youtube_continuation_01 | READY | YT-10 continuationToken. |
| YT-15 | playlist_id | NO | NEEDS_SEED | YT-10/YT-12 playlists arrays are empty. |
| YT-16 | community post URL | NO | NEEDS_SEED | No community post URL found in YouTube success responses. |
| FB-06 | Facebook post or reel URL | YES: seed_facebook_post_01 | READY | G-01 results[7].url. |
| FB-07 | Facebook video post or reel URL | NO | NEEDS_SEED | Facebook URL found via G-01 is not proven video/transcript-suitable. |
| FB-08 | post URL or feedback_id | YES: seed_facebook_post_01 | READY | G-01 results[7].url. |
| FB-09 | feedback_id and expansion_token | NO | NEEDS_SEED | No Facebook comments response succeeded. |
| FBM-02 | lat and lng | NO | NEEDS_SEED | FBM-01 succeeded but locations array is empty. |
| FBA-01 | ad id or URL | YES: seed_facebook_ad_01 | READY | FBA-03 searchResults[0].ad_archive_id and url. |
| FBA-02 | ad id or URL | YES: seed_facebook_ad_01 | READY | FBA-03 searchResults[0].ad_archive_id and url. |
| GAD-01 | advertiser_id | YES: seed_google_advertiser_01 | READY | GAD-03 advertisers[0].advertiser_id. |
| GAD-02 | Google ad URL | NO | NEEDS_SEED | GAD-01 has not run, so no Google ad URL exists. |
| RD-04 | Reddit post URL | YES: seed_reddit_post_01 | READY | RD-03 posts[0].url. |
| RD-05 | Reddit video post URL | YES: seed_reddit_video_post_01 | READY | RD-02 posts[19].url where is_video=true. |
| PIN-02 | Pinterest pin URL | YES: seed_pinterest_pin_01 | READY | PIN-01 pins[0].url. |
| PIN-04 | Pinterest board URL | YES: seed_pinterest_board_01 | READY | PIN-03 boards[0].url. |

- Newly unlocked from the 30 current NEEDS_SEED endpoints = 15
- Still NEEDS_SEED after this extraction = 15

## Next READY Endpoint Set For Rerun

IG-02, IG-04, IG-13, IG-16, IG-17, YT-13, FB-06, FB-08, FBA-01, FBA-02, GAD-01, RD-04, RD-05, PIN-02, PIN-04

## Retry Candidates

| Endpoint | HTTP Status | Error Category | Observed Cause | Required Fix | Retry Eligible |
|---|---|---|---|---|---|
| TT-01 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or user_id | Enable/send required parameter value in Bruno request before rerun. | YES |
| TT-02 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle | Enable/send required parameter value in Bruno request before rerun. | YES |
| TT-03 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'handle' | Enable/send required parameter value in Bruno request before rerun. | YES |
| TT-05 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or a user_id | Enable/send required parameter value in Bruno request before rerun. | YES |
| TT-08 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'handle' | Enable/send required parameter value in Bruno request before rerun. | YES |
| TT-12 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle | Enable/send required parameter value in Bruno request before rerun. | YES |
| TT-13 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or user_id | Enable/send required parameter value in Bruno request before rerun. | YES |
| TT-20 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'clipId' | Enable/send required parameter value in Bruno request before rerun. | YES |
| TT-21 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a clipId | Enable/send required parameter value in Bruno request before rerun. | YES |
| SHOP-03 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a product_id or url | Enable/send required parameter value in Bruno request before rerun. | YES |
| SHOP-04 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'product_id' or 'url' | Enable/send required parameter value in Bruno request before rerun. | YES |
| SHOP-05 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle | Enable/send required parameter value in Bruno request before rerun. | YES |
| IG-01 | 400 | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a 'handle' | Enable/send required parameter value in Bruno request before rerun. | YES |
| IG-03 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle | Enable/send required parameter value in Bruno request before rerun. | YES |
| IG-05 | 400 | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a user_id or handle | Enable/send required parameter value in Bruno request before rerun. | YES |
| IG-06 | 400 | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a url | Enable/send required parameter value in Bruno request before rerun. | YES |
| IG-07 | 400 | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a url | Enable/send required parameter value in Bruno request before rerun. | YES |
| IG-15 | 400 | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a url | Enable/send required parameter value in Bruno request before rerun. | YES |
| IG-19 | 400 | PARAMETER_CONTRACT | error=bad_request ; errorStatus=400 ; message=You must provide a handle | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-01 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or a channelId | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-02 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle or a channelId | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-03 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle, channelId, or continuationToken | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-04 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle, channelId, or continuationToken | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-05 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a handle, channelId, or continuationToken | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-06 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a 'handle' or a 'channelId' | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-07 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a url | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-08 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a url | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-09 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a url | Enable/send required parameter value in Bruno request before rerun. | YES |
| YT-11 | 400 | PARAMETER_CONTRACT | error=missing_parameter ; errorStatus=400 ; message=You must provide a url | Enable/send required parameter value in Bruno request before rerun. | YES |
| FB-01 | 500 | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=Invalid URL | Confirm accepted URL/input format before rerun. | UNKNOWN |
| FB-02 | 500 | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=Invalid URL | Confirm accepted URL/input format before rerun. | UNKNOWN |
| FB-03 | 500 | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=Invalid URL | Confirm accepted URL/input format before rerun. | UNKNOWN |
| FB-04 | 500 | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=The URL (https%3A//www.facebook.com/fanttikofficial/) couldn't be parsed. | Confirm accepted URL/input format before rerun. | UNKNOWN |
| FB-05 | 500 | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=The URL (https%3A//www.facebook.com/fanttikofficial/events) couldn't be parsed. | Confirm accepted URL/input format before rerun. | UNKNOWN |
| FB-10 | 400 | INVALID_INPUT | error=invalid_parameter ; errorStatus=400 ; message=You must provide a valid Facebook group URL | Confirm accepted URL/input format before rerun. | UNKNOWN |
| FB-11 | 500 | INVALID_INPUT | error=internal_server_error ; errorStatus=500 ; message=The URL (https%3A//www.facebook.com/groups/canadiandetailing/) couldn't be parsed. | Confirm accepted URL/input format before rerun. | UNKNOWN |
| AMZ-01 | 400 | INVALID_INPUT | error=bad_request ; errorStatus=400 ; message=Invalid url. Must be an https Amazon shop URL like 'https://www.amazon.com/shop' or 'https://www.amazon.com/sho... | Confirm accepted URL/input format before rerun. | UNKNOWN |

## Seed Extraction Result

| Seed ID | Seed Type | Source Endpoint | Raw Field Path | Intended Consumer Endpoints | Status |
|---|---|---|---|---|---|
| seed_instagram_profile_02 | Instagram profile | IG-08 | users[0].id; users[0].username | IG-02, IG-04, IG-17 | CANDIDATE |
| seed_instagram_reel_02 | Instagram reel/media | IG-10 | posts[0].id; posts[0].shortcode; posts[0].url; posts[0].owner.id; posts[0].owner.username | IG-06, IG-07, IG-15 | CANDIDATE |
| seed_instagram_audio_01 | Instagram audio | IG-10 | posts[0].clips_music_attribution_info.audio_id; posts[0].id; posts[0].owner.username | IG-13 | CANDIDATE |
| seed_instagram_comment_01 | Instagram comment | IG-10 | posts[0].comments[0].id; posts[0].url; posts[0].id; posts[0].comments[0].owner.username | IG-16 | CANDIDATE |
| seed_youtube_video_02 | YouTube video | YT-10 | videos[0].id; videos[0].url; videos[0].channel.id; videos[0].channel.handle | YT-07, YT-08, YT-09, YT-11 | CANDIDATE |
| seed_youtube_channel_02 | YouTube channel | YT-10 | videos[0].channel.id; videos[0].channel.handle; videos[0].id | YT-01, YT-02, YT-03, YT-04, YT-05, YT-06 | CANDIDATE |
| seed_youtube_continuation_01 | YouTube continuation token | YT-10 | continuationToken | YT-13 | CANDIDATE |
| seed_facebook_post_01 | Facebook post URL | G-01 | results[7].url | FB-06, FB-08 | CANDIDATE |
| seed_facebook_ad_01 | Facebook ad | FBA-03 | searchResults[0].ad_archive_id; searchResults[0].url; searchResults[0].page_id; searchResults[0].page_name | FBA-01, FBA-02 | CANDIDATE |
| seed_facebook_ad_page_01 | Facebook ad page/company | FBA-05 | searchResults[0].page_id; searchResults[0].page_alias; searchResults[0].name | FBA-04 | CANDIDATE |
| seed_google_advertiser_01 | Google Ads advertiser | GAD-03 | advertisers[0].advertiser_id; advertisers[0].name; advertisers[0].region | GAD-01 | CANDIDATE |
| seed_reddit_post_01 | Reddit post | RD-03 | posts[0].id; posts[0].url | RD-04 | CANDIDATE |
| seed_reddit_video_post_01 | Reddit video post | RD-02 | posts[19].id; posts[19].url; posts[19].is_video | RD-05 | CANDIDATE |
| seed_pinterest_pin_01 | Pinterest pin | PIN-01 | pins[0].id; pins[0].url | PIN-02 | CANDIDATE |
| seed_pinterest_board_01 | Pinterest board | PIN-03 | boards[0].id; boards[0].url | PIN-04 | CANDIDATE |

Existing seed promotions: none. No existing seed was confirmed because no downstream consumer using those seeds returned SUCCESS in this run.

## Mechanical Checks

- Runtime state count check: 29 + 37 + 1 + 30 = 97
- Runtime ledger endpoint coverage: 97 / 97
- Retry Eligible YES = 29
- Retry Eligible UNKNOWN = 8
- Potential classification review needed: not evaluated in this phase; no changes made to L0 classification.

## Runtime Round 2 Update — attempt-002

- Runtime Attempted = 44
- SUCCESS = 28
- HTTP_ERROR = 16
- TRANSPORT_ERROR = 0
- CONFIG_ERROR = 0
- Total Credits Charged This Run = 53
- Last Credits Remaining = 23922
- Recovered From Previous HTTP_ERROR = 21
- Newly Executed SUCCESS = 7
- Seeds Promoted To CONFIRMED = 9
- New Seeds Found = 1
- Updated Runtime Coverage = 82 / 97
- Latest SUCCESS = 57
- Latest HTTP_ERROR = 24
- Latest BLOCKED_PROVIDER = 1
- Latest NOT_RUN = 15
- Updated Input Readiness READY = 82
- Updated Input Readiness NEEDS_SEED = 14
- Updated Input Readiness NEEDS_INPUT = 0
- Updated Input Readiness BLOCKED_PROVIDER = 1

### Latest Runtime Ledger After Round 2

| Endpoint ID | Endpoint Name | Latest Runtime State | Attempt Count | Latest HTTP Status | Latest Credits Charged | Notes |
|---|---|---|---|---|---|---|
| TT-01 | Profile | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| TT-02 | Profile Region | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| TT-03 | User's Audience Demographics | SUCCESS | 2 | 200 | 26 | Recovered after parameter wiring fix. |
| TT-04 | Collection Videos | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-05 | Profile Videos | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| TT-06 | Video Info | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-07 | Transcript | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-08 | Live | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| TT-09 | Live Info | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-10 | Comments | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-11 | Comment Replies | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-12 | Following | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| TT-13 | Followers | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| TT-14 | Search Users | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-15 | Search Suggestions | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-16 | Search by Hashtag | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-17 | Search by Keyword | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-18 | Top Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-19 | Get Popular Creators | BLOCKED_PROVIDER | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| TT-20 | Get Song Details | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| TT-21 | TikToks Using Song | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| TT-22 | Trending Feed | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| SHOP-01 | Shop Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| SHOP-02 | Shop Products | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| SHOP-03 | Product Details | HTTP_ERROR | 2 | 500 | 0 | Round 2 still HTTP_ERROR: error=internal_server_error; errorStatus=500; message=Request failed with status code 400 |
| SHOP-04 | Product Reviews | HTTP_ERROR | 2 | 500 | 0 | Round 2 still HTTP_ERROR: error=internal_server_error; errorStatus=500; message=Request failed with status code 400 |
| SHOP-05 | User Showcase | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| AD-01 | Ad Library Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| AD-02 | Ad Library Ad | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| IG-01 | Profile | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| IG-02 | Basic Profile | SUCCESS | 1 | 200 | 1 | First runtime attempt in round 2. |
| IG-03 | Posts | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| IG-04 | User Tagged Posts | SUCCESS | 1 | 200 | 1 | First runtime attempt in round 2. |
| IG-05 | Reels | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| IG-06 | Post/Reel Info | HTTP_ERROR | 2 | 500 | 0 | Round 2 still HTTP_ERROR: error=internal_server_error; errorStatus=500; message=The URL (https://https%3A%2F%2Fwww.instagram.com%2Freel%2FDbzDIuqNXu3%2F) couldn't be parsed. |
| IG-07 | Transcript | HTTP_ERROR | 2 | 404 | 0 | Round 2 still HTTP_ERROR: error=not_found; errorStatus=404; message=Shoot, post does not have a video |
| IG-08 | Search Instagram | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| IG-09 | Popular Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| IG-10 | Search Hashtag Posts | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| IG-11 | Search Instagram Profiles | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| IG-12 | Search Reels | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| IG-13 | Get Reels By Audio Id | SUCCESS | 1 | 200 | 1 | First runtime attempt in round 2. |
| IG-14 | Trending Reels | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| IG-15 | Comments | HTTP_ERROR | 2 | 500 | 0 | Round 2 still HTTP_ERROR: error=internal_server_error; errorStatus=500; message=Shoot, IG is blocking us. Try again and it should work. |
| IG-16 | Comment Replies | HTTP_ERROR | 1 | 500 | 0 | First runtime attempt in round 2. |
| IG-17 | Story Highlights | SUCCESS | 1 | 200 | 1 | First runtime attempt in round 2. |
| IG-18 | Highlights Details | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| IG-19 | Embed HTML | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| YT-01 | Channel Details | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| YT-02 | Channel Videos | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| YT-03 | Channel Playlists | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| YT-04 | Channel Lives | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| YT-05 | Channel Community Posts | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| YT-06 | Channel Shorts | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| YT-07 | Video/Short Details | HTTP_ERROR | 2 | 404 | 0 | Round 2 still HTTP_ERROR: error=not_found; errorStatus=404; message=Video unavailable |
| YT-08 | Transcript | SUCCESS | 2 | 200 | 1 | Recovered after parameter wiring fix. |
| YT-09 | Video Sponsors | HTTP_ERROR | 2 | 404 | 0 | Round 2 still HTTP_ERROR: error=not_found; errorStatus=404; message=Video unavailable |
| YT-10 | Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| YT-11 | Comments | HTTP_ERROR | 2 | 404 | 0 | Round 2 still HTTP_ERROR: error=not_found; errorStatus=404; message=Hmmm I don't think the video exists. |
| YT-12 | Search by Hashtag | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| YT-13 | Comment Replies | HTTP_ERROR | 1 | 500 | 0 | First runtime attempt in round 2. |
| YT-14 | Trending Shorts | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| YT-15 | Playlist | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| YT-16 | Community Post Details | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-01 | Profile | HTTP_ERROR | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-02 | Profile Reels | HTTP_ERROR | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-03 | Profile Photos | HTTP_ERROR | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-04 | Profile Posts | HTTP_ERROR | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-05 | Profile Events | HTTP_ERROR | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-06 | Post | HTTP_ERROR | 1 | 500 | 0 | First runtime attempt in round 2. |
| FB-07 | Transcript | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-08 | Comments | HTTP_ERROR | 1 | 500 | 0 | First runtime attempt in round 2. |
| FB-09 | Comment Replies | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-10 | Facebook Group Info | HTTP_ERROR | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FB-11 | Facebook Group Posts | HTTP_ERROR | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FBM-01 | Marketplace Location Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FBM-02 | Marketplace Search | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| FBA-01 | Ad Details | SUCCESS | 1 | 200 | 1 | First runtime attempt in round 2. |
| FBA-02 | Ad Transcript | SUCCESS | 1 | 200 | 1 | First runtime attempt in round 2. |
| FBA-03 | Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FBA-04 | Company Ads | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| FBA-05 | Search for Companies | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| G-01 | Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| GAD-01 | Company Ads | SUCCESS | 1 | 200 | 1 | First runtime attempt in round 2. |
| GAD-02 | Ad Details | NOT_RUN | 0 | UNCHANGED | UNCHANGED | UNCHANGED |
| GAD-03 | Advertiser Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| AMZ-01 | Amazon Shop page | HTTP_ERROR | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| RD-01 | Subreddit Details | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| RD-02 | Subreddit Posts | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| RD-03 | Subreddit Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| RD-04 | Post Comments | HTTP_ERROR | 1 | 400 | 0 | First runtime attempt in round 2. |
| RD-05 | Post Transcript | HTTP_ERROR | 1 | 400 | 0 | First runtime attempt in round 2. |
| RD-06 | Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| PIN-01 | Search | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| PIN-02 | Pin | HTTP_ERROR | 1 | 500 | 0 | First runtime attempt in round 2. |
| PIN-03 | User Boards | SUCCESS | 1 | UNCHANGED | UNCHANGED | UNCHANGED |
| PIN-04 | Board | HTTP_ERROR | 1 | 500 | 0 | First runtime attempt in round 2. |

### Round 2 HTTP_ERROR Endpoints

| Endpoint | HTTP Status | Error Summary |
|---|---|---|
| FB-06 | 500 | error=internal_server_error; errorStatus=500; message=The URL (https%3A%2F%2Fwww.facebook.com%2Fgroups%2F323188924137202%2Fposts%2F801917919597631%2F) couldn't be parsed. |
| FB-08 | 500 | error=internal_server_error; errorStatus=500; message=The URL (https%3A%2F%2Fwww.facebook.com%2Fgroups%2F323188924137202%2Fposts%2F801917919597631%2F) couldn't be parsed. |
| IG-06 | 500 | error=internal_server_error; errorStatus=500; message=The URL (https://https%3A%2F%2Fwww.instagram.com%2Freel%2FDbzDIuqNXu3%2F) couldn't be parsed. |
| IG-07 | 404 | error=not_found; errorStatus=404; message=Shoot, post does not have a video |
| IG-15 | 500 | error=internal_server_error; errorStatus=500; message=Shoot, IG is blocking us. Try again and it should work. |
| IG-16 | 500 | error=internal_server_error; errorStatus=500; message=Shoot, IG is blocking us. Try again and it should work. |
| PIN-02 | 500 | error=internal_server_error; errorStatus=500; message=Error fetching Pinterest pin: The URL (https%3A%2F%2Fwww.pinterest.com%2Fpin%2FF1cax9dy) couldn't be parsed. |
| PIN-04 | 500 | error=internal_server_error; errorStatus=500; message=Error scraping Pinterest board: Error getting board details: Invalid URL |
| RD-04 | 400 | error=bad_request; errorStatus=400; message=You must provide a url that includes https |
| RD-05 | 400 | error=bad_request; errorStatus=400; message=You must provide a Reddit post url |
| SHOP-03 | 500 | error=internal_server_error; errorStatus=500; message=Request failed with status code 400 |
| SHOP-04 | 500 | error=internal_server_error; errorStatus=500; message=Request failed with status code 400 |
| YT-07 | 404 | error=not_found; errorStatus=404; message=Video unavailable |
| YT-09 | 404 | error=not_found; errorStatus=404; message=Video unavailable |
| YT-11 | 404 | error=not_found; errorStatus=404; message=Hmmm I don't think the video exists. |
| YT-13 | 500 | error=internal_server_error; errorStatus=500; message=Cannot use 'in' operator to search for 'continuationItems' in undefined |

### Round 2 New Seed Extraction

| Seed ID | Seed Type | Source Endpoint | Raw Field Path | Intended Consumer Endpoints | Status |
|---|---|---|---|---|---|
| seed_google_ad_url_01 | Google Ads ad URL | GAD-01 | ads[0].adUrl; ads[0].creativeId; ads[0].advertiserId | GAD-02 | CANDIDATE |

### Remaining NEEDS_SEED After Round 2

TT-04, TT-06, TT-07, TT-09, TT-10, TT-11, SHOP-02, AD-02, IG-18, YT-15, YT-16, FB-07, FB-09, FBM-02
