# 05 — 97 API L0 Candidate Classification

- **Status:** Candidate Baseline Preserved / L0 Runtime Calibration Completed
- **Source of Truth:** `01_97_API_资产总表.md`
- **Access Provider:** `Scrape Creators`（固定元数据，不作为 97 API 的分类轴）
- **Coverage:** 97 / 97 endpoints
- **Rule:** 严格按 7 个维度分类：Original Source / Surface / Resource / Capability / Evidence Role / Business Question / Risk / Boundary
- **Runtime Rule:** 已通过冻结的 Runtime Reconnaissance evidence 将 97 / 97 候选分类校准为 `CONFIRMED / CORRECTED / UNKNOWN`
- **Runtime Calibration Coverage:** 97 / 97 endpoints
- **Runtime Calibration Result:** CONFIRMED = 92 / CORRECTED = 0 / UNKNOWN = 5 / RULE_CONFLICT = 0
- **Generality Result:** `SUPPORTED_BY_FULL_RUN`
- **Important:** 本文件不创造 Runtime 事实；`01` 未证明的内容保持为候选判断或边界。

## 7 个分类维度

1. **Original Source** — 数据原本属于哪个平台。
2. **Surface** — 原平台中的业务面或数据面。
3. **Resource** — Endpoint 主要操作或返回的实体。
4. **Capability** — Endpoint 对该实体执行的主要动作。
5. **Evidence Role** — 该数据在 Evidence Platform 中可能承担的证据角色。
6. **Business Question** — 该 Endpoint 可以帮助回答的有限业务问题。
7. **Risk / Boundary** — 最容易被错误解释成什么；哪些结论不能推出。

## 97 / 97 全量候选分类


