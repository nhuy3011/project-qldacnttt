# 02. Quản lý chi phí (EVM) và quản lý rủi ro

- **Đề tài:** Nâng cao năng lực lập luận toán Giải tích của mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu.
- **Nhóm:** nhom10-66httt2 – CSE392; **GVHD:** Đỗ Oanh Cường.
- **Phụ trách:** Ngô Thị Thanh Vân (Data) – @Thanhvan1109206.
- **Issue:** [FINAL-03 #29](https://github.com/nhuy3011/project-qldacnttt/issues/29); bắt đầu 28/12/2026, hạn 03/01/2027; M_FINAL.
- **Phiên bản:** 28/12/2026 – bản trình PM rà soát; không phải xác nhận ngân sách đã được phê duyệt hay báo cáo chi phí thực tế.
- **Phạm vi:** F03 (Ch. 5), F04 (Ch. 9) theo trang 4, 8, 9 của PROJECT_CUOI_KY_QLDACNTT_CSE392_v2.pdf.

## 1. Đối chiếu baseline và lập dự toán chi phí

### 1.1. Cơ sở số liệu kế thừa Task 01–04

| Nội dung | Số liệu nguồn | Tài liệu đối chiếu |
|---|---|---|
| Phạm vi | 21 gói lõi; 3 gói dự phòng có điều kiện; 7 gói ngoài phạm vi | [Task 01 – Tuyên bố phạm vi](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md) |
| PERT cơ sở | 390 h (21 gói lõi) + 110 h (4 nhóm việc ẩn và SPOF) = **500 h** | [Task 03 – bảng PERT, phần 2–4](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) |
| Cân bằng tải | Capacity 630 h; utilization cơ sở 500/630 = 79,37%; GĐ1 207,5 h, GĐ2 146 h, GĐ3 146,5 h | [Task 03 – cân bằng nguồn lực, bảng 3.2–3.3](../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md) |
| Hạ tầng | 120 GPU-hours dự kiến; tối đa 20 GPU-hours thuê bổ sung × 30.000 đ = 600.000 đ; in ấn 200.000 đ; phần mềm/dữ liệu/lưu trữ miễn phí theo giả định | [Task 03 – dự toán chi phí, phần 3–5](../03-uoc-luong-nguon-luc/05_du_toan_chi_phi_va_ha_tang.md) |
| Lịch biểu NCKH | 82 ngày từ 01/12/2026 đến hết 20/02/2027; Code Freeze 14/02/2027; 5 cổng nghiệm thu | [Task 04 – CPM](../04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/02_mang_cong_viec_va_duong_gang_cpm.md), [Gantt, bảng 2.1–2.2](../04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/03_bieu_do_gantt_va_toi_uu_tien_do.md) |

Nguồn tại thời điểm đối chiếu: [nhánh nhóm, commit 84a5e84](https://github.com/nhuy3011/project-qldacnttt/tree/84a5e84f34e199979d76d306c768533ff0c1b1fb/nhom10-66httt2/projects/01-nckh). 35 h của ba gói 2.4, 4.6, 6.2 không thuộc baseline lõi, chỉ kích hoạt theo CR mức 2 sau Mốc 2. 75 h dự phòng nguồn lực (15%) của Task 03 giữ nguyên cho quản trị công suất, không cộng vào 500 h khi tính BAC cuối kỳ vì đề yêu cầu dự phòng ngân sách 10%.

### 1.2. Dự toán nhân công theo đơn giá Junior/Fresher

Đề BTL yêu cầu 150.000–250.000 VNĐ/h. Chọn **200.000 VNĐ/h** (mức giữa khoảng đề bài, giả định quy đổi đồng nhất cho 5 thành viên; không phải lương thực nhận hoặc báo giá thị trường). Kế thừa giờ công sau cân bằng ở bảng 3.3 Task 03.

| Thành viên | Vai trò | E (h) | Đơn giá (VNĐ/h) | Chi phí (VNĐ) |
|---|---|---:|---:|---:|
| Nguyễn Thị Như Ý | PM | 95,0 | 200.000 | 19.000.000 |
| Ngô Thị Thanh Vân | Data | 94,0 | 200.000 | 18.800.000 |
| Lê Việt Du | SymPy | 100,5 | 200.000 | 20.100.000 |
| Nguyễn Thị Diệu | ML/RL | 106,5 | 200.000 | 21.300.000 |
| Nguyễn Thị Hằng | QA/Scope | 104,0 | 200.000 | 20.800.000 |
| **Tổng nhân công** | | **500,0** | | **100.000.000** |

Công thức: Chi phí nhân công = E × đơn giá = 500 × 200.000 = 100.000.000 VNĐ.

### 1.3. Tổng ngân sách BAC (Budget at Completion)

| Khoản mục | Căn cứ | Chi phí cơ sở (VNĐ) | Dự phòng 10% (VNĐ) | Tổng (VNĐ) |
|---|---|---:|---:|---:|
| Nhân công quy đổi | 500 h × 200.000 | 100.000.000 | 10.000.000 | 110.000.000 |
| Cloud GPU bổ sung | 20 GPU-hours × 30.000 (giả định Task 03) | 600.000 | 60.000 | 660.000 |
| In ấn/tài liệu | Task 03, mục 4.3 | 200.000 | 20.000 | 220.000 |
| Lab GPU, phần mềm, dữ liệu, lưu trữ | Tận dụng miễn phí theo baseline | 0 | 0 | 0 |
| **Tổng** | | **100.800.000** | **10.080.000** | **110.880.000** |

- Dự phòng = 100.800.000 × 10% = 10.080.000 VNĐ.
- **BAC = 100.800.000 + 10.080.000 = 110.880.000 VNĐ.**
- Chi phí kinh tế quy đổi không đồng nhất với tiền mặt: tiền mặt dự kiến tối đa 880.000 VNĐ (800.000 + 80.000 dự phòng trực tiếp) nếu giữ giả định hạ tầng miễn phí. Đây là dự toán, không phải thực chi. Không thuê tài nguyên ngoài khi chưa được PM duyệt.

| Đối chiếu | Task 03 – dự toán cũ | FINAL – theo đề BTL | Chênh lệch |
|---|---:|---:|---:|
| Giờ PERT cơ sở | 500 h | 500 h | 0 h |
| Đơn giá nhân công | 70.000–80.000 đ/h | 200.000 đ/h | Đổi cơ sở định giá theo đề |
| Nhân công | 38.020.000 | 100.000.000 | +61.980.000 |
| Cloud + in ấn | 800.000 | 800.000 | 0 |
| Dự phòng | 5.823.000 (15%) | 10.080.000 (10%) | +4.257.000 |
| **Tổng ngân sách** | **44.643.000** | **110.880.000** | **+66.237.000** |

Chênh lệch không phải vượt chi phí thực tế; do thay cơ sở đơn giá và tỷ lệ dự phòng theo hướng dẫn BTL. Không sửa ngược Task 03 hay thay đổi WBS/CPM. Đề nghị PM đồng bộ BAC mới ở tệp 01 (#26), tệp 04/HSMT (#28) và slide (#33). Nếu baseline được cập nhật sau rà soát, phải tính lại bảng này theo CR được duyệt. Giá gói thầu đề xuất = BAC 110.880.000 VNĐ, chưa phải giá hợp đồng thực tế.

## 2. Phân bổ Planned Value (PV) theo các Milestone

Phân bổ theo thời điểm và lượng công việc, **không chia đều BAC thành 5 phần**. Dùng tổng giờ từng GĐ sau cân bằng Task 03: GĐ1 207,5 h (M0–M1), GĐ2 146 h (M2), GĐ3 146,5 h (M3–bảo vệ). Do chưa có timesheet kế hoạch hằng ngày, quy ước phân kỳ như sau (đề xuất, không phải dữ liệu đo):

- M0: 4 gói 1.1–1.4 = 31,5 h; phân 10 h họp/review của GĐ1 (xấp xỉ 20,5 h × 13/27) → 41,5 h. M1 nhận 207,5 − 41,5 = 166 h, gồm phần việc kéo sớm và việc ẩn theo cân bằng tải.
- M2: 146 h theo GĐ2. M3: 120 h; bảo vệ: 26,5 h (14 h tổng duyệt An-4, khoảng 8 h còn lại của 7.2 và 4,5 h họp/review cuối kỳ). Hai mốc GĐ3 cộng lại 146,5 h. Phần tách nội kỳ là quy ước phân bổ, chờ PM khóa cùng baseline.
- Phân Cloud GPU 600.000 theo tỷ trọng nhu cầu 12/72/36 GPU-hours (Baseline/SFT+RLVR/Ablation) = 60.000/360.000/180.000 VNĐ tại M1/M2/M3; 200.000 in ấn tại bảo vệ.
- Dự phòng 10% được phân theo ngân sách mỗi kỳ theo quy ước bài tập, để tổng PV tích lũy cuối dự án bằng BAC. Đây là hạn mức dự phòng, chỉ ghi nhận khoản chi hoặc khối lượng được nghiệm thu theo thực tế; không tự động coi dự phòng là tiền đã chi.

| Mốc lịch biểu NCKH | Ngày kế hoạch | E (h) | Nhân công | Hạ tầng/khác | Dự phòng | PV kỳ | PV lũy kế |
|---|---|---:|---:|---:|---:|---:|---:|
| M0 – Khởi tạo | 13/12/2026 | 41,5 | 8.300.000 | 0 | 830.000 | 9.130.000 | 9.130.000 |
| M1 – D1/D2/Baseline | 27/12/2026 | 166,0 | 33.200.000 | 60.000 | 3.326.000 | 36.586.000 | 45.716.000 |
| M2 – SFT/RLVR/Eval | 24/01/2027 | 146,0 | 29.200.000 | 360.000 | 2.956.000 | 32.516.000 | 78.232.000 |
| M3 – Code Freeze | 14/02/2027 | 120,0 | 24.000.000 | 180.000 | 2.418.000 | 26.598.000 | 104.830.000 |
| Bảo vệ – D5/D6 | 20/02/2027 | 26,5 | 5.300.000 | 200.000 | 550.000 | 6.050.000 | 110.880.000 |
| **Tổng** | | **500** | **100.000.000** | **800.000** | **10.080.000** | **110.880.000** | **110.880.000** |

M_FINAL là milestone quản lý hồ sơ BTL từ 28/12/2026, không phải mốc thứ sáu để cộng ngân sách một lần nữa. Ngày bảo vệ trong Task 04 là lịch giả định của dự án NCKH, không thay thế lịch bảo vệ học phần chính thức; PM xác nhận ngày khóa kho trước bảo vệ 24 h. Tổng PV = BAC đã kiểm tra.

## 3. Phân tích EVM tại mốc giả lập 50% thời gian

### 3.1. Dữ liệu tại điểm kiểm soát

**Lưu ý:** Đây là tình huống mô phỏng theo yêu cầu trang 4 của đề BTL, không phải kết quả Task 01–04 hoặc trạng thái/chi phí thực tế ngày 28/12. Không có bảng chấm công, hóa đơn hoặc tỷ lệ nghiệm thu kỹ thuật tương ứng trong kho tại thời điểm lập. Mốc mô phỏng của lịch 82 ngày là hết 10/01/2027 (đầu ngày 11/01, ngày 41 tính từ ngày 0 = 01/12/2026). Đây là dự báo giả lập xây dựng trước hạn #29, không phải phát sinh trong tương lai đã xảy ra.

| Đại lượng | Căn cứ, giả định có thể kiểm tra | VNĐ |
|---|---|---:|
| BAC | Tổng ngân sách ở 1.3 | 110.880.000 |
| PV | Đã qua M1; 14/28 ngày GĐ2. Quy ước PV phân bố tuyến tính trong GĐ2: 45.716.000 + 50% × 32.516.000 | 61.974.000 |
| EV | Giả lập nghiệm thu M0 và M1 100%, phần giá trị công việc GĐ2 mới đạt 35% ngân sách kỳ: 45.716.000 + 35% × 32.516.000 | 57.096.600 |
| AC | Giả lập 309 h thực hiện × 200.000 + 200.000 Cloud = 62.000.000; không lấy từ hóa đơn thật | 62.000.000 |

PV và EV dùng cùng trọng số ngân sách đã phân bổ theo mục 2; EV là giá trị kế hoạch của khối lượng giả định đã nghiệm thu, không cộng riêng một khoản dự phòng chưa dùng. PV/BAC = 55,89% (>50% thời gian do kế hoạch đầu kỳ nhiều công việc). EV/BAC = 51,49%; không suy ra tiến độ bằng số lượng issue đóng đơn thuần.

### 3.2. Tính các chỉ số

Đơn vị tiền: VNĐ, làm tròn đến đồng; chỉ số hiệu suất làm tròn 4 chữ số. EAC/ETC/VAC dùng CPI chưa làm tròn. Giả định hiệu suất chi phí hiện tại kéo dài đến hết dự án theo công thức đề bài.

| Chỉ số | Công thức và phép tính | Kết quả | Nhận xét |
|---|---|---:|---|
| SV – Schedule Variance | EV − PV = 57.096.600 − 61.974.000 | **−4.877.400** | Chậm tiến độ tính theo giá trị công việc |
| CV – Cost Variance | EV − AC = 57.096.600 − 62.000.000 | **−4.903.400** | Chi phí vượt giá trị thực hiện |
| SPI – Schedule Performance Index | EV / PV = 57.096.600 / 61.974.000 | **0,9213** | < 1, đạt khoảng 92,13% giá trị kế hoạch |
| CPI – Cost Performance Index | EV / AC = 57.096.600 / 62.000.000 | **0,9209** | < 1, mỗi 1 đồng chi chỉ tạo khoảng 0,921 đồng giá trị ngân sách |
| EAC – Estimate at Completion | BAC / CPI | **120.402.266** | Chi phí ước tính khi hoàn thành |
| ETC – Estimate to Complete | EAC − AC | **58.402.266** | Kinh phí ước tính để hoàn tất phần còn lại |
| VAC – Variance at Completion | BAC − EAC | **−9.522.266** | Dự báo vượt BAC khoảng 8,59% |

Kết luận tình huống giả lập: dự án vừa chậm tiến độ vừa vượt chi phí; nếu CPI tiếp tục như hiện tại dự kiến vượt ngân sách 9,52 triệu đồng. Đây không phải kết luận về kết quả thực tế của nhóm. Cần ghi nhận EV theo deliverable được nghiệm thu, AC theo giờ công và chứng từ; không điền số giả vào Plan–Actual.

### 3.3. Hai hành động điều chỉnh

1. **Khôi phục tiến độ (PM + Data/ML):** Ưu tiên các gói lõi trên đường găng 2.1 → 2.2 → 4.2 → 4.4, kiểm tra chênh lệch milestone mỗi tuần, ghép cặp review dữ liệu/Verifier, tận dụng float nhưng không tự ý kích hoạt 2.4/4.6/6.2. PM cập nhật Roadmap và báo cáo SPI hàng tuần; mục tiêu sau điều chỉnh SPI ≥ 0,95 rồi về 1; nếu ngày dự báo vượt mốc 24/01/2027 trong baseline NCKH thì lập CR và báo PM (#31).
2. **Kiểm soát chi phí (ML/RL + PM):** Chạy pilot batch nhỏ, QLoRA, gradient checkpointing, ưu tiên GPU Lab/free; lưu checkpoint và giới hạn thuê Cloud theo dự toán đã duyệt. Hằng tuần đối chiếu AC/EV; CPI mục tiêu ≥ 0,95 tiến tới 1, cập nhật EAC; nếu CPI < 0,95 hoặc phát sinh chi ngoài hạn mức thì PM quyết định giảm lãng phí/rework hoặc duyệt dự phòng qua CR, không giảm tiêu chuẩn D1/D2/D4. Liên kết #30.

## 4. Risk Register – sổ đăng ký rủi ro

### 4.1. Quy ước đánh giá

Đánh giá định tính khả năng xảy ra (P): 1 = rất thấp, 2 = thấp, 3 = trung bình, 4 = cao, 5 = rất cao. Ảnh hưởng (I): 1 = không đáng kể, 2 = nhỏ, 3 = trung bình, 4 = lớn, 5 = nghiêm trọng (trượt milestone lõi/bảo vệ hoặc không đạt mục tiêu nghiên cứu). Điểm = P × I; thấp 1–5, trung bình 6–14, cao 15–25. Các điểm là ước lượng chuyên gia ban đầu để ưu tiên theo Task 03/04, không phải xác suất thống kê hay sự cố đã xảy ra. Rà soát P/I hằng tuần và ngay khi trigger xuất hiện; owner báo PM.

| ID | Rủi ro và căn cứ | P | I | P×I / mức | Trigger nhận diện | Chiến lược và biện pháp phòng ngừa | Kế hoạch dự phòng khi trigger xảy ra | Risk Owner / Issue |
|---|---|---:|---:|---|---|---|---|---|
| R01 | Thiếu GPU/RAM, gián đoạn Cloud; Task 03 chỉ giả định 1–2 GPU, 120 GPU-hours | 4 | 5 | **20 – Cao** | Không có GPU phù hợp trước lượt SFT/RLVR, OOM hoặc GPU-hours dự báo vượt kế hoạch | Mitigate: xác nhận lịch Lab, chạy pilot/QLoRA, theo dõi giờ GPU, checkpoint | Dùng Colab/Kaggle nếu phù hợp; thuê tối đa 20 GPU-hours theo hạn mức, giảm batch/scale có PM duyệt | Nguyễn Thị Diệu – [#30](https://github.com/nhuy3011/project-qldacnttt/issues/30) |
| R02 | Dữ liệu thiếu/sai, trùng hay leakage, benchmark thiếu tin cậy; D1/D4, WBS 2.1–2.3, 5.1 | 4 | 5 | **20 – Cao** | Trùng train/val/test > 0; parse toàn tập ≤95% hoặc test <100%; mẫu chuẩn hóa <2.000, generator <3.000 hoặc benchmark khác tập test | Mitigate: kiểm tra hash/chuẩn hóa biểu thức, khóa split/seed/test, đối chiếu đáp án SymPy và review cùng QA | Cách ly lô lỗi; lọc lại split, sinh bổ sung mẫu hợp lệ, đánh giá lại cả cấu hình trên cùng test; chưa công bố KPI nếu chưa xác thực | Ngô Thị Thanh Vân – [#34](https://github.com/nhuy3011/project-qldacnttt/issues/34) |
| R03 | Chậm đường găng dữ liệu → SFT → RLVR → Ablation → báo cáo; CPM 82/84 ngày, đệm 2 ngày | 4 | 5 | **20 – Cao** | Gói TF=0 dự báo trễ ≥1 ngày; SPI <0,95 hoặc chậm mốc nghiệm thu | Mitigate: kiểm tra Roadmap 2 lần/tuần; ưu tiên lõi, chia sẻ tải theo baseline | Không kích hoạt reserve; PM điều chuyển nguồn lực, fast-tracking có kiểm soát và CR nếu thay đổi mốc | Nguyễn Thị Như Ý – [#31](https://github.com/nhuy3011/project-qldacnttt/issues/31) |
| R04 | SymPy Verifier false positive/negative, parse biểu thức tương đương sai; WBS 3.1–3.2 | 3 | 4 | **12 – TB** | Bất kỳ unit test tương đương/không tương đương thất bại, nghiệm sai miền xác định | Mitigate: unit test đối chứng biểu thức, hằng số tích phân, điều kiện miền; review chéo | Khóa phiên bản verifier; sửa parser, chạy regression trước khi chấm reward/eval | Lê Việt Du – #9, #10 (liên quan #34) |
| R05 | Reward hacking hoặc RLVR không hội tụ; WBS 4.3–4.4 | 3 | 4 | **12 – TB** | Reward tăng nhưng Pass@1 không tăng; tool-format ≤90%; KPI cải thiện không đạt ngưỡng đã duyệt | Mitigate: tách reward outcome/format, pilot và theo dõi log theo seed | Khôi phục checkpoint SFT tốt nhất; tinh chỉnh trọng số, báo cáo hạn chế, không bịa kết quả | Nguyễn Thị Diệu – #15, #16 |
| R06 | Sandbox timeout/treo hoặc truy cập tài nguyên không được phép; WBS 3.4 | 3 | 4 | 12 – TB | Vượt ngưỡng timeout 2–5 giây đã cấu hình, truy cập OS/mạng/file hoặc pipeline treo | Avoid: cấm thực thi mã tùy ý, whitelist phép toán, sandbox cô lập, giới hạn tài nguyên | Dừng batch, cách ly input, khôi phục phiên bản sandbox an toàn và chạy lại test | Lê Việt Du – #12 |
| R07 | SPOF nhân sự K4/K5, vắng do lịch thi; Task 03 mục 4.1 | 3 | 4 | 12 – TB | Owner không thể thực hiện kỳ công việc quan trọng hoặc backup chưa chạy được pipeline | Mitigate: pair work K4/K5, tài liệu hóa, lưu cấu hình và checkpoint | PM phân lại tải cho backup theo RACI, giữ các gói lõi; không cộng nguồn lực dự phòng vô điều kiện | Nguyễn Thị Như Ý – #26, #31 |
| R08 | Mất checkpoint/log/seed hoặc môi trường không tái lập; WBS 6.1/7.1 | 3 | 3 | 9 – TB | Thiếu config/seed/hash hoặc chạy lại không cho kết quả có thể đối chiếu | Mitigate: versioning, sao lưu checkpoint và manifest, khóa dependencies | Khôi phục checkpoint hợp lệ gần nhất; chạy lại pilot, ghi rõ sai khác | Nguyễn Thị Như Ý – #21, #23 |
| R09 | Scope creep, tự kích hoạt gói dự phòng trước khi duyệt; Task 01 Change Control | 2 | 4 | 8 – TB | Yêu cầu mới không thuộc 21 gói lõi hoặc CR chưa phê duyệt nhưng đã bắt đầu | Avoid: khóa scope baseline; giữ #8/#17/#22 Backlog khi chưa có CR | Dừng hạng mục phát sinh; đánh giá tác động PERT/CPM/BAC, trình PM/CCB | Nguyễn Thị Như Ý – #26 |
| R10 | Sai khác bảng benchmark – báo cáo – slide, hoặc in ấn phát sinh; D4–D6, Task 03 mục 4.3 | 2 | 3 | 6 – TB | Số liệu giữa D4/D5/D6 không khớp hoặc chi phí in vượt 200.000 đ | Mitigate: dùng một bảng dữ liệu nguồn, review chéo 100%, kiểm tra dự toán trước in | Sửa tài liệu từ nguồn kiểm chứng, dùng bản điện tử/giảm in; chỉ PM duyệt phát sinh | Nguyễn Thị Hằng – #24, #33 |

### 4.2. Top 5 và quản lý 3 rủi ro cao trên GitHub Projects

| Ưu tiên | Risk | Điểm | Issue | Assignee | Trạng thái quản lý |
|---|---|---:|---|---|---|
| 1 | R01 – GPU | 20 | #30 | @dieung100206 | Đã có issue risk:high, thuộc M_FINAL |
| 2 | R02 – Dữ liệu/benchmark | 20 | #34 | @Thanhvan1109206 | Đã có issue risk:high, thuộc M_FINAL |
| 3 | R03 – Đường găng | 20 | #31 | @nhuy3011 | Đã có issue risk:high, thuộc M_FINAL |
| 4 | R04 – Verifier | 12 | #9/#10 | @levietdu2006-bit | Theo dõi, liên kết kiểm soát #34 |
| 5 | R05 – Reward/hội tụ | 12 | #15/#16 | @dieung100206 | Theo dõi, rà soát cùng #30/#34 |

Các rủi ro bằng điểm được xếp ưu tiên theo điều kiện tiên quyết kỹ thuật và mức ảnh hưởng tới nghiệm thu (R01–R03 là ba rủi ro cao đồng hạng). R04/R05/R06/R07 cùng điểm 12; R04/R05 ưu tiên báo cáo Top 5 vì tác động trực tiếp lên kết quả mô hình. Không tạo issue trùng với #30/#31/#34 đã được PM tạo và gắn nhãn risk:high (#B60205). Owner cập nhật trigger, kết quả ứng phó và link minh chứng tại từng issue. Không đóng issue nếu chưa có kiểm chứng. #34 sẽ bổ sung nhật ký rà soát và phương án kiểm thử dữ liệu thực tế.

### 4.3. Quản trị quỹ dự phòng (đề xuất)

Hạn mức 10.080.000 VNĐ của bảng 1.3 đã nằm trong BAC, không cộng lần hai. Có thể phân ngân sách kiểm soát rủi ro (chủ yếu giá trị giờ công quy đổi) như sau, cần PM duyệt trước khi kích hoạt:

| Nhóm rủi ro | Hạn mức đề xuất (VNĐ) | Kiểm soát |
|---|---:|---|
| R01 – GPU | 2.000.000 | Tối ưu, sửa lỗi GPU; thuê bổ sung chỉ trong ngân sách tiền mặt được duyệt |
| R02 – Dữ liệu/benchmark | 1.800.000 | Lọc lại, kiểm tra và đánh giá lại |
| R03 – Đường găng | 2.000.000 | Giờ công khắc phục và review |
| R04–R07 – Kỹ thuật/nhân sự | 3.200.000 | Regression, backup, tích hợp |
| R08–R10 – Tái lập/phạm vi/báo cáo | 1.080.000 | Khôi phục, rà soát, xử lý phát sinh |
| **Tổng** | **10.080.000** | Không vượt quỹ, dự phòng không phải chi thực tế |

Chỉ sử dụng quỹ theo trigger và CR đã duyệt; phần tiền mặt dự phòng trực tiếp tổng cộng chỉ 80.000 VNĐ nếu giữ cơ cấu chi ở 1.3. Các hạn mức trên không phải khoản tiền mặt hay cam kết mua sắm; tránh chi trùng. Mọi khoản chuyển giữa dòng ngân sách yêu cầu PM thống nhất, cập nhật BAC/PV nếu baseline thay đổi. Hằng tuần ghi: ngày – risk ID – P/I trước/sau – dấu hiệu – owner – hành động – kết quả minh chứng – chi phí phát sinh – quyết định PM.

## 5. Checklist tự rà soát và bàn giao PM

| Tiêu chí | Kết quả rà soát bản này |
|---|---|
| F03: BAC từ PERT + hạ tầng + dự phòng 10% | Đủ; 500 h, 110.880.000 VNĐ, đối chiếu dự toán cũ và mới |
| F03: PV theo milestone | Đủ 5 mốc; tổng 110.880.000 VNĐ, khớp BAC; cách tách kỳ được ghi rõ là quy ước |
| F03: SV, CV, SPI, CPI, EAC, VAC và 2 hành động | Đủ 6 chỉ số + ETC theo #29; ghi rõ mô phỏng 50% thời gian và giả định EV/AC |
| F04: Risk Register | 10 rủi ro đủ P/I/điểm/owner/trigger/chiến lược/xử lý/dự phòng |
| F02: 3 issue risk:high | Đã đối chiếu #30, #31, #34; không tạo trùng |
| F01: đồng bộ baseline | Kế thừa PERT 500 h, CPM 82 ngày, chỉ đổi cơ sở định giá theo đề; PM rà soát đồng bộ tệp 01, 04, slide |
| F10/F11/F12 | Commit [final] với Refs #29 trên nhánh nhóm, để PM kiểm tra; Board/Roadmap cuối kỳ do nhóm chốt từ dữ liệu live trước bảo vệ, không dùng ảnh cũ hay tự nhận Done |

**Bàn giao:** Đề nghị PM kiểm duyệt BAC và quy ước phân kỳ; thành viên phụ trách hồ sơ mời thầu dùng BAC đã được PM chốt. Các số liệu EV/AC chỉ dùng để minh họa bài toán EVM, không chuyển thành số liệu Plan–Actual. Phần đánh giá rủi ro dữ liệu và benchmark triển khai theo #34, bổ sung minh chứng khi có artifact thật.
