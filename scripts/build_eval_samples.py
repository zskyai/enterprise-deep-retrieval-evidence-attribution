"""Create small public evaluation samples for enterprise deep retrieval."""

import json
from pathlib import Path


def main() -> None:
    out_dir = Path("data")
    out_dir.mkdir(parents=True, exist_ok=True)

    docs = [
        {
            "doc_id": "policy_001",
            "title": "员工制度说明",
            "source": "knowledge_base",
            "content": "制度原文仅说明适用于正式员工，未明确说明是否覆盖外包人员。",
        }
    ]
    qa = [
        {
            "question": "该制度是否适用于外包人员？",
            "expected_answer": "无法确定",
            "evidence_doc_ids": ["policy_001"],
        }
    ]

    (out_dir / "docs_sample.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in docs) + "\n",
        encoding="utf-8",
    )
    (out_dir / "qa_sample.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in qa) + "\n",
        encoding="utf-8",
    )

    print("wrote sample data")


if __name__ == "__main__":
    main()
