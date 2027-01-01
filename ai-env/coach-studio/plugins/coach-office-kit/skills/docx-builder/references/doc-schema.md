# `docx-builder` JSON Document Schema

Use English by default. This example shows a Vietnamese translation. Use it only if the user explicitly requests Vietnamese.

```json
{
  "meta": {
    "language": "vi",
    "slug": "TCO_Basics_Handout",
    "title": "Tài liệu học viên: Tổng chi phí sở hữu (TCO)",
    "subtitle": "Hướng dẫn thực hành và bài tập so sánh nhà cung cấp",
    "eyebrow": "COACHING HANDOUT • PROCUREMENT",
    "header": "coach-studio • TCO Basics",
    "footer": "Nguồn: procurements @ abc1234 • [SIMULATED DATA]",
    "date": "2026-12-23"
  },
  "sections": [
    { "type": "heading", "level": 1, "text": "1. Khái niệm cốt lõi" },
    { "type": "paragraph", "text": "Tổng chi phí sở hữu (TCO) bao gồm toàn bộ chi phí trực tiếp và gián tiếp phát sinh trong suốt vòng đời mua hàng." },
    {
      "type": "callout",
      "variant": "info",
      "title": "Công thức tóm tắt",
      "text": "TCO = Giá mua + Vận chuyển + Lưu kho + Chi phí chất lượng + Chi phí vốn."
    },
    {
      "type": "bullets",
      "items": [
        "Đơn giá mua chỉ là một phần của tổng chi phí.",
        "Tỷ lệ hàng lỗi làm tăng chi phí kiểm tra và đổi trả."
      ]
    },
    {
      "type": "table",
      "headers": ["Khoản mục", "NCC A", "NCC B"],
      "rows": [
        ["Đơn giá (VNĐ/đv)", "100,000", "105,000"],
        ["Vận chuyển", "8,000", "2,000"]
      ],
      "blank_columns_in_learner": []
    },
    {
      "type": "callout",
      "variant": "exercise",
      "title": "Bài tập nhanh",
      "text": "Hoàn thành cột TCO trong file Excel đính kèm và ghi khuyến nghị 3 dòng vào bảng dưới đây."
    },
    {
      "type": "table",
      "headers": ["Tiêu chí", "Ghi chú / Đáp án"],
      "rows": [
        ["Nhà cung cấp đề xuất", "NCC B có TCO thấp hơn nhờ giảm chi phí lỗi và vận chuyển."],
        ["Rủi ro chính cần kiểm soát", "Theo dõi cam kết giao hàng đúng hạn (OTIF)."]
      ],
      "blank_columns_in_learner": [1]
    },
    {
      "type": "callout",
      "variant": "answer",
      "coach_only": true,
      "title": "Gợi ý dành cho Giảng viên",
      "text": "Nhấn mạnh cách quy đổi tỷ lệ lỗi 2% thành chi phí bằng tiền trước khi so sánh."
    },
    {
      "type": "rubric",
      "coach_only": true,
      "title": "Tiêu chí chấm điểm (Rubric)",
      "rows": [
        ["Công thức Excel", "100% ô tính toán dùng công thức sống", "Tính tay / thiếu cột", "40%"],
        ["Lập luận quyết định", "Gắn số liệu TCO với rủi ro vận hành", "Chỉ nhìn đơn giá", "60%"]
      ]
    }
  ]
}
```

Supported `sections[].type`: `heading`, `paragraph`, `bullets`, `numbered`, `callout` (`info` | `tip` | `exercise` | `caution` | `answer`), `table`, `rubric`, `figure`, `code`, `page_break`.

Example `figure` block (`v0.2.0`):
```json
{
  "type": "figure",
  "image": {
    "learner": "D:/Workspace/local/coach-studio/packages/course/lesson/learner/assets/iceberg_learner.png",
    "coach": "D:/Workspace/local/coach-studio/packages/course/lesson/coach/assets/iceberg_coach.png"
  },
  "width_inches": 6.1,
  "caption": "Figure 1: Visible invoice price vs submerged lifecycle costs.",
  "source_note": "VectorCraft master: iceberg.vectorcraft | [SIMULATED DATA]",
  "alt_text": "TCO iceberg visual metaphor"
}
```
