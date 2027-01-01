# Bắt đầu với Management

Management nằm trong Procurements theo lựa chọn của bạn để bảo toàn quyền chia sẻ kế thừa. Dùng **Current** để học theo bản hiện hành, **Tools** cho bản đồ chỉnh sửa/tham khảo và **Archive** để đối chiếu phiên bản trước. [Quay lại Procurement](../START_HERE.md).

## Lộ trình đang dùng

Đọc [README V3](Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/README.md), rồi mở [Roadmap Operations Manager V3 — Markdown](Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/Roadmap_Operations_Manager_V3.md) hoặc [PDF cùng nội dung](Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/Roadmap_Operations_Manager_V3.pdf). Với PDF, bắt đầu trang 1–8, xem lịch trang 10–12 và kế hoạch 30 ngày đầu ở trang 13. Theo các điều kiện đầu vào, sản phẩm đầu ra và cổng kiểm tra trong tài liệu; không tự đánh dấu hoàn thành chỉ vì đã đọc.

V3 là bản chính vì đã rà soát **42 phần của V2**, giữ mạch Product SP01–SP06/72 giờ và bổ sung Budget, People, Operating Cadence, Risk, Strategy/Portfolio cho mục tiêu Operations Manager. Các điều chỉnh làm rõ cách tính/đọc Net Variance, Receipt theo cutoff, protection period và phân biệt tồn kho, P&L, cash. Bộ này có 10 module, 28 tuần/336 giờ. Căn cứ chọn là phạm vi và nội dung đã đối chiếu, không chỉ ngày hay nhãn V3.

Markdown/PDF là hai cách đọc cùng roadmap. README ghi nhận `_build/roadmap_v3_content.json` là nguồn biên soạn; giữ nguyên `_build`, dữ liệu, audit, manifest và ảnh kiểm tra trong bộ. CSV/JSON như Metric Dictionary, Template Fields và Validation Cases hỗ trợ áp dụng/kiểm tra; không mặc định chúng là workbook đã có công thức.

## Xem nhanh và thực hành

| Tài liệu | Cách dùng |
|---|---|
| [Bản đồ V3 một trang](Current/Management_Visual_Map_V3_2026-11-10/Operations_Manager_Visual_Map_V3.pdf) | Xem 10 module và output E01–E10; quay lại roadmap đầy đủ để đọc chi tiết và điều kiện. [README bản đồ](Current/Management_Visual_Map_V3_2026-11-10/README.md) dẫn tới các tệp trong bộ V3. |
| [Bản đồ Excel chỉnh sửa](Tools/Management_Visual_Map_V3_Excel_2026-11-10/outputs/01a1c024-7915-7a73-9263-51bbda2c40fd/Operations_Manager_Visual_Map_V3_Editable.xlsx) | Một sheet Visual Map, không có công thức; dùng để điều chỉnh bản đồ học tập, không phải mô hình tính toán vận hành. |
| [Visual Map PDF của bộ Excel](Tools/Management_Visual_Map_V3_Excel_2026-11-10/Visual%20Map.pdf) | Bản xem bổ sung; không trùng byte với PDF bản đồ ở Current nên giữ riêng. |
| [Báo cáo cơ hội việc làm](Tools/Management_Visual_Map_V3_Excel_2026-11-10/Report_Co_hoi_viec_lam_Operations_Manager_2026-11-11.pdf) | Tham khảo nghề nghiệp và đối chiếu JD; không thay thế roadmap hoặc chứng minh kinh nghiệm tuyển dụng. |

Tài liệu mua hàng dùng chung có **một nơi lưu chính** tại Sources của Procurement: [chỉ mục Part A](../Sources/Part_A_Learning_Library/00_course/lesson_index.md), [chỉ mục học viên Part B](../Sources/Part_B_Learning_Library/00_course/learner_index.md), [công cụ Part B](../Sources/Part_B_Learning_Library/07_workbooks/README.md) và [roadmap Procurement](../Sources/Procurement_Roadmap_V2_Mindmap.pdf). Bản Word/Excel để sử dụng nằm trong [Learning](../Learning/). Làm tệp Learner trước, giữ Solutions/Model riêng và chỉ mở sau khi lưu bài làm.

## Phiên bản trước và hồ sơ

- [V1](Archive/Management_Roadmap_2026-11-09/): 16 tuần/192 giờ, thiên về dữ liệu, AR/cash và quản lý công ty trứng sữa; giữ trọn bộ để đối chiếu.
- [V2 Product/Cash](Archive/Management_Roadmap_V2_Product_Cash_2026-11-09/): 20 tuần/240 giờ, đào sâu Product; V3 tiếp nối và mở rộng. Các bản đồ V3 là tài liệu bổ sung hiện hành, không đưa vào Archive chỉ vì khác định dạng.
- [Danh mục vị trí cũ → mới](../Records/File_Catalog.csv), [nhật ký hoàn tác](../Records/Change_Log.jsonl) và [báo cáo kiểm chứng](../Records/Verification_Report.json) dùng chung với Procurement.

Theo phạm vi đã được bạn chấp thuận, **22 đích liên kết điều hướng trong ba Markdown và ba PDF roadmap** được chỉnh để trỏ tới Sources sau khi chuyển. Sáu tệp trước chỉnh được giữ trong [Archive/Original_Links](Archive/Original_Links/), bên dưới thư mục có tên bộ gốc; chỉ dùng khôi phục vì vẫn mang địa chỉ cũ, không dùng làm roadmap hiện hành. Các hồ sơ biên soạn/audit/hash và đường dẫn lịch sử bên trong bộ được giữ nguyên; dùng danh mục để tìm vị trí mới. Việc chạy lại mã biên soạn có thể cần cấu hình đường dẫn và xử lý lại các liên kết điều hướng.

Khi thêm bản mới, đối chiếu nội dung và ghi rõ bản chính trong hướng dẫn/danh mục; giữ cả bộ cùng phụ thuộc, không ghi đè hoặc xóa vĩnh viễn. Nếu cần hoàn tác: sao lưu trạng thái hiện tại, khôi phục sáu tệp trước PATCH từ Original_Links theo Change_Log, rồi chuyển ngược các thư mục cha theo thứ tự đảo của nhật ký; kiểm tra hash/vị trí sau từng nhóm và dừng khi đích cũ đã có dữ liệu. Phạm vi kiểm chứng và giới hạn đồng bộ/Office Desktop được ghi trong Verification_Report.
