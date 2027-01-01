# `pptx-builder` JSON Deck Schema

Use English by default. This example shows a Vietnamese translation. Use it only if the user explicitly requests Vietnamese.

```json
{
  "meta": {
    "language": "vi",
    "slug": "TCO_Basics",
    "title": "Tổng chi phí sở hữu (TCO)",
    "subtitle": "Vượt khỏi đơn giá mua để ra quyết định chính xác",
    "eyebrow": "COACHING MODULE • PROCUREMENT",
    "author": "coach-studio",
    "footer": "coach-studio • Nguồn: procurements @ abc1234",
    "date": "2026-12-23"
  },
  "slides": [
    {
      "layout": "cover",
      "eyebrow": "WORKSHOP • 45 PHÚT",
      "title": "Tổng chi phí sở hữu (TCO)",
      "subtitle": "Cách đánh giá báo giá toàn diện cho đội thu mua",
      "tags": ["Learner & Coach", "Case mô phỏng"],
      "notes": "Chào học viên. Hỏi nhanh: lần gần nhất chọn giá rẻ nhất nhưng cuối cùng tốn kém hơn là khi nào? (3 phút)"
    },
    {
      "layout": "objectives",
      "title": "Mục tiêu bài học",
      "items": [
        { "label": "01", "heading": "Phân biệt Price vs TCO", "detail": "Nhận diện 4 nhóm chi phí ẩn ngoài giá hóa đơn." },
        { "label": "02", "heading": "Tính toán trên Excel", "detail": "Xây mô hình so sánh hai nhà cung cấp bằng công thức sống." }
      ],
      "notes": "Nhấn mạnh kết quả đầu ra quan sát được cuối buổi."
    },
    {
      "layout": "two_column",
      "title": "So sánh góc nhìn",
      "left": { "heading": "Chỉ nhìn đơn giá", "bullets": ["Dễ duyệt nhanh", "Bỏ sót rủi ro giao trễ", "Dễ phát sinh chi phí đổi trả"] },
      "right": { "heading": "Nhìn theo TCO", "bullets": ["Cân nhắc chi phí vận chuyển và lưu kho", "Định lượng lỗi chất lượng", "Phản ánh chi phí vốn và công nợ"] },
      "callout": "Giá mua chỉ là phần nổi của tảng băng chi phí.",
      "notes": "Gợi ý học viên lấy ví dụ thực tế từ ngành hàng đang phụ trách."
    },
    {
      "layout": "cards",
      "title": "Bốn nhóm chi phí cốt lõi",
      "cards": [
        { "badge": "1", "title": "Mua hàng", "body": "Đơn giá, chiết khấu, phụ phí." },
        { "badge": "2", "title": "Vận hành", "body": "Vận chuyển, lưu kho, kiểm tra." },
        { "badge": "3", "title": "Rủi ro", "body": "Lỗi hàng, giao trễ, gián đoạn." },
        { "badge": "4", "title": "Kết thúc", "body": "Bảo hành, thải bỏ, chuyển đổi." }
      ]
    },
    {
      "layout": "table",
      "title": "Ví dụ so sánh báo giá (Case mô phỏng)",
      "headers": ["Khoản mục", "NCC A", "NCC B"],
      "rows": [
        ["Đơn giá (VNĐ/đv)", "100,000", "105,000"],
        ["Vận chuyển", "8,000", "2,000"]
      ],
      "note": "[SIMULATED DATA] Số liệu minh họa phục vụ giảng dạy."
    },
    {
      "layout": "worked_example",
      "title": "Bài toán mẫu",
      "steps": [
        { "step": "Bước 1", "text": "Thu thập đủ giá mua và phụ phí vận chuyển." },
        { "step": "Bước 2", "text": "Quy đổi chi phí lỗi chất lượng theo tỷ lệ dự kiến." }
      ],
      "formula": "TCO = Giá mua + Vận chuyển + Lưu kho + Chi phí chất lượng"
    },
    {
      "layout": "exercise",
      "title": "Bài tập thực hành nhóm",
      "prompt": "Mở file Excel Learner và hoàn thành bảng tính TCO cho NCC A và NCC B.",
      "deliverables": ["Điền công thức cột Tổng", "Đưa ra khuyến nghị ngắn 3 dòng"],
      "timebox": "15 phút"
    },
    {
      "layout": "summary",
      "title": "Đáp án & Lưu ý thảo luận",
      "coach_only": true,
      "points": ["NCC B có TCO thấp hơn dù đơn giá cao hơn.", "Hỏi nhóm về giả định tỷ lệ lỗi."],
      "notes": "Chỉ trình chiếu slide này sau khi các nhóm đã nộp khuyến nghị."
    }
  ]
}
```

## Visual Slide Layouts (`v0.2.0`)

- `cover` supports optional `"hero_image": { "learner": "path/to/hero_learner.png", "coach": "path/to/hero_coach.png" }` (or a single string path).
- `visual` layout: `{ "layout": "visual", "title": "...", "image": { "learner": "...", "coach": "..." }, "caption": "...", "callout": "..." }`.
- `split_visual` layout: `{ "layout": "split_visual", "title": "...", "heading": "...", "bullets": ["..."], "visual_side": "right", "image": { "learner": "...", "coach": "..." }, "caption": "...", "callout": "..." }`.
