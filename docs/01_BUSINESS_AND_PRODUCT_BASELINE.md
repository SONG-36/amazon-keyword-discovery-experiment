# Business and Product Baseline

> **Authority:** Q1 Business Output + Q2 Required Business Information
> **Status:** Current Baseline
> **Last updated:** 2026-08-30

## 1. 本文职责与边界

本文定义“为什么做、运营要什么、为了得到这些结果需要关注什么信息”。这些结论是后续 Acquisition、Processing、产品界面和 Software Architecture 的上游约束。

本文不定义具体 API、Raw schema、数据库、算法、Prompt、模型、高频公式、技术栈或 Software Architecture。这些不能通过旧设计或 Steam Cleaner 特例被默认冻结。

## 2. 产品目的

### 2.1 Current Baseline

最终产品是一个面向内部运营人员的自动市场研究工具：

~~~text
Operator 输入 Product Seed + Market
-> 系统自动获取该产品的市场数据
-> 处理并归纳可追溯的市场表达
-> 输出运营可用的 Market Concept Table
-> Operator Review 并保存研究资产
~~~

它不是：

- 固定分析 Steam Cleaner 28 JSON 的一次性工具；
- 只生成关键词列表的脚本；
- 只统计词频的报表；
- 没有证据链的自由总结器；
- 以 API 响应或技术字段为主输出的数据浏览器。

运营真正要回答：

- 市场把这个产品用于什么场景；
- 市场如何描述它的卖点；
- 用户或内容中出现哪些痛点；
- 市场上有哪些产品形态；
- 用户在问什么；
- 哪些方向值得用于内容、商品表达、选题或进一步研究。

系统长期价值不只在一次结果，还在持续积累：

> 可追溯的 Market Research Evidence + Human-reviewed Concept History。

## 3. Operator 输入

### Current Baseline

| 输入 | 业务含义 |
| --- | --- |
| Product Seed | 运营希望研究的产品起点，如 Steam Cleaner |
| Market | 研究所处市场上下文，如 US |

每次输入创建一个独立 Research Run。相同产品以后再次研究，默认创建新 Run，不覆盖旧结果。

### Working Assumption / Candidate

语言、时间窗口、来源开关、深挖预算等可能成为未来输入或策略，但当前未冻结，也不应增加到 V0.1 必填业务输入。

## 4. 运营主输出：Market Concept Table

### 4.1 第一版主表列

**Current Baseline**

| 列 | 运营含义 | 当前状态 |
| --- | --- | --- |
| 类型 | Concept 属于哪类业务方向 | 已确认 |
| Concept / 方向 | 经过归纳的可操作市场方向 | 已确认 |
| 代表表达 | 支持该方向的真实市场表达 | 已确认 |
| 高频程度 | 对方向支持强弱的可读表达 | 字段需求已确认；计算规则未冻结 |
| 用途 | 运营如何理解或使用这个方向 | 已确认 |

示意：

| 类型 | Concept / 方向 | 代表表达 | 高频程度 | 用途 |
| --- | --- | --- | --- | --- |
| USE_CASE | Car Cleaning | car detailing；steam clean car seats | 待规则计算 | 汽车清洁内容与场景表达 |

该示例只说明表形，不冻结真实 Concept、表达归属或频率等级。

### 4.2 主表与可追溯详情分离

主表服务运营判断，不直接塞入 API、endpoint、Raw path、Provider request、模型置信度、内部 ID 或技术错误。这些信息必须保留在可展开的 traceability detail 中。

~~~text
Concept Table
  -> Concept Detail
  -> Supporting Expressions
  -> Evidence
  -> Raw + Source
~~~

## 5. 五类 Concept Taxonomy

### Current Baseline

| Concept Type | 业务问题 | 例子仅作解释 |
| --- | --- | --- |
| USE_CASE | 产品被用于什么人、地点、对象或任务场景 | Car Cleaning、Couch Cleaning |
| SELLING_POINT | 市场用什么能力、效果或价值来表达产品 | Chemical-Free、Fast Heat-Up |
| PAIN_POINT | 用户、内容或市场表达了什么困难、风险或不满 | Small Water Tank、Water Streaks |
| PRODUCT_FORM | 产品以什么形态、结构或配置出现 | Handheld、Canister |
| USER_QUESTION | 用户明确或隐含在问什么 | Surface Safety、Can It Clean Grout? |

类型边界原则：

- 类型是运营视角的分类，不等同于 Raw source；
- 同一条 Evidence 可提取多个 Atomic Expressions；
- 同一表达在上下文不同时可能支持不同 Concept；
- Concept Type、merge/split 和具体归属需要保留 Review 空间；
- 五类顶层 Taxonomy 已确认，但具体 Concept 全集未冻结。

