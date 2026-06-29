# 系统设计

## 1. 问题定义

企业内部知识问答不是简单的“文档检索 + 生成”，而是面向多源异构知识的深度检索问题。用户问题可能跨多个来源，需要系统完成：

- 多源召回
- 候选排序
- 证据聚合
- 冲突校验
- 无答案识别

## 2. 核心模块

### Query normalization

对用户问题做实体补全、术语归一化和意图改写，降低跨文档表达差异带来的召回损失。

### Hybrid retrieval

BM25 负责关键词、编号、术语等精确匹配；dense retrieval 负责语义近邻召回。

### Listwise rerank

对召回候选进行语义排序，尽量把更适合作为最终证据的候选排到前面。

### Evidence attribution

将最终答案中的关键结论映射回具体来源，确保结果可追溯。

### No-answer detection

当检索结果覆盖不足、证据冲突明显或关键结论无法归因时，输出保守回答。

## 3. 评测关注点

- Recall@K
- MRR / NDCG
- Top-K evidence hit rate
- Citation precision
- Citation recall
- Unsupported claim rate
- No-answer accuracy

## 4. 设计原则

- 优先可追溯，而不是只追求答案流畅
- 优先可回放，而不是只看单轮结果
- 优先问题拆解，而不是把责任全部压给生成模型
