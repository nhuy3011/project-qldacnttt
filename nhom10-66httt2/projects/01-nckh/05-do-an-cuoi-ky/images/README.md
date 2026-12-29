# Nhật ký vận hành GitHub Projects — FINAL-02 (#35)

- Nhóm: nhom10-66httt2 · học phần CSE392 · PM: Nguyễn Thị Như Ý (@nhuy3011).
- Phiên kiểm tra thực tế: 29/12/2026 (tiếp theo phiên nhận việc 28/12/2026). AI hỗ trợ rà soát, thao tác và ghi nhật ký theo yêu cầu PM.
- Nguồn: đề BTL PROJECT_CUOI_KY_QLDACNTT_CSE392_v2.pdf, trang 3 (5 thao tác), yêu cầu F02/F09/F10; [Issue #35](https://github.com/nhuy3011/project-qldacnttt/issues/35), [Project #10](https://github.com/users/nhuy3011/projects/10).

## 1. Kiểm tra năm thao tác bắt buộc

| Thao tác | Kết quả kiểm tra | Minh chứng / điều kiện còn lại |
|---|---|---|
| 1. Milestone M_FINAL | Milestone số 6; Due Date 14/01/2027, ngày thi 15/01/2027; ngày chốt nội bộ 13/01/2027 | [Milestone](https://github.com/nhuy3011/project-qldacnttt/milestone/6); [cập nhật lịch](https://github.com/nhuy3011/project-qldacnttt/issues/35#issuecomment-8153210501). Chưa có giờ thi cụ thể; cần xác nhận đủ 24 giờ. |
| 2. Nhãn | final-project (#1D76DB), risk:high (#B60205), quality-gate (#0E8A16) đã có đúng tên/màu | [Labels](https://github.com/nhuy3011/project-qldacnttt/labels). |
| 3. 6–10 Issue | 10 Issue FINAL, đủ Assignee, Milestone, Start Date, Target Date; không trùng Issue | [Kanban FINAL](https://github.com/users/nhuy3011/projects/10/views/5?filterQuery=label%3Afinal-project), [Roadmap FINAL](https://github.com/users/nhuy3011/projects/10/views/6?filterQuery=label%3Afinal-project). Roadmap đã kiểm tra Start Date/Target Date. |
| 4. Ba rủi ro cao | R01, R02, R03; mỗi rủi ro P=4, I=5, P×I=20, có Issue, risk:high và đúng Risk Owner | [Risk Register](../02_chi_phi_evm_va_rui_ro.md#4-risk-register--sổ-đăng-ký-rủi-ro); #30 #34 #31. |
| 5. Vòng đời & chứng cứ | #35 có nhận việc 28/12 và In Progress; kiểm tra trạng thái thực tế 29/12; nhật ký này gắn Refs #35; ảnh chụp Board/Roadmap trong lần kiểm tra này | Trình In Review sau khi lưu minh chứng; chỉ PM/người review nghiệm thu mới chuyển Done/đóng. Hai ảnh phải chụp lại gần ngày chốt để phản ánh kết quả thật, không coi ảnh 29/12 là hồ sơ đóng dự án. |

## 2. Danh mục FINAL (ảnh chụp trước khi trình review ngày 29/12)

| FINAL | Issue | Assignee | Start | Target | Project Status |
|---|---|---|---|---|---|
| 01 | #26 | @nhuy3011 | 28/12/2026 | 30/12/2026 | In Review |
| 02 | #35 | @nhuy3011 | 28/12/2026 | 13/01/2027 | In Progress |
| 03 | #29 | @Thanhvan1109206 | 28/12/2026 | 03/01/2027 | In Review |
| 04 | #27 | @levietdu2006-bit | 28/12/2026 | 06/01/2027 | In Progress |
| 05 | #28 | @dieung100206 | 30/12/2026 | 07/01/2027 | Todo |
| 06 | #32 | @nguyennhang416 | 04/01/2027 | 12/01/2027 | Todo |
| 07 | #33 | @nguyennhang416 | 05/01/2027 | 13/01/2027 | Todo |
| 08 | #30 | @dieung100206 | 28/12/2026 | 11/01/2027 | In Progress |
| 09 | #34 | @Thanhvan1109206 | 28/12/2026 | 11/01/2027 | In Progress |
| 10 | #31 | @nhuy3011 | 28/12/2026 | 11/01/2027 | Todo |

Tổng tại thời điểm chụp: Todo 4, In Progress 4, In Review 2, Done 0; 10/10 Issue đều thuộc M_FINAL. Project Status lấy từ cột Kanban; biểu tượng trạng thái issue trong GitHub có thể khác. Không dùng số Issue Done thay cho % hoàn thành kỹ thuật hoặc EV.

## 3. Đối chiếu ba rủi ro cao với Risk Register

| ID | Rủi ro | P×I | Issue / Owner | Trigger trọng yếu | Hành động theo dõi |
|---|---|---|---|---|---|
| R01 | Thiếu GPU/RAM | 20 | [#30](https://github.com/nhuy3011/project-qldacnttt/issues/30) / Diệu | Thiếu GPU phù hợp, OOM, vượt GPU-hours | Kiểm tra lịch Lab; pilot và dùng hạn mức Cloud đã duyệt. |
| R02 | Dữ liệu/leakage/benchmark | 20 | [#34](https://github.com/nhuy3011/project-qldacnttt/issues/34) / Vân | Trùng chéo >0, parse không đạt tiêu chí, thiếu mẫu | Khóa split/hash/seed; cách ly lỗi; chưa công bố KPI không xác thực. |
| R03 | Trễ đường găng | 20 | [#31](https://github.com/nhuy3011/project-qldacnttt/issues/31) / Ý | Gói TF=0 dự báo trễ ≥1 ngày hoặc SPI <0,95 | Theo dõi Roadmap tối thiểu 2 lần/tuần, điều phối và CR khi cần. |

R01–R03 đồng hạng cao theo tệp 02 (ngưỡng 15–25), không phải sự cố đã xảy ra. Không giảm mức rủi ro khi chưa có hiện vật kiểm chứng. Không thay đổi kế hoạch NCKH 82 ngày/20-02-2027 bằng lịch nộp BTL 15-01-2027; đây là hai lịch khác nhau.

## 4. View và minh chứng

- Giữ nguyên 3 view của TASK 02; tạo view riêng 04 - FINAL Kanban và Roadmap View 6, áp dụng filter label:final-project, hiển thị đúng 10 item. Đường dẫn có filterQuery để mở đúng tập FINAL. Giao diện chưa xác nhận dứt điểm việc lưu preset bộ lọc/tên Roadmap; nếu mở không còn filter, nhập lại label:final-project. Roadmap đã kiểm tra đúng trường Start Date/Target Date, ảnh sử dụng Quarter để thấy toàn bộ khoảng ngày.
- board_final.png và roadmap_final.png: ảnh chụp trực tiếp từ Project ngày 29/12/2026, ảnh snapshot phục vụ kiểm tra tiến độ (không dựng lại hoặc sửa trạng thái). Ảnh phải được thay thế bằng ảnh chụp thực tế ngày 13/01 hoặc trước Due Date theo giờ thi xác nhận. Không gắn nhãn nghiệm thu hoàn thành cho ảnh giữa kỳ.
- [Nhận việc #35](https://github.com/nhuy3011/project-qldacnttt/issues/35): bình luận 28/12 và chuyển In Progress. Khi trình review, gắn commit Refs #35, link tệp nhật ký và ảnh; người review kiểm tra, ghi nhận thiếu sót và sau đó PM mới chuyển Done/đóng với bằng chứng hợp lệ. Không giả lập Done của người khác.

## 5. Checklist chốt nội bộ 13/01

- [ ] Kiểm tra từng Issue theo acceptance criteria, commit/PR, comment review thực tế; owner tự cập nhật tiến độ.
- [ ] Đối chiếu tệp 01–05 và các baseline đã thống nhất; xử lý chênh lệch qua nhật ký/CR, không sửa số liệu đã duyệt tùy tiện.
- [ ] Cập nhật Board/Roadmap phản ánh trạng thái thực; chụp lại hai PNG đúng tên; lưu trên nhánh nhóm kèm commit có Refs.
- [ ] Xác nhận giờ bảo vệ để M_FINAL trước ít nhất 24 giờ; kiểm tra khóa nội bộ 13/01 và nghiệm thu cuối cùng. Không đóng M_FINAL nếu còn thiếu chứng cứ.
