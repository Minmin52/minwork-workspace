# Mindmap kiến thức quản lý

09/11/2026 | [PDF A3](Mindmap_Quan_Ly_Tong_Hop.pdf) | [Vector SVG](Mindmap_Quan_Ly.svg)

```mermaid
mindmap
  root((Quản lý công ty trứng, sữa))
    M01["M01 - Hiểu ngôn ngữ số | Tuần 1 • 12h"]
      M01_0["Ba báo cáo; số dư và số phát sinh"]
      M01_1["Lợi nhuận khác tiền; phải thu/phải trả"]
      M01_2["Tỷ lệ, đơn vị, thuế và thời điểm"]
      M01_3["Đọc chênh lệch; hỏi đúng câu hỏi"]
      M01_4["Nguồn số và giới hạn báo cáo"]
    M02["M02 - Dữ liệu và công nợ | Tuần 2-4 • 36h"]
      M02_0["Khóa, một dòng là gì; chất lượng dữ liệu"]
      M02_1["Hóa đơn - thu - phân bổ - giảm trừ"]
      M02_2["Tuổi nợ, ngày chốt và thu chưa phân bổ"]
      M02_3["Đối chiếu; snapshot; so cùng cơ sở"]
      M02_4["Excel, Pivot, Power Query; kiểm tổng"]
    M03["M03 - Quản trị dòng tiền | Tuần 5-6 • 24h"]
      M03_0["Thu/chi theo ngày tiền thực vào/ra"]
      M03_1["Ngân hàng, AR, AP và nghĩa vụ khác"]
      M03_2["Dự báo 13 tuần; thực tế; cuốn chiếu"]
      M03_3["Kịch bản và mức tiền tối thiểu"]
      M03_4["Vốn lưu động; DSO, DIO, DPO có điều kiện"]
    M04["M04 - Lợi nhuận SKU và kênh | Tuần 7-8 • 24h"]
      M04_0["Doanh thu thuần, giá vốn, đóng góp"]
      M04_1["Biến phí, định phí; hòa vốn có giả định"]
      M04_2["Chiết khấu, trả hàng và hao hụt"]
      M04_3["Giá - lượng - cơ cấu; tìm nguyên nhân"]
      M04_4["TCO; chi phí thay đổi; baseline lợi ích"]
    M05["M05 - Hàng tươi và nguồn lực | Tuần 9-10 • 24h"]
      M05_0["SKU, lô, hạn dùng, FEFO và chất lượng"]
      M05_1["Nhập - giao - trả - hủy; tồn khả dụng"]
      M05_2["Nhu cầu; lead time; MOQ; phần đệm"]
      M05_3["Tải kho, xe, người và điểm nghẽn"]
      M05_4["Kế hoạch mua - tồn - giao - tiền"]
    M06["M06 - Sản phẩm và định hướng | Tuần 11-12 • 24h"]
      M06_0["Nhóm khách; jobs, pains và gains"]
      M06_1["Nhu cầu, đối thủ và hành vi mua lại"]
      M06_2["SKU/quy cách/kênh/điều khoản bán"]
      M06_3["Ưu tiên theo tiền, năng lực, chứng cứ"]
      M06_4["Thử nhỏ PDCA; kế hoạch 90 ngày"]
    M07["M07 - Workflow và tự động hóa | Tuần 13-14 • 24h"]
      M07_0["Luồng thực tế; vai trò và thẩm quyền"]
      M07_1["SOP: điều kiện, quy tắc và ngoại lệ"]
      M07_2["Log hành động; review; kiểm và sao lưu"]
      M07_3["Refresh; trigger - condition - action"]
      M07_4["Chạy lại không trùng; lỗi chuyển người"]
    M08["M08 - AI và vận dụng tổng hợp | Tuần 15-16 • 24h"]
      M08_0["Dữ liệu - nhiệm vụ - quy tắc - đầu ra"]
      M08_1["Tóm tắt, trích trường, nêu câu hỏi"]
      M08_2["Kiểm 20 tình huống; số và nguồn"]
      M08_3["Bảo mật; quyền; người kiểm tra"]
      M08_4["Tình huống mới; portfolio; đo lại"]
```

## Nền trước và điểm nối

### M01 - Hiểu ngôn ngữ số

Tuần 1 • 12h. Nền trước: tỷ lệ, đơn vị; khảo sát tuần 1. Đầu ra: Bản đọc số + phạm vi thử. Nối procurement: Part A L01-L03.

