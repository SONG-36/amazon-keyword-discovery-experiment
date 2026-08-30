# AMAZON_KEYWORD_DISCOVERY_EXPERIMENT_BASELINE_V0.1.md

## Amazon Keyword Discovery Experiment — Development Baseline V0.1

**Status:** EXPERIMENT BASELINE
**Phase:** Business Validation / Technical Experiment
**Primary Platform:** Amazon US
**Primary Provider:** SerpApi
**Goal:** Candidate Keyword / Concept Discovery
**Not Yet:** Production System / Ecommerce AI OS Module

---

# 1. 项目目标

当前项目不是构建完整的 Amazon 数据平台，也不是直接构建 Ecommerce AI OS。

当前只解决一个明确的运营问题：

> **运营已经有一个候选商品，希望快速理解 Amazon 市场围绕这个商品反复出现哪些需求、场景、卖点、属性和用户痛点，并形成 Candidate Keywords / Concepts。**

例如输入：

```text
Steam Cleaner
```

期望输出：

```text
Grout Cleaning
Car Detailing
Fast Heat-Up
Large Tank
High Pressure
Chemical-Free
Handheld
Steam Power
Reliability
Heating Failure
...
```

这些结果后续由运营人工判断，并可能拿去 Temu 等平台继续验证。

---

# 2. 当前软件边界

当前程序负责：

```text
Candidate Product
↓
Amazon 数据获取
↓
数据清洗
↓
Phrase / Keyword Extraction
↓
Semantic Merge
↓
Cross-product Concept Aggregation
↓
Candidate Keywords
```

当前程序不负责：

```text
自动选品
自动判断商品是否值得卖
Temu 同质化验证
自动 Top 10 决策
GO / NO-GO
完整市场机会评分
完整 Ecommerce AI OS
```

---

# 3. 当前已确认的 Amazon Provider

当前主要使用 SerpApi。

已经盘点出的三个核心 Amazon API：

```text
Amazon Search API
engine=amazon

Amazon Autocomplete API
engine=amazon_autocomplete

Amazon Product API
engine=amazon_product
```

三者职责不同。

---

## 3.1 Amazon Search API

主要作用：

> 获取某个商品关键词在 Amazon 搜索页中的市场结果。

例如：

```text
Steam Cleaner
↓
Search API
```

主要可以得到：

```text
Organic Results
Related Searches
Filters
Featured Products
Product Ads
Sponsored Brands
Video Results
...
```

其中当前最重要的是：

```text
organic_results
related_searches
filters
```

Search API 支持：

```text
page=1
page=2
page=3
...
```

因此可以逐页扩大商品覆盖范围。

这里的 `page`：

> **翻的是 Amazon 商品搜索结果页。**

不是某个 ASIN 的评论页。

---

## 3.2 Amazon Autocomplete API

主要作用：

> 获取 Amazon 搜索框围绕一个核心商品词产生的搜索联想。

例如：

```text
steam cleaner
↓
steam cleaner for car
steam cleaner for home
steam cleaner for carpets
...
```

主要提供：

```text
suggestions
```

它更接近：

> 用户在 Amazon 上可能怎么表达购买需求。

---

## 3.3 Amazon Product API

输入：

```text
ASIN
```

用于进一步获取单个 Amazon Product Page 的结构化数据。

当前确认的主要 Capability 包括：

```text
about_item
item_specifications
product_description
product_details
product_features
product_results

reviews_information

related_products
compare_with_similar
bought_together

prices
purchase_options
other_sellers

videos
similar_product_videos
...
```

当前对 Keyword Discovery 最重要的是：

```text
Product Features
Product Details
Item Specifications
Product Description
Reviews Information
```

---

# 4. Reviews Information 的正确理解

Amazon Product API 中：

```text
reviews_information
```

不能理解成：

> Amazon 全量 Reviews API。

它更接近：

> Amazon Product Page 当前 Review Information 区域的结构化结果。

可能包含：

```text
review summary
AI-generated review insights
customer review information
individual review examples/snippets
authors reviews
other-country reviews
```

但当前没有发现：

```text
review_page
review_cursor
review_limit
review_star_filter
```

等用于获取某 ASIN 全量评论的分页参数。

因此：

```text
商品显示 10,000+ Ratings
≠
Product API 返回 10,000 条 Review Text
```

当前更合理的理解是：

