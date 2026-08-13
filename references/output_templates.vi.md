# output_templates.vi.md — Mẫu đầu ra tiếng Việt

> Bản tiếng Việt của `references/output_templates.md`. Khi `config/skill.config.json`
> `output.language = "vi"` (hoặc env `CHOCO_ADVISOR_OUTPUT_LANGUAGE=vi`), trình điều
> hướng dùng các tiêu đề mẫu này trong trường `template_label` của phong bì đầu ra.
> Trường `template` (định danh máy) vẫn giữ id tiếng Anh để công cụ xác thực ổn định.

Mỗi đầu ra kết thúc bằng chân trang chuẩn (xem SKILL.md §5).

## 1. Tóm tắt quy trình (Process Brief)
Mô tả từng giai đoạn (lên men, rang, conching, tempering) với phương pháp luận được
đặt tên, biến số chính và một điểm kiểm tra mỗi giai đoạn.

## 2. Phiếu hồ sơ rang (Roasting Profile Card)
Thông số hạt, hương vị mục tiêu, đường cong thời gian/nhiệt độ (bảng), ghi chú Maillard,
cờ rủi ro, điểm kiểm tra.

## 3. Biên bản quy trình tempering (Tempering Protocol Memo)
Phương pháp, đường cong nhiệt độ (bảng), cơ sở Form V, đánh giá rủi ro bloom, điểm
kiểm tra.

## 4. Biên bản chẩn đoán (Diagnostic Memo)
Triệu chứng quan sát, giả định nguyên nhân gốc (có điểm số), quy trình giai đoạn
nguyên nhân, hành động khắc phục (xếp hạng), danh sách phòng ngừa.

## 5. Báo cáo hương vị (Flavor Profile Report)
Xuất xứ, nốt hương chủ đạo (danh mục bánh xe hương vị), yếu tố quy trình, thang cường
độ, gợi ý phối hợp.

## 6. Phiếu phối chế công thức (Recipe Formulation Sheet)
Tỷ lệ cacao % mục tiêu, đường, bơ ca cao, lecithin, mục tiêu kích thước hạt, kế hoạch
conching, dự đoán cảm quan.

## 7. Kế hoạch lên men (Fermentation Plan)
Thời lượng, các pha vi sinh, mục tiêu nhiệt độ, lịch đảo trộn, điểm kết thúc sấy,
mục tiêu tiền chất hương vị.

## 8. Kế hoạch conching (Conching Plan)
Các pha khô/hóa lỏng, thời gian, nhiệt độ, mục tiêu kích thước hạt, quản lý chất bay
hơi/độ axit.

## Chân trang chuẩn (tiếng Việt)
```
---
Dòng suy luận: <tóm tắt intent → sub-advisor → tool → đầu ra>
Độ tin cậy: <thấp | trung bình | cao> — <cơ sở>
Nguồn: <id sub-advisor và/hoặc số bài RP#/KB#>
Lưu ý an toàn: <miễn trừ an toàn thực phẩm / ghi chú dị ứng khi phù hợp>
```