| Endpoint ID | Endpoint                     | Original Source | Surface              | Resource             | Capability     | Evidence Role                              | Business Question                       | Risk / Boundary                      |
| ----------- | ---------------------------- | --------------- | -------------------- | -------------------- | -------------- | ------------------------------------------ | --------------------------------------- | ------------------------------------ |
| TT-01       | Profile                      | TikTok          | TikTok               | ACCOUNT              | GET_DETAIL     | Context / Discovery                        | 这个公开账号是谁、有哪些公开资料？                       | 不能证明真实身份、购买人群                        |
| TT-02       | Profile Region               | TikTok          | TikTok               | ACCOUNT              | GET_ATTRIBUTE  | Context / Discovery                        | 账号有哪些公开地区线索？                            | 账号地区≠受众市场≠买家市场                       |
| TT-03       | User's Audience Demographics | TikTok          | TikTok               | ACCOUNT              | GET_ATTRIBUTE  | Context / Discovery                        | 公开受众国家分布怎样？                             | 不能当作真实购买人群                           |
| TT-04       | Collection Videos            | TikTok          | TikTok               | CONTENT              | LIST           | Content Supply                             | 某 Collection 里有哪些公开视频？                  | Collection 不代表市场需求；不保证全量             |
| TT-05       | Profile Videos               | TikTok          | TikTok               | CONTENT              | LIST           | Content Supply                             | 某账号有哪些公开视频？                             | 不能保证完整历史内容                           |
| TT-06       | Video Info                   | TikTok          | TikTok               | CONTENT              | GET_DETAIL     | Content Supply + Public Performance        | 单条视频有哪些公开详情和指标？                         | 不能证明转化或创意因果                          |
| TT-07       | Transcript                   | TikTok          | TikTok               | TRANSCRIPT           | GET_TRANSCRIPT | Content Expression                         | 视频说了什么？                                 | 转写文本不等于原始语音绝对真值                      |
| TT-08       | Live                         | TikTok          | TikTok               | LIVE                 | GET_DETAIL     | Content Supply                             | 某账号当前是否有公开直播？                           | 直播可见性不证明销售                           |
| TT-09       | Live Info                    | TikTok          | TikTok               | LIVE                 | GET_DETAIL     | Public Performance                         | 直播间有哪些公开状态和指标？                          | 不能证明 GMV、真实转化                        |
| TT-10       | Comments                     | TikTok          | TikTok               | COMMENT              | LIST           | Consumer Voice                             | 公开评论在讨论什么？                              | 评论样本不代表全部消费者                         |
| TT-11       | Comment Replies              | TikTok          | TikTok               | COMMENT              | LIST           | Consumer Voice                             | 某评论下有哪些公开回复？                            | 不能保证完整讨论链                            |
| TT-12       | Following                    | TikTok          | TikTok               | RELATIONSHIP         | LIST           | Context / Discovery                        | 账号公开关注了谁？                               | 关注关系不等于商业关系                          |
| TT-13       | Followers                    | TikTok          | TikTok               | RELATIONSHIP         | LIST           | Context / Discovery                        | 哪些账号公开关注它？                              | 粉丝不等于买家；不保证全量                        |
| TT-14       | Search Users                 | TikTok          | TikTok               | ACCOUNT              | SEARCH         | Context / Discovery                        | 某关键词能发现哪些账号？                            | 搜索排名不代表业务相关性或全量                      |
| TT-15       | Search Suggestions           | TikTok          | TikTok               | QUERY                | SUGGEST        | Context / Discovery                        | 平台给出哪些查询扩展词？                            | 建议词不证明搜索量或购买需求                       |
| TT-16       | Search by Hashtag            | TikTok          | TikTok               | CONTENT              | SEARCH         | Content Supply                             | 某 hashtag 下有哪些公开视频？                     | Hashtag 不等于真实意图；搜索非全量                |
| TT-17       | Search by Keyword            | TikTok          | TikTok               | CONTENT              | SEARCH         | Content Supply                             | 某关键词下有哪些视频？                             | 搜索样本不代表完整市场                          |
| TT-18       | Top Search                   | TikTok          | TikTok               | CONTENT              | SEARCH         | Content Supply                             | Top Search 返回哪些视频或图集？                   | Top 排名含义和覆盖未知                        |
| TT-19       | Get Popular Creators         | TikTok          | TikTok               | ACCOUNT              | TREND          | Context / Discovery                        | 哪些创作者处于热门集合？                            | 热门≠与产品需求匹配                           |
| TT-20       | Get Song Details             | TikTok          | TikTok               | AUDIO                | GET_DETAIL     | Context / Discovery                        | 某音频是什么？                                 | 音频热度不证明产品需求或版权许可                     |
| TT-21       | TikToks Using Song           | TikTok          | TikTok               | CONTENT              | LIST           | Content Supply                             | 哪些视频使用某音频？                              | 共享音频不代表共同商业意图或全量                     |
| TT-22       | Trending Feed                | TikTok          | TikTok               | CONTENT              | TREND          | Content Supply                             | 当前趋势内容有哪些？                              | 不能保证全局统一、非个性化或固定窗口                   |
| SHOP-01     | Shop Search                  | TikTok          | TikTok Shop          | PRODUCT              | SEARCH         | Commercial Visibility                      | 某关键词有哪些公开商品？                            | 公开搜索不证明销量或市场全量                       |
| SHOP-02     | Shop Products                | TikTok          | TikTok Shop          | PRODUCT              | LIST           | Commercial Visibility                      | 某店铺公开了哪些商品？                             | 列表不证明库存、成交或完整 SKU                    |
| SHOP-03     | Product Details              | TikTok          | TikTok Shop          | PRODUCT              | GET_DETAIL     | Commercial Visibility                      | 某商品有哪些公开详情？                             | 不能证明 GMV、库存或转化                       |
| SHOP-04     | Product Reviews              | TikTok          | TikTok Shop          | REVIEW               | LIST           | Consumer Voice                             | 商品公开评价在说什么？                             | 评价样本不代表全部买家或评价真实性                    |
| SHOP-05     | User Showcase                | TikTok          | TikTok Shop          | PRODUCT              | LIST           | Commercial Visibility                      | 某账号公开挂了哪些商品？                            | 挂车不证明点击、成交或销售归因                      |
| AD-01       | Ad Library Search            | TikTok          | TikTok Ad Library    | AD                   | SEARCH         | Commercial Visibility                      | 有哪些匹配条件的公开广告？                           | 不能证明预算、ROAS、GMV 或全量投放                |
| AD-02       | Ad Library Ad                | TikTok          | TikTok Ad Library    | AD                   | GET_DETAIL     | Commercial Visibility                      | 某公开广告有哪些详情？                             | 不能证明 Spend、Clicks、Conversion         |
| IG-01       | Profile                      | Instagram       | Instagram            | ACCOUNT              | GET_DETAIL     | Context / Discovery                        | 某账号有哪些公开资料？                             | 公开 Profile 不证明真实身份                   |
| IG-02       | Basic Profile                | Instagram       | Instagram            | ACCOUNT              | GET_DETAIL     | Context / Discovery                        | userId 对应哪个公开账号？                        | 不保证完整 Profile 信息                     |
| IG-03       | Posts                        | Instagram       | Instagram            | CONTENT              | LIST           | Content Supply + Public Performance        | 某账号有哪些公开 Posts/Reels？                   | 不保证完整历史；播放量存在 Provider 口径限制          |
| IG-04       | User Tagged Posts            | Instagram       | Instagram            | CONTENT              | LIST           | Content Supply                             | 用户被标记在哪些公开内容？                           | 不保证全部标记内容                            |
| IG-05       | Reels                        | Instagram       | Instagram            | CONTENT              | LIST           | Content Supply + Public Performance        | 某账号有哪些 Reels？                           | Pinned reels 等存在已知覆盖限制               |
| IG-06       | Post/Reel Info               | Instagram       | Instagram            | CONTENT              | GET_DETAIL     | Content Supply + Public Performance        | 单条 Post/Reel 有哪些公开详情？                   | 指标不证明转化；播放量口径有已知限制                   |
| IG-07       | Transcript                   | Instagram       | Instagram            | TRANSCRIPT           | GET_TRANSCRIPT | Content Expression                         | 内容说了什么？                                 | AI 转写存在误差与时长限制                       |
| IG-08       | Search Instagram             | Instagram       | Instagram            | MIXED                | SEARCH         | Context / Discovery                        | 原生搜索能发现哪些用户、标签和地点？                      | 不是帖子搜索；多类型结果覆盖和排序未知                  |
| IG-09       | Popular Search               | Instagram       | Instagram            | CONTENT              | SEARCH         | Content Supply                             | 某主题 Popular 页面有哪些精选内容？                  | 精选结果不代表市场全量                          |
| IG-10       | Search Hashtag Posts         | Instagram       | Instagram            | CONTENT              | SEARCH         | Content Supply                             | Exact hashtag 有哪些 Google-indexed Posts？ | Google-indexed≠Instagram 原生全量        |
| IG-11       | Search Instagram Profiles    | Instagram       | Instagram            | ACCOUNT              | SEARCH         | Context / Discovery                        | 某关键词能发现哪些 Profiles？                     | Google-indexed≠原生完整账号池               |
| IG-12       | Search Reels                 | Instagram       | Instagram            | CONTENT              | SEARCH         | Content Supply                             | 某关键词有哪些 Google-indexed Reels？           | Google-indexed≠原生完整结果                |
| IG-13       | Get Reels By Audio Id        | Instagram       | Instagram            | CONTENT              | LIST           | Content Supply                             | 某 audio_id 关联哪些 Reels？                  | 不能保证所有关联内容                           |
| IG-14       | Trending Reels               | Instagram       | Instagram            | CONTENT              | TREND          | Content Supply                             | 当前有哪些 Trending Reels？                   | 重复、排序和窗口可能波动                         |
| IG-15       | Comments                     | Instagram       | Instagram            | COMMENT              | LIST           | Consumer Voice                             | 评论里有哪些公开反馈？                             | 不保证完整评论总体；Provider 已提示较高错误率          |
| IG-16       | Comment Replies              | Instagram       | Instagram            | COMMENT              | LIST           | Consumer Voice                             | 某评论有哪些回复？                               | 不保证完整回复链                             |
| IG-17       | Story Highlights             | Instagram       | Instagram            | COLLECTION           | LIST           | Content Supply                             | 某账号有哪些 Highlights？                      | 不等于完整 Story 历史                       |
| IG-18       | Highlights Details           | Instagram       | Instagram            | COLLECTION           | GET_DETAIL     | Content Supply                             | 某 Highlight 有哪些公开详情？                    | 不证明完整历史时间线                           |
| IG-19       | Embed HTML                   | Instagram       | Instagram            | EMBED                | GET_EMBED      | NONE                                       | 能否取得 Profile Embed HTML？                | Embed 本身不构成内容表现或用户行为证据               |
| YT-01       | Channel Details              | YouTube         | YouTube              | ACCOUNT              | GET_DETAIL     | Context / Discovery + Public Performance   | Channel 有哪些公开资料和 stats？                 | 不能证明买家画像或指标实时性                       |
| YT-02       | Channel Videos               | YouTube         | YouTube              | CONTENT              | LIST           | Content Supply                             | Channel 有哪些公开视频？                        | 不保证全部历史                              |
| YT-03       | Channel Playlists            | YouTube         | YouTube              | COLLECTION           | LIST           | Content Supply                             | Channel 有哪些 Playlists？                  | 不保证 Playlist 内内容完整性                  |
| YT-04       | Channel Lives                | YouTube         | YouTube              | LIVE                 | LIST           | Content Supply                             | Channel 有哪些直播或历史直播？                     | 不证明直播销售表现                            |
| YT-05       | Channel Community Posts      | YouTube         | YouTube              | CONTENT              | LIST           | Content Supply                             | Channel 有哪些 Community Posts？            | 不保证完整历史                              |
| YT-06       | Channel Shorts               | YouTube         | YouTube              | CONTENT              | LIST           | Content Supply                             | Channel 有哪些 Shorts？                     | 列表详情可能不完整                            |
| YT-07       | Video/Short Details          | YouTube         | YouTube              | CONTENT              | GET_DETAIL     | Content Supply + Public Performance        | 单条 Video/Short 有哪些公开详情？                 | 不证明转化或创意因果                           |
| YT-08       | Transcript                   | YouTube         | YouTube              | TRANSCRIPT           | GET_TRANSCRIPT | Content Expression                         | Video/Short 说了什么？                       | Caption/Transcript 不保证绝对准确或完整        |
| YT-09       | Video Sponsors               | YouTube         | YouTube              | SPONSOR_RELATIONSHIP | GET_ATTRIBUTE  | Commercial Visibility                      | 视频有哪些疑似 Sponsor/推广品牌？                   | Experimental；不是官方 YouTube sponsor 字段 |
| YT-10       | Search                       | YouTube         | YouTube              | MIXED                | SEARCH         | Context / Discovery + Content Supply       | 搜索返回哪些视频、频道、播放列表、Shorts 等？              | 多类型结果覆盖和排序未知                         |
| YT-11       | Comments                     | YouTube         | YouTube              | COMMENT              | LIST           | Consumer Voice                             | 评论在讨论什么？                                | 有 Provider 明确抓取数量上限                  |
| YT-12       | Search by Hashtag            | YouTube         | YouTube              | MIXED                | SEARCH         | Content Supply                             | Hashtag 下有哪些 Videos/Channels/Playlists？ | 不能视为全量；多类型资源混合                       |
| YT-13       | Comment Replies              | YouTube         | YouTube              | COMMENT              | LIST           | Consumer Voice                             | 某评论有哪些回复？                               | Parent linkage 等需 Runtime 验证         |
| YT-14       | Trending Shorts              | YouTube         | YouTube              | CONTENT              | TREND          | Content Supply                             | 当前有哪些 Trending Shorts？                  | 不保证固定榜单或完整总体                         |
| YT-15       | Playlist                     | YouTube         | YouTube              | CONTENT              | LIST           | Content Supply                             | Playlist 里有哪些视频？                        | 不保证永久稳定或完整                           |
| YT-16       | Community Post Details       | YouTube         | YouTube              | CONTENT              | GET_DETAIL     | Content Supply                             | 某 Community Post 有哪些公开详情？               | 不保证所有社区内容可访问                         |
| FB-01       | Profile                      | Facebook        | Facebook             | ACCOUNT              | GET_DETAIL     | Context / Discovery                        | Page/Profile 有哪些公开资料？                   | 不证明真实主体或买家画像                         |
| FB-02       | Profile Reels                | Facebook        | Facebook             | CONTENT              | LIST           | Content Supply + Public Performance        | Page 有哪些 Reels？                         | Pagination/指标存在 Provider 限制          |
| FB-03       | Profile Photos               | Facebook        | Facebook             | CONTENT              | LIST           | Content Supply                             | Page 有哪些 Photos？                        | 不保证全部历史                              |
| FB-04       | Profile Posts                | Facebook        | Facebook             | CONTENT              | LIST           | Content Supply                             | Page 有哪些公开 Posts？                       | 仅代表公开/无痕可见范围                         |
| FB-05       | Profile Events               | Facebook        | Facebook             | EVENT                | LIST           | Context / Discovery                        | Page 有哪些公开 Events？                      | 不证明报名、到场或转化                          |
| FB-06       | Post                         | Facebook        | Facebook             | CONTENT              | GET_DETAIL     | Content Supply + Public Performance        | 某 Post/Reel 有哪些公开详情？                    | View Count 有已知口径限制；不证明转化             |
| FB-07       | Transcript                   | Facebook        | Facebook             | TRANSCRIPT           | GET_TRANSCRIPT | Content Expression                         | 视频说了什么？                                 | Provider 明确存在时长限制                    |
| FB-08       | Comments                     | Facebook        | Facebook             | COMMENT              | LIST           | Consumer Voice                             | 评论在讨论什么？                                | 不保证完整评论总体                            |
| FB-09       | Comment Replies              | Facebook        | Facebook             | COMMENT              | LIST           | Consumer Voice                             | 某评论有哪些回复？                               | 不保证完整上下文                             |
| FB-10       | Facebook Group Info          | Facebook        | Facebook             | COMMUNITY            | GET_DETAIL     | Context / Discovery                        | Group 有哪些公开信息？                          | 不证明成员画像或活跃全量                         |
| FB-11       | Facebook Group Posts         | Facebook        | Facebook             | CONTENT              | LIST           | Content Supply                             | Group 有哪些公开 Posts？                      | 不保证全部讨论                              |
| FBM-01      | Marketplace Location Search  | Facebook        | Facebook Marketplace | LOCATION             | SEARCH         | Context / Discovery                        | 哪些地点可用于 Marketplace Search？             | 坐标不等于商业市场边界                          |
| FBM-02      | Marketplace Search           | Facebook        | Facebook Marketplace | LISTING              | SEARCH         | Commercial Visibility                      | 某地点/关键词有哪些公开 Listings？                  | 不证明实时库存、成交或市场全量                      |
| FBA-01      | Ad Details                   | Facebook        | Facebook Ad Library  | AD                   | GET_DETAIL     | Commercial Visibility                      | 某广告有哪些公开详情？                             | 不证明 Spend、ROAS、GMV                   |
| FBA-02      | Ad Transcript                | Facebook        | Facebook Ad Library  | TRANSCRIPT           | GET_TRANSCRIPT | Commercial Visibility + Content Expression | 广告视频说了什么？                               | 不证明广告效果；转写不保证绝对准确                    |
| FBA-03      | Search                       | Facebook        | Facebook Ad Library  | AD                   | SEARCH         | Commercial Visibility                      | 某关键词有哪些公开广告？                            | 不保证无偏排序或完整投放                         |
| FBA-04      | Company Ads                  | Facebook        | Facebook Ad Library  | AD                   | LIST           | Commercial Visibility                      | 某公司有哪些公开广告？                             | 不证明完整投放历史或 Spend                     |
| FBA-05      | Search for Companies         | Facebook        | Facebook Ad Library  | ADVERTISER           | SEARCH         | Context / Discovery                        | 公司名对应哪些 Ad Library Page？                | 不证明企业主体真实性                           |
| G-01        | Search                       | Google          | Google               | WEB_RESULT           | SEARCH         | Context / Discovery                        | Google 有哪些公开搜索结果？                       | 不代表 Web 全量或稳定排名                      |
| GAD-01      | Company Ads                  | Google          | Google Ad Library    | AD                   | LIST           | Commercial Visibility                      | 某公司有哪些公开 Google Ads？                    | 不证明全部广告、Spend 或转化                    |
| GAD-02      | Ad Details                   | Google          | Google Ad Library    | AD                   | GET_DETAIL     | Commercial Visibility                      | 某广告有哪些公开详情？                             | OCR 文本可能不准确；不证明广告效果                  |
| GAD-03      | Advertiser Search            | Google          | Google Ad Library    | ADVERTISER           | SEARCH         | Context / Discovery                        | 公司对应哪个 Advertiser ID？                   | 不保证所有地区均可见或完整                        |
| AMZ-01      | Amazon Shop page             | Amazon          | Amazon Shop          | SHOP                 | GET_DETAIL     | Commercial Visibility                      | Creator Amazon Shop 有哪些公开商品和信息？         | 不能上推为通用 Amazon 搜索/商品/Review 能力       |
| RD-01       | Subreddit Details            | Reddit          | Reddit               | COMMUNITY            | GET_DETAIL     | Context / Discovery                        | Subreddit 有哪些公开属性？                      | 不证明成员画像或实时活跃全量                       |
| RD-02       | Subreddit Posts              | Reddit          | Reddit               | CONTENT              | LIST           | Content Supply + Public Performance        | Subreddit 有哪些 Posts 和公开互动？              | 不代表社区全量                              |
| RD-03       | Subreddit Search             | Reddit          | Reddit               | MIXED                | SEARCH         | Content Supply                             | Subreddit 内有哪些匹配 Posts/Comments/Media？  | 搜索覆盖和排序未知；多类型资源混合                    |
| RD-04       | Post Comments                | Reddit          | Reddit               | COMMENT              | LIST           | Consumer Voice                             | Post 评论在讨论什么？                           | 长线程可能不完整；不代表全部消费者                    |
| RD-05       | Post Transcript              | Reddit          | Reddit               | TRANSCRIPT           | GET_TRANSCRIPT | Content Expression                         | Reddit Video Post 说了什么？                 | 转写不保证绝对准确                            |
| RD-06       | Search                       | Reddit          | Reddit               | CONTENT              | SEARCH         | Content Supply                             | Reddit 全站有哪些匹配 Posts？                   | 搜索样本不代表需求总体                          |
| PIN-01      | Search                       | Pinterest       | Pinterest            | CONTENT              | SEARCH         | Content Supply                             | 某关键词有哪些 Pins？                           | 不保证全量或稳定排名                           |
| PIN-02      | Pin                          | Pinterest       | Pinterest            | CONTENT              | GET_DETAIL     | Content Supply                             | 单个 Pin 有哪些公开详情？                         | 不保证来源/互动字段完整                         |
| PIN-03      | User Boards                  | Pinterest       | Pinterest            | COLLECTION           | LIST           | Content Supply                             | 用户有哪些 Boards？                           | 不包含私有或不可见 Board                      |
| PIN-04      | Board                        | Pinterest       | Pinterest            | CONTENT              | LIST           | Content Supply                             | Board 里有哪些 Pins？                        | 不保证完整历史或固定排序                         |