```text
大量用户评价
↓
Amazon Review Summary / Insights
↓
少量代表性 Review Snippets
↓
SerpApi reviews_information
```

因此它适合：

> **Review Insight / Pain Point Discovery**

但不能证明可以完成：

> **Full Review Corpus Collection**

---

# 5. 当前核心采集策略：Broad First

当前首先验证：

> **对于“品类关键词发现”，商品覆盖广度是否比单个 ASIN 评论深度更加重要。**

这是当前工作假设，不是已经证明的最终规则。

核心流程：

```mermaid
flowchart TD

    A["Candidate Product<br/>Steam Cleaner"]

    A --> B["Amazon Autocomplete"]

    A --> C["Amazon Search API<br/>page=1...N"]

    C --> D["多个 Search Results / ASIN"]

    D --> E["Amazon Product API"]

    E --> E1["Titles"]
    E --> E2["Features"]
    E --> E3["Details / Specs"]
    E --> E4["Descriptions"]
    E --> E5["Reviews Information"]

    B --> F["Cross-product Evidence"]
    E1 --> F
    E2 --> F
    E3 --> F
    E4 --> F
    E5 --> F

    F --> G["Candidate Concepts"]
```

---

# 6. 为什么优先广度

当前业务不是研究：

> 某一个 ASIN 为什么差评很多。

而是研究：

> Steam Cleaner 这个品类反复出现什么市场概念？

例如单一商品出现：

```text
tank too small
tank too small
tank too small
...
```

不能立即证明：

> Tank Capacity 是整个 Steam Cleaner 品类的核心问题。

但如果不同商品分别出现：

```text
Product A → tank too small
Product B → frequent refilling
Product C → small water capacity
Product D → wish tank was larger
Product E → limited runtime
```

语义归并以后：

```text
TANK CAPACITY
```

就更接近：

> **跨商品、品类级市场概念。**

因此当前重点统计：

```text
某 Concept 出现在多少个不同商品
```

而不是只统计：

```text
一个商品内部这个词出现多少次
```

---

# 7. Selective Deep Dive

广度不是唯一方案。

如果 Broad Analysis 以后发现：

```text
某个重要 Concept 不确定
Review Insights 信息明显不足
运营认为差评信息不够
某些产品问题需要确认
```

再进入第二层：

> **Selective Deep Dive**

流程：

```mermaid
flowchart TD

    A["Broad Analysis"]

    A --> B{"有没有重要但不确定的 Concept？"}

    B -->|"No"| C["Candidate Keywords"]

    B -->|"Yes"| D["选择代表性 ASIN"]

    D --> E["影刀 / Browser Automation"]

    E --> F["多页 Amazon Reviews"]

    F --> G["Review NLP"]

    G --> H["补充 Pain Point / Aspect"]

    H --> C
```

因此当前目标不是：

```text
所有商品
×
所有评论
```

而更可能是：

```text
大量商品
×
较浅信息

+

少量代表商品
×
较深评论
```

---

# 8. 广度和深度需要通过实验决定

当前不提前拍脑袋确定：

```text
必须抓多少页
必须抓多少商品
必须抓多少评论
```

而是看：

> **继续增加数据以后，还能不能产生新的有效 Concept。**

例如 Broad：

```text
20 Products
→ 28 Valid Concepts

40 Products
→ 34

60 Products
→ 35
```

说明继续扩大商品数量的边际价值已经很低。

Deep Review 同理：

```text
50 Reviews
→ 12 new Pain Points

100 Reviews
→ +3

150 Reviews
→ +0
```

这时继续抓评论也没有意义。

未来采集停止条件可以围绕：

> **Concept Saturation / 新概念趋于饱和**

来设计。

---

# 9. NLP Pipeline V0.1

当前不建设完整 NLP Platform。

只建设一个：

> **Amazon Keyword Discovery Experiment Pipeline**

第一版：

```text
Raw Amazon JSON
↓
1. Structure Extraction
↓
2. Relevance Filtering
↓
3. Deduplication
↓
4. Text Normalization
↓
5. Phrase Extraction
↓
6. Frequency / Evidence Aggregation
↓
7. Semantic Merge
↓
8. Cross-product Concept Aggregation
↓
Candidate Concepts
```

如果以后增加 Deep Reviews：

```text
Raw Reviews
↓
Review Cleaning
↓
Aspect / Pain Point Extraction
↓
Semantic Merge
↓
Incremental Concepts
```

---