## 6. Q2：五类 Required Business Information

| 信息需求 | 要回答的问题 | 典型市场表达 | 与 Concept 的关系 |
| --- | --- | --- | --- |
| **Search Demand / 搜索需求表达** | 人们如何搜索、补全、关联或提问 | query、suggestion、related query、question | 常支持场景、形态、问题和需求语言 |
| **Product Market / 商品市场表达** | 商品市场如何命名、描述、配置和售卖产品 | listing title、feature、specification、product copy | 常支持卖点、形态和场景 |
| **Social Content / 社媒内容表达** | 创作者如何演示、比较、评价或讲述产品 | title、caption、description、transcript | 常支持场景、卖点、痛点和问题 |
| **Consumer Voice / 用户真实反馈** | 用户公开表达了什么体验、疑问、反对或需求 | review、comment、public question | 对痛点和用户问题尤其重要 |
| **Trend Context / 趋势上下文** | 相关表达处于什么时间、增长或公开指标上下文 | relative interest、Top/Rising、time series | 提供时序和强弱语境，不等于市场规模 |

### 6.1 五类信息不等于五张表

它们是业务信息需求，不是五个固定 API、五个数据库表、五条互不相干的 pipeline，也不是对当前 Steam Cleaner JSON 的永久依赖。

一个 source 可以贡献多类信息；同类信息也可以来自多个 source。后续工程应围绕业务语义和 provenance 组织，不能把 Provider schema 直接提升成业务模型。

### 6.2 信息需求与输出不是一一映射

- Search Demand 可支持 USE_CASE、PRODUCT_FORM 和 USER_QUESTION；
- Consumer Voice 可支持 PAIN_POINT、USER_QUESTION，并验证 SELLING_POINT；
- Trend Context 是上下文维度，不自动形成独立 Concept；
- Social metrics 不能仅凭数值自动把表达变成高频 Concept。

## 7. 运营可用性的最低要求

一个 Concept 进入主表时，至少应：

1. 属于五类允许类型之一；
2. 名称对运营可理解；
3. 由真实表达支撑，而不是模型自由发挥；
4. 可展开回到表达、Evidence、Raw 和 Source；
5. 支持情况以诚实的 measurement semantics 表达；
6. 不把缺失数据伪装成零；
7. Machine Candidate 与 Human Review 分开；
8. 允许改名、合并、拆分、改类型或拒绝。

## 8. 高频程度

### Current Baseline

“高频程度”是第一版主表必需的可读字段，帮助运营理解某方向在当前研究语料中的支持强弱。

### Open / Not Yet Designed

尚未冻结：

- 是否使用“高 / 中高 / 中 / 低”；
- 等级阈值；
- Evidence Count、Source Coverage、Raw Occurrence 或其他指标的选择；
- 来源权重；
- 去重后的计数单位；
- 时间和市场差异；
- Deep 增量证据对新 Revision 的影响。

Evidence 数、来源数、Raw 出现次数、views 和 Trends index 不是同一维度，不能简单相加。

## 9. Steam Cleaner 的正确位置

### Validation Asset

Steam Cleaner + 当前 28 Raw 用于：

- 人工形成第一版 Concept Draft；
- 检查五类输出是否可形成；
- 验证 traceability；
- 发现 extraction 和 data-quality 问题；
- 作为未来 vertical slice 的 Golden validation assets；
- 回归比较规则、模型和 Analysis Revision。

不能从单一样本冻结：

- 所有产品通用的 Atomic Expression 规则；
- 最终 Concept 全集；
- merge/split 算法；
- 高频公式；
- production storage layout；
- 所有市场和 source 的完整性。

## 10. 状态汇总

### Current Baseline

- 输入是 Product Seed + Market；
- 输出是运营可用的五类 Market Concept Table；
- 主表五列与五类 Concept 已确认；
- 五类 Required Business Information 已确认；
- 主表简洁、技术 traceability 作为详情保留；
- Concept 必须 evidence-backed；
- Human Review 是闭环的一部分。

### Working Assumption / Candidate

- 高频程度可能使用分档标签；
- 代表表达在主表少量展示，详情展示完整 support；
- 未来可能加入更多研究参数。

### Validation Asset

- Steam Cleaner；
- inventory 所列 28 Raw；
- 后续人工 Concept Draft 与 Review。

### Open / Not Yet Designed

- 具体 Concept 与完整 Taxonomy；
- 频率/支持度公式；
- Review 操作的最终枚举和 UI；
- 业务验收阈值；
- 输出导出格式；
- 跨 Run 趋势比较规则。