## L0 Runtime Calibration Result

The candidate table above is preserved as the pre-runtime baseline.
Runtime calibration uses frozen Runtime Reconnaissance evidence.
Resource and Capability are the primary dimensions driving Overall Status.
Secondary-dimension wording changes alone do not change Overall Status.
Blocked endpoints without normal business responses remain UNKNOWN rather than being inferred from Candidate values.

| Endpoint ID | Overall | Resource | Resource Status | Capability | Capability Status | Secondary Corrections | UNKNOWN Reason | Evidence |
|---|---|---|---|---|---|---|---|---|
| TT-01 | CONFIRMED | ACCOUNT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/TT-01/attempt-002/summary.json |
| TT-02 | CONFIRMED | ACCOUNT | CONFIRMED | GET_ATTRIBUTE | CONFIRMED | NONE | NONE | research/runtime/results/TT-02/attempt-002/summary.json |
| TT-03 | CONFIRMED | ACCOUNT | CONFIRMED | GET_ATTRIBUTE | CONFIRMED | NONE | NONE | research/runtime/results/TT-03/attempt-002/summary.json |
| TT-04 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NONE | BLOCKED_SEED | docs/08_97_API_RUNTIME_SMOKE_RESULTS.md#Final Exceptions |
| TT-05 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/TT-05/attempt-002/summary.json |
| TT-06 | CONFIRMED | CONTENT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/TT-06/attempt-001/summary.json |
| TT-07 | CONFIRMED | TRANSCRIPT | CONFIRMED | GET_TRANSCRIPT | CONFIRMED | NONE | NONE | research/runtime/results/TT-07/attempt-001/summary.json |
| TT-08 | CONFIRMED | LIVE | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/TT-08/attempt-030/summary.json |
| TT-09 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NONE | BLOCKED_RESOURCE | docs/08_97_API_RUNTIME_SMOKE_RESULTS.md#Final Exceptions |
| TT-10 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/TT-10/attempt-001/summary.json |
| TT-11 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/TT-11/attempt-001/summary.json |
| TT-12 | CONFIRMED | RELATIONSHIP | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/TT-12/attempt-002/summary.json |
| TT-13 | CONFIRMED | RELATIONSHIP | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/TT-13/attempt-002/summary.json |
| TT-14 | CONFIRMED | ACCOUNT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/TT-14/summary.json |
| TT-15 | CONFIRMED | QUERY | CONFIRMED | SUGGEST | CONFIRMED | NONE | NONE | research/runtime/results/TT-15/summary.json |
| TT-16 | CONFIRMED | CONTENT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/TT-16/summary.json |
| TT-17 | CONFIRMED | CONTENT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/TT-17/attempt-001/summary.json |
| TT-18 | CONFIRMED | CONTENT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/TT-18/summary.json |
| TT-19 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NONE | BLOCKED_PROVIDER | docs/08_97_API_RUNTIME_SMOKE_RESULTS.md#Final Exceptions |
| TT-20 | CONFIRMED | AUDIO | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/TT-20/attempt-002/summary.json |
| TT-21 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/TT-21/attempt-002/summary.json |
| TT-22 | CONFIRMED | CONTENT | CONFIRMED | TREND | CONFIRMED | NONE | NONE | research/runtime/results/TT-22/attempt-001/summary.json |
| SHOP-01 | CONFIRMED | PRODUCT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/SHOP-01/attempt-001/summary.json |
| SHOP-02 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NONE | BLOCKED_SEED | docs/08_97_API_RUNTIME_SMOKE_RESULTS.md#Final Exceptions |
| SHOP-03 | CONFIRMED | PRODUCT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/SHOP-03/attempt-003/summary.json |
| SHOP-04 | CONFIRMED | REVIEW | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/SHOP-04/attempt-003/summary.json |
| SHOP-05 | CONFIRMED | PRODUCT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/SHOP-05/attempt-002/summary.json |
| AD-01 | CONFIRMED | AD | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/AD-01/attempt-007/summary.json |
| AD-02 | CONFIRMED | AD | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/AD-02/attempt-001/summary.json |
| IG-01 | CONFIRMED | ACCOUNT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/IG-01/attempt-002/summary.json |
| IG-02 | CONFIRMED | ACCOUNT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/IG-02/attempt-002/summary.json |
| IG-03 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/IG-03/attempt-002/summary.json |
| IG-04 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/IG-04/attempt-002/summary.json |
| IG-05 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/IG-05/attempt-002/summary.json |
| IG-06 | CONFIRMED | CONTENT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/IG-06/attempt-003/summary.json |
| IG-07 | CONFIRMED | TRANSCRIPT | CONFIRMED | GET_TRANSCRIPT | CONFIRMED | NONE | NONE | research/runtime/results/IG-07/attempt-003/summary.json |
| IG-08 | CONFIRMED | MIXED | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/IG-08/attempt-002/summary.json |
| IG-09 | CONFIRMED | CONTENT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/IG-09/summary.json |
| IG-10 | CONFIRMED | CONTENT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/IG-10/summary.json |
| IG-11 | CONFIRMED | ACCOUNT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/IG-11/summary.json |
| IG-12 | CONFIRMED | CONTENT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/IG-12/summary.json |
| IG-13 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/IG-13/attempt-002/summary.json |
| IG-14 | CONFIRMED | CONTENT | CONFIRMED | TREND | CONFIRMED | NONE | NONE | research/runtime/results/IG-14/attempt-001/summary.json |
| IG-15 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/IG-15/attempt-003/summary.json |
| IG-16 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/IG-16/attempt-003/summary.json |
| IG-17 | CONFIRMED | COLLECTION | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/IG-17/attempt-003/summary.json |
| IG-18 | CONFIRMED | COLLECTION | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/IG-18/attempt-001/summary.json |
| IG-19 | CONFIRMED | EMBED | CONFIRMED | GET_EMBED | CONFIRMED | NONE | NONE | research/runtime/results/IG-19/attempt-002/summary.json |
| YT-01 | CONFIRMED | ACCOUNT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/YT-01/attempt-002/summary.json |
| YT-02 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/YT-02/attempt-002/summary.json |
| YT-03 | CONFIRMED | COLLECTION | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/YT-03/attempt-003/summary.json |
| YT-04 | CONFIRMED | LIVE | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/YT-04/attempt-002/summary.json |
| YT-05 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/YT-05/attempt-003/summary.json |
| YT-06 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/YT-06/attempt-002/summary.json |
| YT-07 | CONFIRMED | CONTENT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/YT-07/attempt-003/summary.json |
| YT-08 | CONFIRMED | TRANSCRIPT | CONFIRMED | GET_TRANSCRIPT | CONFIRMED | NONE | NONE | research/runtime/results/YT-08/attempt-002/summary.json |
| YT-09 | CONFIRMED | SPONSOR_RELATIONSHIP | CONFIRMED | GET_ATTRIBUTE | CONFIRMED | NONE | NONE | research/runtime/results/YT-09/attempt-003/summary.json |
| YT-10 | CONFIRMED | MIXED | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/YT-10/attempt-004/summary.json |
| YT-11 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/YT-11/attempt-003/summary.json |
| YT-12 | CONFIRMED | MIXED | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/YT-12/summary.json |
| YT-13 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/YT-13/attempt-003/summary.json |
| YT-14 | CONFIRMED | CONTENT | CONFIRMED | TREND | CONFIRMED | NONE | NONE | research/runtime/results/YT-14/attempt-001/summary.json |
| YT-15 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/YT-15/attempt-001/summary.json |
| YT-16 | CONFIRMED | CONTENT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/YT-16/attempt-001/summary.json |
| FB-01 | CONFIRMED | ACCOUNT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/FB-01/attempt-002/summary.json |
| FB-02 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/FB-02/attempt-002/summary.json |
| FB-03 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/FB-03/attempt-002/summary.json |
| FB-04 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/FB-04/attempt-002/summary.json |
| FB-05 | CONFIRMED | EVENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/FB-05/attempt-002/summary.json |
| FB-06 | CONFIRMED | CONTENT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/FB-06/attempt-003/summary.json |
| FB-07 | CONFIRMED | TRANSCRIPT | CONFIRMED | GET_TRANSCRIPT | CONFIRMED | NONE | NONE | research/runtime/results/FB-07/attempt-001/summary.json |
| FB-08 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/FB-08/attempt-003/summary.json |
| FB-09 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/FB-09/attempt-001/summary.json |
| FB-10 | CONFIRMED | COMMUNITY | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/FB-10/attempt-002/summary.json |
| FB-11 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/FB-11/attempt-002/summary.json |
| FBM-01 | CONFIRMED | LOCATION | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/FBM-01/attempt-007/summary.json |
| FBM-02 | CONFIRMED | LISTING | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/FBM-02/attempt-001/summary.json |
| FBA-01 | CONFIRMED | AD | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/FBA-01/attempt-002/summary.json |
| FBA-02 | CONFIRMED | TRANSCRIPT | CONFIRMED | GET_TRANSCRIPT | CONFIRMED | NONE | NONE | research/runtime/results/FBA-02/attempt-002/summary.json |
| FBA-03 | CONFIRMED | AD | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/FBA-03/summary.json |
| FBA-04 | CONFIRMED | AD | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/FBA-04/summary.json |
| FBA-05 | CONFIRMED | ADVERTISER | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/FBA-05/summary.json |
| G-01 | CONFIRMED | WEB_RESULT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/G-01/attempt-019/summary.json |
| GAD-01 | CONFIRMED | AD | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/GAD-01/attempt-002/summary.json |
| GAD-02 | CONFIRMED | AD | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/GAD-02/attempt-001/summary.json |
| GAD-03 | CONFIRMED | ADVERTISER | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/GAD-03/summary.json |
| AMZ-01 | CONFIRMED | SHOP | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/AMZ-01/attempt-002/summary.json |
| RD-01 | CONFIRMED | COMMUNITY | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/RD-01/summary.json |
| RD-02 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/RD-02/summary.json |
| RD-03 | CONFIRMED | MIXED | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/RD-03/summary.json |
| RD-04 | CONFIRMED | COMMENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/RD-04/attempt-003/summary.json |
| RD-05 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NONE | BLOCKED_SEED | research/runtime/results/RD-05/attempt-002/summary.json |
| RD-06 | CONFIRMED | CONTENT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/RD-06/attempt-007/summary.json |
| PIN-01 | CONFIRMED | CONTENT | CONFIRMED | SEARCH | CONFIRMED | NONE | NONE | research/runtime/results/PIN-01/summary.json |
| PIN-02 | CONFIRMED | CONTENT | CONFIRMED | GET_DETAIL | CONFIRMED | NONE | NONE | research/runtime/results/PIN-02/attempt-007/summary.json |
| PIN-03 | CONFIRMED | COLLECTION | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/PIN-03/summary.json |
| PIN-04 | CONFIRMED | CONTENT | CONFIRMED | LIST | CONFIRMED | NONE | NONE | research/runtime/results/PIN-04/attempt-003/summary.json |

