# Steam Cleaner Raw Source Inventory

- **Product Seed:** Steam Cleaner
- **当前 JSON Raw 总数:** 28
- **BROAD_REQUIRED:** 10
- **ENRICHMENT_OR_HISTORICAL:** 17
- **OUT_OF_CURRENT_PROFILE:** 1

本清单只说明当前仓库中已经采集完成的 Raw 数据来源和用途。它不修改 `BROAD_PROFILE_V0_1`，也不定义新的 Product、System 或 Data Architecture。

## Raw 数据清单

| Raw 文件 | 平台 | Provider | API / Capability | 数据大概是什么 | 当前角色 |
| --- | --- | --- | --- | --- | --- |
| `data/raw/search/steam_cleaner_page_001.json` | Amazon | SerpApi | Amazon Search | 商品列表、相关搜索、类别和筛选信息 | BROAD_REQUIRED |
| `data/raw/autocomplete/steam_cleaner.json` | Amazon | SerpApi | Amazon Autocomplete | Amazon 搜索建议词 | BROAD_REQUIRED |
| `data/raw/product/B098HZDKXW.json` | Amazon | SerpApi | Amazon Product | 一个代表商品的详情、规格、卖点和有限评论信息 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/google/search/steam_cleaner.json` | Google | SerpApi | Google Search | 搜索结果、商品卡、相关搜索、问题和查询细化信息 | BROAD_REQUIRED |
| `data/raw/google/autocomplete/steam_cleaner.json` | Google | SerpApi | Google Autocomplete | Google 搜索建议词 | BROAD_REQUIRED |
| `data/raw/google/trends/steam_cleaner_related_queries_12m.json` | Google | SerpApi | Google Trends Related Queries | 过去 12 个月的 Top / Rising 相关查询 | BROAD_REQUIRED |
| `data/raw/google/trends/steam_cleaner_timeseries_12m.json` | Google | SerpApi | Google Trends Timeseries | 过去 12 个月的相对趋势时间序列 | BROAD_REQUIRED |
| `data/raw/google/trending_now/us_24h.json` | Google | SerpApi | Google Trends Trending Now | US 过去 24 小时的广泛热门查询，不是 Steam Cleaner 定向结果 | OUT_OF_CURRENT_PROFILE |
| `data/raw/social/tiktok/tt15_search_suggestions/steam_cleaner.json` | TikTok | Scrape Creators | TT-15 Search Suggestions | TikTok 搜索建议词 | BROAD_REQUIRED |
| `data/raw/social/tiktok/tt17_keyword_search/steam_cleaner_page_001.json` | TikTok | Scrape Creators | TT-17 Keyword Search | Steam Cleaner 相关视频、caption 和公开互动信息 | BROAD_REQUIRED |
| `data/raw/social/instagram/ig12_search_reels/steam_cleaner_page_001.json` | Instagram | Scrape Creators | IG-12 Search Reels | Steam Cleaner 相关 Reels、caption 和 embedded comments | BROAD_REQUIRED |
| `data/raw/social/youtube/yt10_search/steam_cleaner_page_001.json` | YouTube | Scrape Creators | YT-10 Search | Steam Cleaner 相关视频和 Shorts 搜索结果 | BROAD_REQUIRED |
| `data/raw/social/p1/tiktok/transcripts/7669466006003207455.json` | TikTok | Scrape Creators | TT-07 Transcript | 人工选择视频的 transcript；当前 `transcript` 为 `null` | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/tiktok/transcripts/7583922571544890655.json` | TikTok | Scrape Creators | TT-07 Transcript | 人工选择视频的语音 transcript | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/tiktok/transcripts/7676320690919771405.json` | TikTok | Scrape Creators | TT-07 Transcript | 人工选择视频的语音 transcript | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/tiktok/transcripts/7668256982226193694.json` | TikTok | Scrape Creators | TT-07 Transcript | 人工选择视频的 transcript；当前 `transcript` 为 `null` | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/tiktok/comments/7583922571544890655_page_001.json` | TikTok | Scrape Creators | TT-10 Comments | 人工选择视频的第一页评论 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/tiktok/comments/7676320690919771405_page_001.json` | TikTok | Scrape Creators | TT-10 Comments | 人工选择视频的第一页评论 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/tiktok/comments/7668256982226193694_page_001.json` | TikTok | Scrape Creators | TT-10 Comments | 人工选择视频的第一页评论 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/instagram/transcripts/3804145279163228627.json` | Instagram | Scrape Creators | IG-07 Transcript | 人工选择 Reel 的音频 transcript | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/instagram/transcripts/3807655409931506530.json` | Instagram | Scrape Creators | IG-07 Transcript | 人工选择 Reel 的 transcript；当前 `text` 为 `null` | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/instagram/transcripts/3867132140526321182.json` | Instagram | Scrape Creators | IG-07 Transcript | 人工选择 Reel 的音频 transcript | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/instagram/comments/3804145279163228627_page_001.json` | Instagram | Scrape Creators | IG-15 Comments | 人工选择 Reel 的第一页评论 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/instagram/comments/3867132140526321182_page_001.json` | Instagram | Scrape Creators | IG-15 Comments | 人工选择 Reel 的第一页评论 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/youtube/details/n9s9iRsYx7E.json` | YouTube | Scrape Creators | YT-07 Video Detail | 人工选择视频的描述、关键词、章节、公开指标和字幕轨道信息 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/youtube/details/mLPp4yIHQTA.json` | YouTube | Scrape Creators | YT-07 Video Detail | 人工选择视频的描述、关键词、章节、公开指标和字幕轨道信息 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/youtube/details/_ilJdUQH5aQ.json` | YouTube | Scrape Creators | YT-07 Video Detail | 人工选择视频的描述、关键词、章节、公开指标和字幕轨道信息 | ENRICHMENT_OR_HISTORICAL |
| `data/raw/social/p1/youtube/details/HPavJgOZl7E.json` | YouTube | Scrape Creators | YT-07 Video Detail | 人工选择 Short 的描述、关键词、章节、公开指标和字幕轨道信息 | ENRICHMENT_OR_HISTORICAL |

## Transcript `null` 备注

当前 Raw 中以下三个 transcript 值实际为 JSON `null`：

- `data/raw/social/p1/tiktok/transcripts/7669466006003207455.json` 的 `transcript`；
- `data/raw/social/p1/tiktok/transcripts/7668256982226193694.json` 的 `transcript`；
- `data/raw/social/p1/instagram/transcripts/3807655409931506530.json` 中 transcript record 的 `text`。

`docs/11` 曾将它们描述为 empty string/text。本清单按当前 Raw 的实际 `null` 记录，不进一步讨论数据合同。

## 给分析人员的说明

- 这些都是已经采集完成的 Steam Cleaner 真实 Raw。
- 本轮任务不要求重新采集。
- 分析人员可以读取全部 28 个 JSON。
- 每条分析结果应尽量保留对应 Raw 文件和平台来源，方便后续复核。
- 当前任务是判断这些已有数据能否形成目标业务结果，而不是验证 API 技术实现。