Nguồn: [S01](https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements).

### M02 - Dữ liệu và công nợ

Tuần 2-4 • 36h. Nền trước: M01. Đầu ra: Sổ AR + aging + cầu nối. Nối procurement: Part A L04; Part B B01-B03.

Nguồn: [S06](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework), [S07](https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data), [S08](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query), [S09](https://learn.microsoft.com/en-us/power-query/data-profiling-tools), [S10](https://learn.microsoft.com/en-us/power-query/merge-queries-overview), [S11](https://learn.microsoft.com/en-us/dynamics365/business-central/receivables-how-apply-sales-transactions-manually), [S12](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/customer-aging).

### M03 - Quản trị dòng tiền

Tuần 5-6 • 24h. Nền trước: M01, M02. Đầu ra: Dự báo tiền + hành động. Nối procurement: Part A L03; Part B B07.

Nguồn: [S02](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f9/technical-articles/wcm.html), [S03](https://www.british-business-bank.co.uk/business-guidance/guidance-articles/finance/how-to-create-a-cash-flow-forecast-in-4-steps).

### M04 - Lợi nhuận SKU và kênh

Tuần 7-8 • 24h. Nền trước: M01, M02, M03. Đầu ra: Bảng hiệu quả + phép thử. Nối procurement: Part B B04-B06, B08.

Nguồn: [S04](https://openstax.org/books/principles-managerial-accounting/pages/3-2-calculate-a-break-even-point-in-units-and-dollars), [S05](https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making), [S14](https://1prd-dxp.cips.org/intelligence-hub/finance/total-cost-of-ownership), [S18](https://asq.org/quality-resources/five-whys).

### M05 - Hàng tươi và nguồn lực

Tuần 9-10 • 24h. Nền trước: M02, M03, M04. Đầu ra: Kế hoạch 14 ngày theo lô. Nối procurement: L14-L15; B10/B12/B15; chuẩn bị R9-R10.

Nguồn: [S02](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f9/technical-articles/wcm.html), [S13](https://1prd-dxp.cips.org/intelligence-hub/procurement/procurement-supply-cycle), [S14](https://1prd-dxp.cips.org/intelligence-hub/finance/total-cost-of-ownership), [S15](https://log.logcluster.org/en/general-storage-guidelines), [S16](https://www.fao.org/dairy-production-products/processing/en/).

### M06 - Sản phẩm và định hướng

Tuần 11-12 • 24h. Nền trước: M03, M04, M05. Đầu ra: Một phép thử + ba ưu tiên. Nối procurement: L11-L13; B09-B16; chuẩn bị R11.

Nguồn: [S05](https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making), [S17](https://asq.org/quality-resources/pdca-cycle), [S19](https://www.strategyzer.com/library/the-value-proposition-canvas), [S20](https://www.sba.gov/counseling/plan-your-business/).

### M07 - Workflow và tự động hóa

Tuần 13-14 • 24h. Nền trước: M02, M05, M06. Đầu ra: SOP + luồng thử + bàn giao. Nối procurement: Part A L05-L10; chuẩn bị R8/R11.

Nguồn: [S08](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query), [S10](https://learn.microsoft.com/en-us/power-query/merge-queries-overview), [S17](https://asq.org/quality-resources/pdca-cycle), [S21](https://learn.microsoft.com/en-us/power-automate/get-started-logic-flow).

### M08 - AI và vận dụng tổng hợp

Tuần 15-16 • 24h. Nền trước: M02, M03, M04, M05, M06, M07. Đầu ra: Trợ lý có kiểm tra + portfolio. Nối procurement: Procurement V2 R11-R12 (kế hoạch).

Nguồn: [S22](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf).

## Liên hệ chéo

- M02 → M03: công nợ và hẹn trả thành lịch thu có nguồn.
- M03 → M05/M06: tiền ràng buộc mua và tăng trưởng.
- M05 → M04: hủy, trả và phục vụ giải thích hiệu quả.
- M06 → procurement: nhu cầu khách thành yêu cầu chất lượng, quy cách và giao hàng.
- M07 → M08: quy tắc và quyền rõ giúp kiểm trợ lý.
- M08 → M02/M07: lỗi quay về sửa nguồn hoặc quy trình.

Power BI/SQL (S23-S24) là nhánh có điều kiện ngoài tuyến lõi. Xem roadmap để biết giới hạn. Đây là đề xuất học, không phải chứng chỉ hay kết quả học được xác nhận.