### UNKNOWN Endpoints

| Endpoint | Final Runtime Disposition | UNKNOWN Reason | Why Classification Remains UNKNOWN |
|---|---|---|---|
| TT-04 | BLOCKED_SEED_UNDISCOVERABLE | BLOCKED_SEED | no normal business response available |
| TT-09 | BLOCKED_RESOURCE_UNAVAILABLE | BLOCKED_RESOURCE | no active live resource observed |
| TT-19 | BLOCKED_PROVIDER | BLOCKED_PROVIDER | provider endpoint unavailable |
| SHOP-02 | BLOCKED_SEED_UNDISCOVERABLE | BLOCKED_SEED | no valid shop seed obtained |
| RD-05 | BLOCKED_SEED_UNDISCOVERABLE | BLOCKED_SEED | no valid Reddit video post page seed obtained |

## Calibration Rule Applicability

| Metric | Result |
|---|---|
| Endpoints Classified Without Rule Conflict | 97 / 97 |
| Resource / Capability Determinate | 92 / 97 |
| Rule Conflict | 0 |
| Generality Result | SUPPORTED_BY_FULL_RUN |

The 5 UNKNOWN endpoints come from Runtime Evidence or resource availability limitations, not from a systemic inability of the 7-dimension calibration framework to express these endpoints.
`SUPPORTED_BY_FULL_RUN` means the current 97-endpoint full run found no systematic conflict requiring changes to the calibration framework; it is not a claim that the taxonomy is universally correct forever.

## 当前状态与下一阶段

1. 97 / 97 Candidate baseline 已保留。
2. Runtime Reconnaissance 已完成并冻结。
3. 97 / 97 L0 Runtime Calibration 已完成。
4. Calibration 结果：
   - CONFIRMED = 92
   - CORRECTED = 0
   - UNKNOWN = 5
5. L1 Runtime / Contract Smoke 不再是未来任务，已经完成。
6. 下一阶段正式进入 L2 Semantic Validation。
7. L2 负责：
   - Field Semantics
   - Identity
   - Time Semantics
   - Pagination / Coverage
   - Region
   - Missingness
   - Provider-specific semantics
8. L2 不重新推翻已经冻结的 L0 Resource / Capability，除非新的真实 Evidence 形成明确 contradiction。
