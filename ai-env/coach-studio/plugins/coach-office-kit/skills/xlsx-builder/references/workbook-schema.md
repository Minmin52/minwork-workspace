# `xlsx-builder` JSON Workbook Schema

Use English by default. This example shows a Vietnamese translation. Use it only if the user explicitly requests Vietnamese.

```json
{
  "meta": {
    "language": "vi",
    "slug": "TCO_Calculator",
    "title": "Mô hình tính Tổng chi phí sở hữu (TCO)",
    "author": "coach-studio"
  },
  "sheets": [
    {
      "name": "TCO_Comparison",
      "title": "So sánh TCO giữa hai nhà cung cấp (Case mô phỏng)",
      "subtitle": "[SIMULATED DATA] Ô màu xanh là dữ liệu đầu vào. Ô màu vàng nhạt là ô học viên cần viết công thức.",
      "freeze_panes": "A5",
      "columns": ["Khoản mục chi phí", "Đơn vị", "NCC A", "NCC B", "Ghi chú"],
      "col_widths": [34, 14, 18, 18, 34],
      "rows": [
        ["Sản lượng năm", "đơn vị", 10000, 10000, "Giả định cố định"],
        ["Đơn giá mua", "VNĐ/đv", 100000, 105000, "Giá theo báo giá"],
        ["Chi phí vận chuyển / đv", "VNĐ/đv", 8000, 2000, "Giao tại kho"],
        ["Tỷ lệ hàng lỗi dự kiến", "%", 0.03, 0.005, "Dựa trên dữ liệu mô phỏng"],
        ["Chi phí xử lý 1 đơn vị lỗi", "VNĐ/đv", 180000, 180000, "Đổi trả + kiểm tra lại"]
      ],
      "input_ranges": ["C5:D9"],
      "number_formats": {
        "C5:D5": "#,##0",
        "C6:D7": "#,##0",
        "C8:D8": "0.0%",
        "C9:D9": "#,##0",
        "C11:D14": "#,##0"
      },
      "formulas": [
        { "row": 11, "label": "Tổng tiền mua hàng", "unit": "VNĐ/năm", "C": "=C5*C6", "D": "=D5*D6", "note": "Sản lượng x Đơn giá" },
        { "row": 12, "label": "Tổng chi phí vận chuyển", "unit": "VNĐ/năm", "C": "=C5*C7", "D": "=D5*D7", "note": "Sản lượng x Phí VC" },
        { "row": 13, "label": "Chi phí chất lượng dự kiến", "unit": "VNĐ/năm", "C": "=C5*C8*C9", "D": "=D5*D8*D9", "note": "Lỗi x Chi phí xử lý" },
        { "row": 14, "label": "TỔNG CHI PHÍ SỞ HỮU (TCO)", "unit": "VNĐ/năm", "C": "=SUM(C11:C13)", "D": "=SUM(D11:D13)", "note": "Tổng 3 nhóm chi phí", "highlight": true }
      ],
      "learner_clear_cells": ["C11", "D11", "C12", "D12", "C13", "D13", "C14", "D14"],
      "validations": []
    },
    {
      "name": "Coach_Rubric",
      "coach_only": true,
      "title": "Đáp án & Tiêu chí chấm điểm (Coach Only)",
      "columns": ["Tiêu chí", "Yêu cầu đạt", "Trọng số"],
      "col_widths": [28, 52, 14],
      "rows": [
        ["Công thức sống", "Tất cả dòng 11–14 dùng công thức Excel bắt đầu bằng '='.", 0.5],
        ["Nhận định TCO", "Giải thích đúng vì sao NCC B tối ưu hơn dù đơn giá cao hơn.", 0.5]
      ],
      "number_formats": { "C5:C6": "0%" }
    }
  ]
}
```
