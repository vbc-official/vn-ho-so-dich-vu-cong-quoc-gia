# Lập, Ký số và Nộp Hồ sơ Thủ tục Hành chính Trực tuyến trên Cổng Dịch vụ công Quốc gia

> **Nhóm chuyên môn:** Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính | **Kho độc lập:** `vbc-official/vn-ho-so-dich-vu-cong-quoc-gia` | **Giấy phép:** MIT

Hướng dẫn quy trình tra cứu mã thủ tục hành chính, chuẩn bị thành phần hồ sơ điện tử PDF/A, kiểm tra lệ phí và nộp trực tuyến qua Cổng Dịch vụ công Quốc gia (dichvucong.gov.vn) hoặc Cổng DVC Bộ/Tỉnh.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập, Ký số và Nộp Hồ sơ Thủ tục Hành chính Trực tuyến trên Cổng Dịch vụ công Quốc gia** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 3 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 3 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 2 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp hoặc công dân thực hiện thủ tục hành chính mức độ 3, 4 trực tuyến.
- Cần rà soát thành phần hồ sơ, định dạng file PDF ký số và theo dõi trạng thái xử lý một cửa điện tử.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `vn-ho-so-dich-vu-cong-quoc-gia` để thực hiện: Lập, Ký số và Nộp Hồ sơ Thủ tục Hành chính Trực tuyến trên Cổng Dịch vụ công Quốc gia."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập, Ký số và Nộp Hồ sơ Thủ tục Hành chính Trực tuyến trên Cổng Dịch vụ công Quốc gia."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập, Ký số và Nộp Hồ sơ Thủ tục Hành chính Trực tuyến trên Cổng Dịch vụ công Quốc gia."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 45/2020/NĐ-CP về thực hiện thủ tục hành chính trên môi trường điện tử.
- Nghị định 61/2018/NĐ-CP về cơ chế một cửa, một cửa liên thông.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tên thủ tục hành chính** | Tên thủ tục hoặc mã thủ tục trên Cổng Dịch vụ công. |
| **Cơ quan giải quyết** | Cấp Bộ, UBND tỉnh/thành phố hoặc Sở/Ban/Ngành tiếp nhận. |
| **Tài khoản nộp hồ sơ** | VNeID định danh mức 2 hoặc USB Token doanh nghiệp. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Tên thủ tục hành chính": "<Tên thủ tục hoặc mã thủ tục trên Cổng Dịch vụ cô>",
  "Cơ quan giải quyết": "<Cấp Bộ, UBND tỉnh/thành phố hoặc Sở/Ban/Ngành ti>",
  "Tài khoản nộp hồ sơ": "<VNeID định danh mức 2 hoặc USB Token doanh nghiệ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Tra cứu thủ tục và chuẩn hóa biểu mẫu
  - Tra cứu đúng mã TTHC đang còn hiệu lực để lấy biểu mẫu tờ khai mới nhất.
  - Soạn thảo các văn bản đính kèm chuẩn A4 Nghị định 30/2020/NĐ-CP và xuất sang PDF rõ nét.

### Bước 2: Ký số và tải lên Cổng Dịch vụ công
  - Ký số USB Token hợp lệ lên tờ khai và văn bản chính của doanh nghiệp.
  - Nộp hồ sơ, thanh toán lệ phí trực tuyến (nếu có) và lưu Mã hồ sơ biên nhận.

### Bước 3: Theo dõi bổ sung và nhận kết quả điện tử
  - Theo dõi thông báo yêu cầu sửa đổi, bổ sung trong thời hạn quy định.
  - Tải kết quả bản điện tử có chữ ký số cơ quan nhà nước về kho lưu trữ.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Văn bản điện tử có chữ ký số hợp pháp của tổ chức/cá nhân có giá trị pháp lý như bản giấy.
- Mọi giấy tờ scan từ bản giấy nên dùng độ phân giải tối thiểu 200-300 DPI, định dạng PDF.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nộp file PDF không có chữ ký số hoặc sử dụng biểu mẫu hết hiệu lực.
- [!] Bỏ sót thông báo bổ sung hồ sơ dẫn đến quá hạn xử lý.

### Checklist đầu ra bắt buộc
- [ ] Danh mục thành phần hồ sơ TTHC đầy đủ bản PDF ký số
- [ ] Mã biên nhận hồ sơ và lịch theo dõi trả kết quả

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/vn-ho-so-dich-vu-cong-quoc-gia.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\vn-ho-so-dich-vu-cong-quoc-gia` (Windows) hoặc `~/.gemini/config/plugins/vn-ho-so-dich-vu-cong-quoc-gia` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/vn-ho-so-dich-vu-cong-quoc-gia/` vào `.agents/skills/vn-ho-so-dich-vu-cong-quoc-gia` hoặc `.claude/skills/vn-ho-so-dich-vu-cong-quoc-gia`.

### Cấu trúc tệp trong Repository
```text
vn-ho-so-dich-vu-cong-quoc-gia/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/vn-ho-so-dich-vu-cong-quoc-gia/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
