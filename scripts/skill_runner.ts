import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