# 10. Cleaning 与 NLP 必须分开

前四层主要属于 Data Cleaning。

## 10.1 Structure Extraction

将 SerpApi 不同 Response Section 拆开，例如：

```text
organic_results
related_searches
filters
product_features
item_specifications
product_description
reviews_information
```

这一步不需要 AI。

普通 Python 即可。

---

## 10.2 Relevance Filtering

Amazon Search 并不保证所有搜索结果都属于严格目标品类。

例如搜索：

```text
Steam Cleaner
```

可能出现：

```text
Steam Cleaner
Steam Mop
Portable Carpet Cleaner
Carpet Shampooer
Spot Cleaner
```

所以首先要区分：

```text
Target Product
Related Product
Irrelevant Product
```

否则后续关键词会被邻近品类污染。

---

## 10.3 Deduplication

真实 Search Results 中可能存在：

```text
不同 ASIN
但标题完全相同

或

高度相似商品重复出现
```

如果不先去重：

> 高频统计会被重复商品人为放大。

---

## 10.4 Text Normalization

处理：

```text
大小写
空格
Unicode
HTML
无意义格式字符
部分标点
```

但不能粗暴删除：

```text
15s
350ml
58 PSI
293°F
23FT
```

因为它们本身可能代表：

```text
Heat-up Time
Tank Capacity
Steam Pressure
Temperature
Cord Length
```

---

# 11. 第一版推荐开源组件

当前不自己重新实现成熟 NLP 算法。

推荐：

| 任务 | 工具 |
|---|---|
| Data Processing | Python + pandas / Polars |
| Schema | Pydantic |
| Basic NLP | spaCy |
| Fuzzy Matching | RapidFuzz |
| Keyphrase Extraction | KeyBERT |
| Semantic Embedding | Sentence Transformers |
| Clustering | scikit-learn |
| Review Aspect Analysis | PyABSA（后续） |
| High-level Semantic Decision | LLM |

---

## 11.1 spaCy

主要用于：

```text
Tokenization
POS
Noun Phrase / Chunk Extraction
```

帮助从文本中产生：

```text
large water tank
high pressure
car detailing
hard floor
steam cleaner
```

等基础 Phrase Candidates。

---

## 11.2 RapidFuzz

主要解决字符串层面重复：

```text
fast heat up
fast heat-up

steam cleaner
steam-cleaner
```

用于：

```text
Exact / Near Duplicate Cleaning
```

---

## 11.3 KeyBERT

主要承担：

> Keyword / Keyphrase Extraction。

从 Product Title、Features、Description 等文本中提取较有代表性的 Phrase。

它属于：

```text
Phrase Candidate Extraction / Ranking
```

而不是最终 Concept Engine。

---

## 11.4 Sentence Transformers

这是当前最重要的 Semantic Layer。

处理：

```text
fast heating
quick heat-up
rapid heating
15s heat-up
```

这种字符串不同、语义接近的表达。

以及：

```text
car cleaning
car detailing
vehicle interior cleaning
```

通过 Embedding + Similarity / Clustering：

```text
FAST HEAT-UP

CAR CLEANING
```

---

## 11.5 scikit-learn

第一版用于简单聚类，例如：

```text
Agglomerative Clustering
```

当前不急着使用复杂 Topic Modeling。

---

# 12. 暂不引入 BERTopic

BERTopic 当前不是第一版必需。

它更适合未来：

```text
几千 / 几万条 Reviews
TikTok Captions
Instagram
Google
Amazon
```

同时进入系统以后做大规模 Topic Modeling。

当前数据规模和实验目标不需要这么重。

---

# 13. Reviews 深挖以后再考虑 PyABSA

如果后续真正获取大量 Review Text，再测试：

> Aspect-Based Sentiment Analysis

例如：

```text
The steam is powerful,
but the tank is too small.
```

目标不是简单输出：

```text
Negative
```

而是：

```text
Steam Power
→ Positive

Tank Capacity
→ Negative
```

这种结构才对业务有价值。

第一版暂不提前实现。

---

# 14. 自研代码真正应该负责什么

项目真正需要自己拥有的不是 NLP 算法。

而是：

```text
Amazon Data Adapter
Relevance Rules
Evidence Preservation
Cross-product Statistics
Concept Aggregation
Experiment Evaluation
Saturation Detection
```

例如最终输出：

