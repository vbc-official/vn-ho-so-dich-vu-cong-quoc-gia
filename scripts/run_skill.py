#!/usr/bin/env python3
"""Python runner and input validator for vn-ho-so-dich-vu-cong-quoc-gia."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "504",
  "slug": "vn-ho-so-dich-vu-cong-quoc-gia",
  "title": "Lập, Ký số và Nộp Hồ sơ Thủ tục Hành chính Trực tuyến trên Cổng Dịch vụ công Quốc gia",
  "description": "Hướng dẫn quy trình tra cứu mã thủ tục hành chính, chuẩn bị thành phần hồ sơ điện tử PDF/A, kiểm tra lệ phí và nộp trực tuyến qua Cổng Dịch vụ công Quốc gia (dichvucong.gov.vn) hoặc Cổng DVC Bộ/Tỉnh.",
  "category": "Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Tên thủ tục hành chính",
      "detail": "Tên thủ tục hoặc mã thủ tục trên Cổng Dịch vụ công."
    },
    {
      "field": "Cơ quan giải quyết",
      "detail": "Cấp Bộ, UBND tỉnh/thành phố hoặc Sở/Ban/Ngành tiếp nhận."
    },
    {
      "field": "Tài khoản nộp hồ sơ",
      "detail": "VNeID định danh mức 2 hoặc USB Token doanh nghiệp."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tra cứu thủ tục và chuẩn hóa biểu mẫu",
      "actions": [
        "Tra cứu đúng mã TTHC đang còn hiệu lực để lấy biểu mẫu tờ khai mới nhất.",
        "Soạn thảo các văn bản đính kèm chuẩn A4 Nghị định 30/2020/NĐ-CP và xuất sang PDF rõ nét."
      ]
    },
    {
      "stepTitle": "Ký số và tải lên Cổng Dịch vụ công",
      "actions": [
        "Ký số USB Token hợp lệ lên tờ khai và văn bản chính của doanh nghiệp.",
        "Nộp hồ sơ, thanh toán lệ phí trực tuyến (nếu có) và lưu Mã hồ sơ biên nhận."
      ]
    },
    {
      "stepTitle": "Theo dõi bổ sung và nhận kết quả điện tử",
      "actions": [
        "Theo dõi thông báo yêu cầu sửa đổi, bổ sung trong thời hạn quy định.",
        "Tải kết quả bản điện tử có chữ ký số cơ quan nhà nước về kho lưu trữ."
      ]
    }
  ],
  "rules": [
    "Văn bản điện tử có chữ ký số hợp pháp của tổ chức/cá nhân có giá trị pháp lý như bản giấy.",
    "Mọi giấy tờ scan từ bản giấy nên dùng độ phân giải tối thiểu 200-300 DPI, định dạng PDF."
  ],
  "pitfalls": [
    "Nộp file PDF không có chữ ký số hoặc sử dụng biểu mẫu hết hiệu lực.",
    "Bỏ sót thông báo bổ sung hồ sơ dẫn đến quá hạn xử lý."
  ],
  "checklist": [
    "Danh mục thành phần hồ sơ TTHC đầy đủ bản PDF ký số",
    "Mã biên nhận hồ sơ và lịch theo dõi trả kết quả"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
