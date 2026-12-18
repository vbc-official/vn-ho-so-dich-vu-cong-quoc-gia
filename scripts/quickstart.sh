#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="504"
SKILL_SLUG="vn-ho-so-dich-vu-cong-quoc-gia"
REPO_URL="https://github.com/vbc-official/vn-ho-so-dich-vu-cong-quoc-gia.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Tên thủ tục hành chính" "Tên thủ tục hoặc mã thủ tục trên Cổng Dịch vụ công."
  printf '  - %s: %s\n' "Cơ quan giải quyết" "Cấp Bộ, UBND tỉnh/thành phố hoặc Sở/Ban/Ngành tiếp nhận."
  printf '  - %s: %s\n' "Tài khoản nộp hồ sơ" "VNeID định danh mức 2 hoặc USB Token doanh nghiệp."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Danh mục thành phần hồ sơ TTHC đầy đủ bản PDF ký số"
  printf '%s\n' "2. [ ] Mã biên nhận hồ sơ và lịch theo dõi trả kết quả"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --playbook)
    printf 'Workflow Playbook for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. Tra cứu thủ tục và chuẩn hóa biểu mẫu"
  printf '   - %s\n' "Tra cứu đúng mã TTHC đang còn hiệu lực để lấy biểu mẫu tờ khai mới nhất."
  printf '   - %s\n' "Soạn thảo các văn bản đính kèm chuẩn A4 Nghị định 30/2020/NĐ-CP và xuất sang PDF rõ nét."
  printf '%s\n' "2. Ký số và tải lên Cổng Dịch vụ công"
  printf '   - %s\n' "Ký số USB Token hợp lệ lên tờ khai và văn bản chính của doanh nghiệp."
  printf '   - %s\n' "Nộp hồ sơ, thanh toán lệ phí trực tuyến (nếu có) và lưu Mã hồ sơ biên nhận."
  printf '%s\n' "3. Theo dõi bổ sung và nhận kết quả điện tử"
  printf '   - %s\n' "Theo dõi thông báo yêu cầu sửa đổi, bổ sung trong thời hạn quy định."
  printf '   - %s\n' "Tải kết quả bản điện tử có chữ ký số cơ quan nhà nước về kho lưu trữ."
    printf '\nRules & Guardrails:\n'
  printf '  * %s\n' "Văn bản điện tử có chữ ký số hợp pháp của tổ chức/cá nhân có giá trị pháp lý như bản giấy."
  printf '  * %s\n' "Mọi giấy tờ scan từ bản giấy nên dùng độ phân giải tối thiểu 200-300 DPI, định dạng PDF."
    ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