```text
Concept:
FAST HEAT-UP

Variants:
- fast heat-up
- quick heating
- rapid heat
- 10s heat-up
- 15s heating

Observed Products:
27 / 45

Evidence Sources:
- Product Title
- Product Features
- Specifications

Example ASINs:
...
```

这里：

> `27 / 45 Products`

这样的跨商品证据，比普通词频更加接近当前业务需求。

---

# 15. LLM 的位置

第一版不采用：

```text
整个 Amazon JSON
↓
LLM
↓
直接输出高频词
```

因为这样会导致：

```text
不可复现
频次不可靠
证据难追溯
难调试
```

LLM 更适合最后一层：

```text
Cluster:
fast heat up
quick heating
rapid heat
15s heat-up

↓ LLM

Canonical Concept:
FAST HEAT-UP

Category:
Product Feature
```

或者：

```text
Need
Use Case
Selling Point
Attribute
Pain Point
```

分类。

---

# 16. V0.1 实验结构

```text
Amazon Keyword Discovery Experiment

Broad Track
├── Amazon Autocomplete
├── Amazon Search page 1...N
├── ASIN Collection
├── Product API
├── Review Insights
└── Cross-product Concepts

Selective Deep Track
├── Select Representative ASINs
├── Browser / 影刀 Reviews
├── Review NLP
└── Incremental Concepts

Evaluation
├── Broad Only
├── Deep Only
└── Broad + Deep
```

---

# 17. 第一轮真正需要验证的问题

不是：

> 哪个 NLP 模型最先进？

而是：

### E1 — 广度有没有价值

增加不同商品以后：

> Candidate Concepts 是否越来越稳定？

### E2 — Review Insights 是否已经足够

Product API 自带：

```text
reviews_information
```

能不能提供足够有价值的 Pain Point？

### E3 — 深挖 Reviews 的边际价值

加入大量原始 Reviews 后：

> 是否产生明显新的、有业务价值的 Concept？

### E4 — 哪些数据源最有价值

比较：

```text
Autocomplete
Related Searches
Product Titles
Features
Specifications
Review Insights
Deep Reviews
```

分别贡献多少有效 Concept。

### E5 — 运营最终是否真正使用

最终最重要的验收不是 NLP Metric。

而是：

> 运营会不会把这些 Candidate Keywords 真正拿去做下一步 Temu 搜索和商品判断？

---

# 18. 当前明确不做

V0.1 不做：

```text
完整 Ecommerce AI OS

生产级 Provider Router

完整 Amazon 数据仓库

Amazon 全量评论数据库

所有商品所有评论

复杂 Ranking Model

自动 Top 10

自动选品

Temu 同质化分析

GO / NO-GO

Knowledge Graph

Vector Database

RAG

Agent Framework

模型训练

复杂 Topic Modeling
```

---

# 19. 当前开发定位

当前工程不是：

```text
Production Application
```

而是：

> **Experiment Harness / 实验工程**

需要做到：

```text
数据可重复输入
算法容易替换
参数容易调整
每轮结果可以比较
原始 Evidence 可以追溯
```

这样才能测试：

```text
KeyBERT 要不要保留？
Embedding Model 换了以后效果如何？
Similarity Threshold 应该多少？
20 个商品和 60 个商品差别多大？
Reviews 加进来以后增加了什么？
```

---

# 20. 下一阶段

下一步从 0 在 VSCode 创建新的实验工程。

第一阶段不要直接开发 NLP。

建议顺序：

```text
Step 1
创建项目骨架和实验文档

Step 2
接入 / 导入已有 SerpApi Amazon Raw JSON

Step 3
完成 Structure Extraction

Step 4
完成 Product Relevance + Dedup Baseline

Step 5
建立 Clean Text Dataset

Step 6
加入 Phrase Extraction Baseline

Step 7
加入 Semantic Merge

Step 8
输出第一版 Cross-product Candidate Concepts

Step 9
运营人工 Review

Step 10
决定是否进入 Deep Review Experiment
```

---

# 21. 当前一句话 Baseline

> **从零搭建一个 Amazon Keyword Discovery Experiment：先利用 SerpApi Search、Autocomplete 和 Product API 做跨商品广度采集，通过基础清洗、Phrase 提取、Embedding 与语义归并获得品类级 Candidate Concepts；随后根据真实运营结果，再决定是否选择少量代表性 ASIN，通过影刀 / Browser 深挖 Reviews，并以新增有效 Concept 判断深度采集是否值得继续。**