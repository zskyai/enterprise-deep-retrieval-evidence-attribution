# 数据说明

本目录用于存放可公开样例数据与数据格式说明。

## 文档样例格式

```json
{
  "doc_id": "policy_001",
  "title": "员工制度说明",
  "source": "knowledge_base",
  "content": "......"
}
```

## 问答样例格式

```json
{
  "question": "该制度是否适用于外包人员？",
  "expected_answer": "无法确定",
  "evidence_doc_ids": ["policy_001"]
}
```
