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
| R03 | Chậm đường găng dữ liệu → SFT → RLVR → Ablation → báo cáo; CPM 82 ngày đến hạn NCKH 20/02/2027, đệm đến hạn duyệt = 0; trần 84 ngày chỉ để phân tích nhạy cảm (xem mục 7) | 4 | 5 | **20 – Cao** | Gói TF=0 dự báo trễ ≥1 ngày; SPI <0,95 hoặc chậm mốc nghiệm thu | Mitigate: kiểm tra Roadmap 2 lần/tuần; ưu tiên lõi, chia sẻ tải theo baseline | Không kích hoạt reserve; PM điều chuyển nguồn lực, fast-tracking có kiểm soát và CR nếu thay đổi mốc | Nguyễn Thị Như Ý – [#31](https://github.com/nhuy3011/project-qldacnttt/issues/31) |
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


---

## 6. Kế hoạch ứng phó R02 – rủi ro dữ liệu và độ tin cậy benchmark (FINAL-09 #34)

- **Issue:** [#34](https://github.com/nhuy3011/project-qldacnttt/issues/34), milestone M_FINAL, nhãn risk:high; owner Ngô Thị Thanh Vân (Data).
- **Ngày cập nhật:** 28/12/2026. R02: P = 4, I = 5, 20/25 (Cao); chiến lược Mitigate. Giữ điểm rủi ro cho tới khi có minh chứng thực tế và PM đồng ý giảm mức.
- **Mục tiêu:** bảo đảm kết quả nghiên cứu dựa trên dữ liệu sạch, Verifier đúng và benchmark có thể lặp lại. Không thay đổi phạm vi đã thống nhất ở Task 01–04; không coi kết quả chạy thử mẫu là KPI của mô hình.

### 6.1. Kiểm tra hiện trạng và điểm nghẽn

Đã rà soát nhánh nhóm trên GitHub ngày 28/12/2026, sau commit F03/F04 [a6eaa94](https://github.com/nhuy3011/project-qldacnttt/commit/a6eaa94da988c467e6bc137024139a14dd3515cf). Tree ID c2b6b616e7af5c6b7baba85ab7d410c91ad42572 trả về đầy đủ 30 blob: 22 Markdown, 6 PNG, 1 gitkeep, 1 gitignore. Chưa tìm thấy tệp dữ liệu CSV/JSON/JSONL/Parquet, mã Python/notebook Verifier, log hoặc đầu ra benchmark trên nhánh được kiểm tra. Điều này chỉ phản ánh bằng chứng truy cập được trong kho, không kết luận nhóm chưa làm ngoài kho. Các issue kỹ thuật D1 (#5–#7), D2 (#9/#10/#12), ML (#13–#16), D4/D5 (#18–#21) vẫn mở tại thời điểm rà soát.

| Hạng mục | Bằng chứng hiện có | Bằng chứng còn thiếu | Trạng thái thực tế |
|---|---|---|---|
| D1 – dữ liệu chuẩn hóa và split | Phạm vi, WBS/PERT, lịch Task 01–04; tiêu chí nghiệm thu | Dataset version, số mẫu, manifest, thống kê parse, đối soát chống leakage | Chưa xác minh |
| D2 – SymPy Verifier | Phạm vi, tiêu chí unit test và sandbox | Mã đúng phiên bản dự án, test log, timeout/sandbox evidence | Chưa xác minh |
| D4 – đánh giá | Kế hoạch 5 cấu hình, KPI Pass@1 và lỗi tool/timeout | Test ID/hash, seed/config, dự đoán, log chấm trên cùng test, bảng KPI | Chưa xác minh |
| D5 – tái lập | Yêu cầu nghiệm thu tài liệu và cấu hình | Commit, manifest SHA-256, phiên bản dependencies, lệnh chạy và log | Chưa xác minh |

Đã xác định thiếu bằng chứng là dấu hiệu cần xử lý ngay, chưa được phép suy diễn rằng dữ liệu thực tế có leakage hay benchmark thất bại. Báo PM xác minh tiến độ M1 và nhận hiện vật từ các owner; không đánh dấu Done/giảm rủi ro khi thiếu dữ liệu.

### 6.2. Biện pháp, trigger và tiêu chí kiểm soát

| Cổng | Kiểm soát và ngưỡng nghiệm thu | Trigger và phương án ứng phó | Owner / issue liên quan | Minh chứng cần lưu |
|---|---|---|---|---|
| D1a – độ đủ/đúng | Tối thiểu 2.000 mẫu chuẩn hóa (mục tiêu 2.000–5.000+); generator ≥3.000 mẫu hợp lệ; thống kê theo giới hạn, đạo hàm, tích phân, chuỗi/ODE theo phạm vi; trường bắt buộc không rỗng; parse toàn tập >95%, test 100% | Thiếu mẫu, sai nhãn, parse ≤95% hoặc test <100%: cách ly lô, sửa schema/đáp án, sinh bù, kiểm lại toàn bộ | Vân, #5/#6/#7; Du hỗ trợ | Manifest, số lượng từng nguồn/chủ đề/split, schema, log parse/reject và cách xử lý |
| D1b – chống leakage | ID duy nhất; chuẩn hóa Unicode/NFC, khoảng trắng, biểu thức toán; SHA-256 nội dung; nhóm chung nguồn/template phải cùng split; không để bài hoặc biến thể tương đương train/val/test trùng; khóa test và split seed trước huấn luyện. Trùng chéo = 0 | Có ≥1 trùng hoặc nhóm lẫn split: tạm dừng train/eval, phân nhóm và chia lại, tạo hash mới, chạy lại mọi cấu hình bị ảnh hưởng; không chỉ xóa dự đoán xấu | Vân, #7; QA kiểm tra chéo | Báo cáo exact/near-duplicate, danh sách record cách ly, hash từng split, seed và version |
| D2 – Verifier | Chạy unit test đúng/sai, dạng tương đương, miền xác định, điểm kỳ dị, hằng số tích phân; phải đạt toàn bộ tiêu chí đã duyệt. Sandbox timeout 2–5 giây theo cấu hình; chặn file/OS/network; không thực thi biểu thức không tin cậy trực tiếp | Bất kỳ false positive/negative, timeout ngoài kiểm soát hay truy cập không phép: khóa verifier/reward, tái kiểm thử regression, dùng phiên bản đã kiểm chứng | Du, #9/#10/#12; Vân cung cấp ca dữ liệu | Phiên bản Verifier/commit, test cases và log PASS/FAIL, cấu hình sandbox/timeout |
| D4 – benchmark công bằng | 5 cấu hình theo scope D4: Baseline, SFT, RL không tool, hai biến thể RLVR + SymPy (theo Task 01; tên/phiên bản biến thể phải được ML/QA khóa); tất cả dùng cùng danh sách ID và SHA-256 test, Verifier và điều kiện chấm đã khóa; seed/config rõ ràng; mỗi cấu hình có đúng 1 bản ghi trên mỗi ID, kể cả lỗi/timeout | Thiếu cấu hình, missing/duplicate ID, khác test hash/version, hoặc KPI không đạt: dừng công bố, chấm lại tất cả cấu hình liên quan, ghi nhận hạn chế; không bỏ mẫu khó | Hằng QA/Eval, #18–#20; Diệu ML #13–#16; Vân kiểm tra test | Bảng JSON/CSV dự đoán, hash, logs, script chấm, bảng KPI theo cấu hình |
| D5 – tái lập | Lưu manifest, phiên bản model, tokenizer, Verifier, dependency, seed, tham số generation, config, log và commit; review chéo trước khi báo cáo | Thiếu hiện vật hoặc không lặp lại được: giữ kết quả ở trạng thái chưa xác minh, phục hồi phiên bản và rerun; báo PM | PM và QA, #21 | README chạy lại, manifest SHA-256, link commit/log, checklist review |

**Quy ước benchmark:** N = số ID trong test đã khóa; Pass@1 = số lời giải đúng lần đầu/N × 100; tool error rate = số bài gặp lỗi tool/N × 100; sandbox timeout rate = số bài gặp timeout/N × 100. Lỗi/timeout không được loại khỏi mẫu số. Với mục tiêu cải thiện 10–15% so với baseline trong Task 01, báo cáo cả chênh lệch điểm phần trăm và cải thiện tương đối = (Pass@1 mới − Pass@1 baseline)/Pass@1 baseline × 100 khi baseline >0; nếu bằng 0, chỉ báo chênh lệch điểm phần trăm. PM/QA xác nhận cách diễn giải KPI trước khi nghiệm thu. Không ghi giá trị KPI khi chưa chạy đủ benchmark.

### 6.3. Kiểm thử khói phương pháp kiểm soát – thực hiện ngày 28/12/2026

Đã chạy kiểm thử độc lập bằng Python và SymPy 1.14.0 trên **fixture nhỏ tự tạo**, không dùng dataset hay Verifier của nhóm. Đây là bằng chứng khả thi cho phương pháp, không thay thế D1/D2/D4. Các ca cố ý đưa lỗi vào phải được phát hiện.

| Ca kiểm thử | Cách làm | Kết quả quan sát | Kết luận |
|---|---|---|---|
| Split sạch | ID duy nhất, nhóm và hash nội dung không lẫn train/val/test | 0 trùng, 0 trùng chéo, 0 nhóm lẫn split | PASS trên fixture |
| Split cố ý lỗi | Trùng bài khác khoảng trắng/chung nhóm ở split khác | 1 khóa bài trùng chéo; 1 khóa bài trùng; 2 nhóm lẫn split | PASS – công cụ phát hiện lỗi |
| Bản ghi malformed | Thiếu/sai trường bắt buộc | Phát hiện bản ghi không hợp lệ | PASS |
| Kiểm tra biểu thức | 10 ca đối chứng SymPy: phân thức tương đương/không tương đương, đạo hàm, tích phân xác định, nguyên hàm +C và nguyên hàm sai, giới hạn, miền căn, điểm kỳ dị có thể khử, hệ số Taylor | 10/10 kết quả đối chứng đúng kỳ vọng | PASS trên biểu thức mẫu; không phải kết quả unit test Verifier của nhóm |
| Benchmark sạch | Đối chiếu tập (config, test ID), Boolean correct và test hash | Hợp lệ | PASS |
| Benchmark cố ý thiếu 1 dòng | So sánh tập cặp kỳ vọng và thực tế | Không hợp lệ; phát hiện 1 cặp thiếu | PASS – phát hiện lỗi |
| Benchmark trùng/hash sai | Chèn bản ghi lặp và hash sai | Phát hiện trùng và không khớp hash | PASS – phát hiện lỗi |

Phương pháp lặp lại khi có dữ liệu thật:

1. Đọc dữ liệu dạng bảng, kiểm các trường id, split (train/val/test), problem, answer, topic, source, group_id. Chuẩn hóa văn bản bằng Unicode NFC và tách/gộp khoảng trắng; băm SHA-256. Thống kê khóa trùng và tập split của mỗi khóa, mỗi group_id. Đối với biến thể biểu thức/LaTeX, bổ sung nhận diện theo cây cú pháp, miền xác định và kiểm tra thủ công theo nguồn; hash văn bản đơn thuần không đảm bảo phát hiện mọi tương đương toán học. Không chạy eval/sympify trên input chưa tin cậy.
2. Kiểm nghiệm từng nhóm công thức bằng các ca hợp lệ và ca đối chứng sai; ví dụ (x+1)^2 và x^2+2x+1 phải tương đương; đạo hàm x^3 phải là 3x^2; nguyên hàm 2x là x^2+C, không phải x^2+x; sqrt(x^2) với x thực là Abs(x), không luôn là x; (x^2−1)/(x−1) và x+1 khác miền tại x=1. Review kết quả trên miền yêu cầu trước khi cho phép reward/chấm.
3. Tạo tích Descartes giữa 5 cấu hình và ID test frozen. Đối chiếu số lượng, khóa trùng, cặp thiếu/thừa, kiểu dữ liệu Boolean correct, test_hash của mọi bản ghi; chỉ tổng hợp KPI nếu qua kiểm tra, lưu cả lỗi/timeout. Ghi phiên bản, seed và thời điểm chạy.

**Giới hạn kiểm thử:** chưa có mã Verifier dự án, dữ liệu train/val/test thật, sandbox runtime, mô hình hay log benchmark thật; chưa chạy kiểm tra near-duplicate toàn tập, đo parse rate, kiểm thử cô lập sandbox, hay tính Pass@1 thực tế. Không được dùng 10/10 trên fixture làm unit-test pass rate của D2 hoặc giảm điểm R02. Không phát sinh thuê GPU/chi phí tiền mặt cho kiểm thử này; không ghi AC giả.

### 6.4. Lịch kiểm soát và dự phòng

| Thời điểm | Hành động và đầu ra | Trạng thái |
|---|---|---|
| 28/12/2026 | Rà soát baseline, kho và issue; lập gate/trigger; chạy fixture, ghi kết quả thực | Đã thực hiện |
| 29–31/12/2026 (kế hoạch) | Data gửi manifest/split/hash; kiểm số lượng, parse, leakage; nếu thiếu bằng chứng, báo PM và giữ blocker | Chờ hiện vật |
| 01–05/01/2027 (kế hoạch) | Phối hợp Du chạy Verifier regression và sandbox trên artifact; QA kiểm tra độc lập | Chờ hiện vật |
| 06–09/01/2027 (kế hoạch) | Chốt điều kiện benchmark, đối chiếu log khi sẵn có; nếu chưa đến mốc thực nghiệm NCKH hoặc chưa đủ kết quả, bàn giao trạng thái chưa xác minh và kế hoạch kiểm soát cho PM | Chờ hiện vật, không giả lập kết quả |

Đây là lịch rà soát hồ sơ FINAL, không phải thay đổi mốc thực nghiệm NCKH (M2: 24/01/2027, M3: 14/02/2027 theo Task 04). Phương án dự phòng R02: tối đa 1.800.000 VNĐ trong quỹ đã tính ở mục 4.3 (tương đương 9 h công nếu chỉ dùng nhân công quy đổi 200.000 đ/h). Đề xuất 3 h rà lại/lọc split, 3 h xử lý schema/đáp án/generator, 3 h review và rerun kiểm soát; chỉ kích hoạt khi có trigger và PM duyệt CR. Không tăng BAC hoặc phát sinh tiền mặt tự động; nếu cần quá hạn mức, báo PM về tác động đường găng #31 và ngân sách #29.

### 6.5. Nhật ký và điều kiện bàn giao #34

| Ngày | Rủi ro | Quan sát | P/I trước → sau | Hành động | Kết quả/chi phí |
|---|---|---|---|---|---|
| 28/12/2026 | R02 | Kho chưa có artifact dữ liệu/Verifier/benchmark có thể kiểm chứng | 4/5 → 4/5 (20 – Cao) | Kiểm kê kho; rà tiêu chí; lập phương án; chạy fixture đối chứng; báo PM qua #34 | Fixture phát hiện đúng lỗi cố ý; chưa có KPI thật; không phát sinh tiền mặt; CR chưa yêu cầu sử dụng dự phòng |

- [x] Xác định trigger, owner, hành động phòng ngừa và dự phòng R02; liên kết Risk Register #29.
- [x] Rà soát hiện vật có thể truy cập; ghi kết quả thực tế và chạy fixture kiểm tra phương pháp.
- [ ] Đối soát D1 thực tế: thống kê, parse, manifest, split/hash, không leakage.
- [ ] Đối soát D2 và D4 thực tế: test log, sandbox, 5 cấu hình cùng frozen test, KPI và khả năng tái lập.
- [ ] QA/PM review chứng cứ, xác nhận mức rủi ro còn lại; chuyển In Review khi đủ minh chứng hoặc PM đồng ý nghiệm thu phương án quản trị với blocker công khai. Chỉ PM được chốt Done/đóng issue.

**Trạng thái ngày 28/12/2026:** Đã có kế hoạch kiểm soát và minh chứng kiểm thử khói; #34 vẫn In Progress vì chưa có chứng cứ thực tế đáp ứng điều kiện nghiệm thu. Đề nghị PM xác nhận nơi lưu dữ liệu/log hiện có và điều phối các owner kỹ thuật, không kết luận dự án thực nghiệm đã hoàn thành.


### 6.6. Mã kiểm thử khói có thể chạy lại

Mã dưới đây đúng với các ca kiểm thử độc lập ở 6.3. Lưu thành `audit_r02_smoke.py` với UTF-8 và LF, cài SymPy 1.14.0, chạy `python audit_r02_smoke.py`. SHA-256 của script đã chạy: `c0fafc62c199d59a76268cf99bd297ac9d3b8237459cbcac137e797515b26959`. Các trường answer và correct của fixture chỉ dùng để kiểm tra cấu trúc, không phải đáp án hoặc dự đoán đã được thẩm định; hai biến thể RLVR + SymPy A/B là ID mẫu, không định nghĩa thêm cấu hình nghiên cứu. Script không nhận dữ liệu ngoài, không thay thế Verifier/sandbox thực.

```python
from collections import Counter, defaultdict
import hashlib, json, unicodedata
import sympy as sp
from sympy.calculus.util import continuous_domain

def fingerprint(s):
    s = " ".join(unicodedata.normalize("NFC", s).split())
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def audit_split(rows):
    ids = Counter()
    keys = defaultdict(list)
    groups = defaultdict(set)
    bad = []
    for i, r in enumerate(rows):
        fields = ("id", "split", "problem", "answer", "topic", "source", "group_id")
        if any(not isinstance(r.get(k), str) or not r[k].strip() for k in fields) or r["split"] not in ("train","val","test"):
            bad.append(i)
            continue
        ids[r["id"]] += 1
        keys[fingerprint(r["problem"])].append(r["split"])
        groups[r["group_id"]].add(r["split"])
    return {"malformed":len(bad),
            "duplicate_ids":sum(n > 1 for n in ids.values()),
            "duplicate_problem_keys":sum(len(v)>1 for v in keys.values()),
            "cross_split_problem_keys":sum(len(set(v))>1 for v in keys.values()),
            "cross_split_group_ids":sum(len(v)>1 for v in groups.values())}

def check_benchmark(rows, frozen_ids, configs, test_hash):
    frozen_ids = set(frozen_ids)
    counts = Counter((r["config"], r["id"]) for r in rows)
    expected = {(c, i) for c in configs for i in frozen_ids}
    valid = all(isinstance(r.get("correct"), bool) and r.get("test_hash") == test_hash for r in rows)
    good = bool(expected) and valid and set(counts)==expected and all(n==1 for n in counts.values())
    return {"valid":good, "missing":len(expected-set(counts)),
            "extra":len(set(counts)-expected), "duplicates":sum(n>1 for n in counts.values())}

# Fixtures deliberately constructed for smoke testing, not project data.
base = dict(answer="1",topic="derivative",source="fixture")
good_rows = [dict(base,id="a",split="train",problem="d/dx x",group_id="g1"),
             dict(base,id="b",split="val",problem="d/dx x^2",group_id="g2"),
             dict(base,id="c",split="test",problem="d/dx x^3",group_id="g3")]
good_report = audit_split(good_rows)
bad_rows = good_rows + [dict(base,id="d",split="test",problem="d/dx   x",group_id="g1"),
                       dict(base,id="e",split="train",problem="different",group_id="g3")]
bad_report = audit_split(bad_rows)
assert not any(good_report.values())
assert bad_report["cross_split_problem_keys"]==1 and bad_report["cross_split_group_ids"]==2
assert audit_split(good_rows+[{"id":"broken"}])["malformed"]==1
print("Data clean fixture:",json.dumps(good_report,sort_keys=True))
print("Data leak fixture:",json.dumps(bad_report,sort_keys=True))
print("Malformed fixture: caught")

# Reference cases from trusted expressions, not the upstream parser/Verifier.
x=sp.symbols("x", real=True)
a=(x*x-1)/(x-1); b=x+1
tests=[
 ("equivalent rational",sp.simplify(x/2-sp.Rational(1,2)*x)==0),
 ("non-equivalent",sp.simplify(x+1-x-2)!=0),
 ("derivative",sp.diff(x**3,x)==3*x**2),
 ("definite integral",sp.integrate(x,(x,0,2))==2),
 ("antiderivative +C",sp.diff(x**3/3+7,x)==x**2),
 ("wrong antiderivative",sp.diff(x**3/2,x)!=x**2),
 ("limit",sp.limit(sp.sin(x)/x,x,0)==1),
 ("sqrt domain",sp.sqrt(x**2)==sp.Abs(x)),
 ("removable singularity",sp.simplify(a-b)==0 and continuous_domain(a,x,sp.S.Reals)!=continuous_domain(b,x,sp.S.Reals)),
 ("Taylor coefficients",sp.series(sp.exp(x),x,0,3).removeO()==1+x+x**2/2),
]
print("SymPy version:",sp.__version__)
for n,ok in tests: print(n, "PASS" if ok else "FAIL")
assert all(ok for _,ok in tests)

frozen=["t1","t2"]; configs=["baseline","sft","rl_no_tool","rl_sympy_a","rl_sympy_b"]
h=hashlib.sha256("\n".join(frozen).encode()).hexdigest()
rows=[{"config":c,"id":i,"correct":True,"test_hash":h} for c in configs for i in frozen]
assert check_benchmark(rows,frozen,configs,h)["valid"]
assert not check_benchmark(rows[:-1],frozen,configs,h)["valid"]
assert not check_benchmark(rows+[rows[0]],frozen,configs,h)["valid"]
assert not check_benchmark([dict(rows[0],test_hash="wrong")]+rows[1:],frozen,configs,h)["valid"]
print("Benchmark clean fixture:",json.dumps(check_benchmark(rows,frozen,configs,h),sort_keys=True))
print("Benchmark missing fixture:",json.dumps(check_benchmark(rows[:-1],frozen,configs,h),sort_keys=True))
print("Benchmark duplicate/hash mismatch: caught")
print("All smoke assertions passed; not project evaluation.")
```

Kết quả cuối: `All smoke assertions passed; not project evaluation.` Khi dùng trên hiện vật thật cần bổ sung đọc file an toàn, kiểm đáp án/parse và phát hiện biến thể, dùng SHA-256 của tệp test và Verifier thực, kiểm log lỗi/timeout; chỉ sau đó mới đánh giá gate.


### 6.7. Cập nhật đợt 2 ngày 28/12/2026 – bộ kiểm tra hiện vật và đối chiếu baseline

**Thay đổi tiến độ do PM:** khi đối chiếu Issue #34 (trường Target Date và timeline), PM đã cập nhật hạn từ 09/01/2027 thành **11/01/2027**; M_FINAL hiện có due date 14/01/2027. Giữ Start Date 28/12/2026, assignee @Thanhvan1109206 và nhãn risk:high. Các mốc 29–31/12 và 01–05/01 ở mục 6.4 vẫn là kế hoạch kiểm soát; cửa sổ đối chiếu cuối cùng được kéo đến 11/01 theo Target Date mới, không tự ý thay đổi lịch thực nghiệm NCKH M2/M3 hoặc xác nhận lịch bảo vệ chính thức.

#### 6.7.1. Đối soát yêu cầu và hiện vật

Đọc lại Scope Statement Task 01, mục D1/D2/D4/D5, Issue #34 và các Issue #5–#7, #9/#10/#12, #18/#19/#21, nhật ký PM #26; so sánh với Risk Register R02/R04/R05 ở mục 4. Nguồn phạm vi: [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [bảng WBS](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [RACI](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md), [PM #26](https://github.com/nhuy3011/project-qldacnttt/issues/26). PM đã đối chiếu WBS/RACI nhưng baseline tổng thể chưa được nghiệm thu; không thay đổi BAC/PV hay phạm vi.

| Nguồn/tiêu chí | Phương pháp triển khai mới | Kết quả/căn cứ hiện tại | Trách nhiệm thực hiện tiếp |
|---|---|---|---|
| R02, #29/#34 | Giữ P=4, I=5, P×I=20; trigger, phòng ngừa, ứng phó và dự phòng 1.800.000 đ như 4.3/6.2/6.4 | Đúng Risk Register; chưa có chứng cứ giảm rủi ro; không ghi AC/dùng dự phòng giả | Vân theo dõi; PM duyệt CR nếu kích hoạt |
| D1 #5/#6/#7 | Đọc JSONL, kiểm tối thiểu 2.000 mẫu chuẩn hóa, ít nhất 3.000 mẫu generator có log parse/đáp án hợp lệ; 4 nhóm chủ đề, train/val/test, dạng boxed; parse >95% (95% không đạt), test 100%; phát hiện ID/bài trùng, nhóm/nguồn trùng chéo và generator lẫn test | Bộ kiểm tra đã chạy ca đối chứng; thiếu dataset, generator, parse/answer log và manifest thực; chưa có kết luận D1 | Vân chuẩn bị hiện vật; Du phối hợp parse/kiểm đáp án; Hằng review leakage |
| D2 #9/#10/#12 | Đối chiếu log đủ ca tương đương, không tương đương, số học, biểu thức lỗi, miền/điểm kỳ dị, nguyên hàm; soát log sandbox giới hạn thời gian 2–5s, lỗi cú pháp, chặn file/OS/mạng, giới hạn bộ nhớ | Đã chạy 10 ca toán mẫu ở 6.3 và kiểm thử bộ đọc log; không chạy Verifier/sandbox của nhóm nên không kết luận đạt | Du cung cấp commit, test cases, log gốc và QA review |
| D4 #18/#19 | Soát đủ 5 cấu hình Baseline/SFT/RL không tool/2 biến thể RLVR+SymPy; đúng test file SHA-256, ID/đáp án test khóa, cùng phiên bản Verifier/điều kiện generation, đủ cặp config-ID, cờ lỗi/timeout; chỉ sinh bảng KPI nếu mọi kiểm tra cấu trúc qua | Test checker phát hiện thiếu cặp, cặp trùng, test hash sai, điều kiện đánh giá khác; chưa có bản ghi benchmark thật | Hằng xuất log và QA; Diệu cung cấp config/seed/model; Vân kiểm test |
| D5 #21 | Kiểm SHA-256 từng tệp, source commit, version parser/Verifier/generator/sandbox/eval, config, seed, nguồn dữ liệu, log URI, reviewer và lệnh tái lập | Kiểm thử phát hiện thay đổi byte không khớp manifest/JSON lỗi. Chưa có log gốc, chưa xác nhận provenance hoặc tái lập thực nghiệm | PM/QA đối soát minh chứng gốc và phiên bản |

**Kiểm kê lại trước khi thêm công cụ:** tại HEAD [392a70a](https://github.com/nhuy3011/project-qldacnttt/commit/392a70ab2ea5d2df2097a2a5e0880fcf1bef6823), tree recursive không bị cắt, không thấy file dữ liệu/Verifier/log benchmark. Repository GitHub Actions artifacts trả về 0, Releases trả về rỗng; các Issue phụ thuộc #5/#6/#7/#9/#10/#12/#18/#19/#20/#21 đều mở và không có comment dẫn nguồn hiện vật. Kết quả này xác minh phạm vi kho/link được kiểm tra, không chứng minh ngoài GitHub không tồn tại dữ liệu. Issue #26 có cập nhật PM về đồng bộ WBS/RACI/Project chứ chưa xác nhận deliverable kỹ thuật. Không có thay đổi P/I.

#### 6.7.2. Bộ kiểm tra chạy được và minh chứng thực hiện

Đã commit trên nhánh nhóm với [f10f95b (Refs #34)](https://github.com/nhuy3011/project-qldacnttt/commit/f10f95b73b17b5d77f2670ed471092a8265439ed); 4 tệp hỗ trợ kiểm chứng, không thay thế 5 tài liệu Markdown chính:

| Tệp | Mục đích |
|---|---|
| [audit_r02.py](audit_r02.py) | Kiểm tra gói hiện vật thật theo chuẩn trường đề xuất, xuất JSON với status PASS/FAIL/BLOCKED từng mục. Không thực thi biểu thức hoặc mã đầu vào. |
| [test_audit_r02.py](test_audit_r02.py) | Tạo fixture tự động trong thư mục tạm, kiểm đường đi sạch/thiếu hiện vật và tình huống lỗi cố ý; không chứa dữ liệu nghiên cứu. |
| [audit_r02_test.txt](audit_r02_test.txt) | Output thực của 16 ca đối chứng, chạy Python 3.12.16 ngày 28/12/2026. |
| [audit_r02_missing.json](audit_r02_missing.json) | Output thực khi chạy với thư mục trống (không cấp artifact); status BLOCKED, 10 kiểm tra báo thiếu, metrics rỗng, exit code 2. Không phải audit dữ liệu thực. |

**Kết quả đợt 2:** 16/16 kịch bản có kết quả đúng kỳ vọng: 1 gói fixture đầy đủ đạt READY_FOR_HUMAN_REVIEW; 1 gói thiếu báo BLOCKED; 14 kịch bản lỗi cố ý bị FAIL. Kiểm được schema, trùng/rò rỉ, parse đúng ngưỡng, generator lẫn test, thiếu log kiểm đáp án, test thay đổi, Verifier sai, timeout sai, benchmark thiếu/trùng/hash không đúng, config khác, SHA-256 manifest sai và JSON trùng khóa. Điều này chỉ xác nhận công cụ đọc/kiểm đối chứng hoạt động, không phải độ chính xác LLM hoặc tỷ lệ thành công của dataset/Verifier/sandbox nhóm. Fixture đầy đủ có 2.000/3.000 dòng cấu trúc giả định, không phải 2.000/3.000 câu toán hợp lệ thực sự, không dùng để báo D1 đạt.

SHA-256 của mã đã chạy: audit_r02.py = `67146631f4413ca6f217569c8ab105334de9e52afdfe7f52c97db6f630b7fcb0`; test_audit_r02.py = `9e3384e5a22c669e4fb83e23cea6d4f0a899dd6c02b5dddb69469869c0a9b1d3`. Kết quả log SHA-256 = `3d7f4ed01350facfee13bc315f2fb490fe1253cb2e0669664f5f84daf921cad3`.

#### 6.7.3. Hợp đồng hiện vật và hướng dẫn chạy lại

Lưu bản xuất dữ liệu/log **được phép chia sẻ** trong thư mục bundle riêng; không commit dữ liệu bên thứ ba không có giấy phép, thông tin riêng tư, token hay checkpoint lớn vào kho công khai. Chuẩn dưới đây là adapter kiểm soát R02 đề xuất, không bắt nhóm đổi schema dữ liệu chính. Khi chuyển đổi, giữ file gốc, bản ánh xạ và nguồn/hash để QA truy vết; không tự điền cờ true để qua gate.

| Tên trong bundle | Trường cần có (mỗi dòng JSONL là một object) |
|---|---|
| dataset.jsonl / generated.jsonl / test.jsonl | id, split, problem, answer, topic, source, group_id (chuỗi; answer bắt đầu bằng dạng boxed theo scope), topic dùng limit/derivative/integration/series_ode; generator chỉ train/val; test phải đúng toàn bộ bản ghi test trong dataset. |
| parse.jsonl | corpus (dataset hoặc generated), id, parse_ok và answer_ok (Boolean lấy từ log/thẩm định thật), reason nếu một cờ false. |
| verifier.jsonl | case_id, category, expected, actual; danh mục bắt buộc equivalent:equal, non_equivalent:different, numeric:equal, invalid:reject, domain:different, singularity:different, antiderivative:equal. |
| sandbox.jsonl | case_id, category, expected, actual, elapsed_seconds; timeout:stopped, syntax:rejected, file/network/os:blocked, memory:limited. Phải có log thực và runtime/giới hạn bộ nhớ gốc; checker chấp nhận overhead tối đa 1s cho ca timeout (ngưỡng kiểm soát đề xuất, cần QA duyệt). |
| benchmark.jsonl | config, id, test_hash (SHA-256 byte tệp test), correct, tool_error, timeout (Boolean); config alias baseline/sft/rl_no_tool/rl_sympy_a/rl_sympy_b. Hai alias cuối phải ánh xạ về cấu hình ML đã duyệt; mỗi cặp đúng 1 bản ghi. |
| manifest.json | Object sha256 ánh xạ 7 filename thành SHA-256 byte gốc; sandbox_timeout_seconds (số 2–5); provenance gồm dataset_source, generator_version, parser_version, verifier_version, sandbox_version, eval_version, source_commit, reviewer, run_date, generator_seed, split_seed, reproduction_command, log_uri (chuỗi, source_commit/link minh chứng thật); configs chứa 5 alias, mỗi config object model, seed, generation, verifier_version (chuỗi; điều kiện sinh được mã hóa nhất quán, cùng verifier). |

Chạy tại thư mục 05-do-an-cuoi-ky bằng Python 3.10+ (chỉ thư viện chuẩn):

```bash
python test_audit_r02.py
python audit_r02.py /duong/dan/bundle > audit_r02_report.json
```

Exit 0 = READY_FOR_HUMAN_REVIEW (đủ kiểm tra cấu trúc, không tự nghiệm thu); exit 1 = FAIL (ghi rõ trigger, cách ly phiên bản và yêu cầu sửa/rerun); exit 2 = BLOCKED (thiếu tệp/hash; không tổng hợp metrics). Báo cáo chỉ cho số liệu Pass@1, tool-error, timeout theo tổng và chủ đề khi mọi kiểm tra cấu trúc qua; mẫu số giữ toàn bộ ID test, kể cả lỗi. Cải thiện báo cả điểm phần trăm và % tương đối, PM/QA xác nhận cách diễn giải +10–15% trước nghiệm thu. QA phải độc lập rà nguồn, đáp án/parse/near-duplicate toán học, review false-positive/negative, log sandbox, đối chiếu model output và tái chạy khi cần; checker không tự chạy pipeline và không chứng minh tương đương ngữ nghĩa hay nguồn log là thật. D1/D2/D4/D5 chỉ được kết luận đạt từ hiện vật gốc đã kiểm chứng.

#### 6.7.4. Nhật ký và điểm quyết định bàn giao

| Mốc rà soát | Trạng thái / hành động | Bằng chứng / quyết định |
|---|---|---|
| 28/12/2026 – đợt 2 | Xác minh chưa có dữ liệu/log mới trong nhánh/Actions/Releases/các issue; kiểm yêu cầu D1/D2/D4/D5, tiến độ do PM cập nhật; thử 16 ca đối chứng | Commit f10f95b, báo cáo missing và log test; giữ P=4, I=5, risk:high; không phát sinh tiền mặt, chưa duyệt CR |
| 29–31/12 (kế hoạch) | Data và QA chuẩn bị nguồn D1, chạy audit, kiểm near-duplicate và đáp án trên dữ liệu thật | Chờ bundle thật; có lỗi thì cách ly và sửa; không dùng fixture làm minh chứng |
| 01–05/01 (kế hoạch) | Du/QA cung cấp Verifier/sandbox log, chạy độc lập và khắc phục lỗi | Chờ artifact thật |
| 06–11/01 (kế hoạch cập nhật) | Hằng/Diệu xác nhận benchmark, config, seed, log và frozen test; Vân đối chiếu report, báo PM blocker trước hạn | Nếu thực nghiệm NCKH chưa đến mốc và thiếu artifact, báo rõ giới hạn, đề nghị PM nghiệm thu phương án quản lý rủi ro có điều kiện; không tự xác nhận đạt KPI |

**Kết luận báo PM:** phần phương án và công cụ ứng phó đã triển khai có tài liệu, commit, kiểm thử và nguồn đối chiếu rõ. Điều kiện kiểm tra thực tế D1/D2/D4 chưa hoàn thành do thiếu hiện vật; giữ #34 In Progress, không đánh dấu các mục nghiệm thu chưa đáp ứng hoặc chuyển Done. Đề nghị PM xác nhận nơi lưu các hiện vật và phân công owner bàn giao; nếu PM xác nhận phạm vi BTL chỉ nghiệm thu hồ sơ quản trị rủi ro, được đưa hồ sơ qua In Review với blocker được ghi công khai, không ghi số liệu thực nghiệm giả.

## 7. Kế hoạch ứng phó R03 — trễ đường găng và mốc bảo vệ (FINAL-10 #31)

**Ngày kiểm tra thực tế:** 29/12/2026 (giờ Việt Nam). **Risk Owner:** Nguyễn Thị Như Ý (@nhuy3011, PM). [Issue #31](https://github.com/nhuy3011/project-qldacnttt/issues/31), M_FINAL, nhãn `risk:high`, `final-project`, `priority:high`, `critical-path`. Start kế hoạch 28/12, nhận việc thực tế 29/12, Target 11/01/2027. Bản trình review có AI hỗ trợ rà soát/tính toán và thao tác theo yêu cầu PM; chưa phải nghiệm thu thành công các deliverable NCKH.

**Căn cứ:** đề PROJECT_CUOI_KY_QLDACNTT_CSE392_v2.pdf trang 3–4 (vận hành GitHub Projects, quản lý rủi ro), trang 8–9 (F02, F04, F08, F10–F12); [Tệp 01 — Baseline](01_tong_hop_du_an_va_baseline.md), [CPM/PDM](../04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/02_mang_cong_viec_va_duong_gang_cpm.md), [Gantt và nén lịch](../04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/03_bieu_do_gantt_va_toi_uu_tien_do.md), [Task 03 — Cân bằng nguồn lực](../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md), [Project Table](https://github.com/users/nhuy3011/projects/10/views/2), [FINAL Kanban](https://github.com/users/nhuy3011/projects/10/views/5?filterQuery=label%3Afinal-project), [FINAL Roadmap](https://github.com/users/nhuy3011/projects/10/views/6?filterQuery=label%3Afinal-project). Không sửa tệp Task 01–04 trong đợt này.

### 7.1. Xác nhận rủi ro và sửa mâu thuẫn về đệm

| Thuộc tính | R03 — đánh giá hiện tại |
|---|---|
| Nguyên nhân | Dữ liệu D1, Verifier/Sandbox D2, GPU/SFT/RLVR D3 và đánh giá D4 bị phụ thuộc; LOE #21 cùng nhánh tài liệu có thể giữ mốc; lịch thi ảnh hưởng công suất. Liên quan R01, R02, R07. |
| P, I, điểm | P = 4, I = 5, P×I = 20/25 (Cao, ngưỡng 15–25), đồng hạng R01/R02. Giữ nguyên đánh giá định tính, không suy ra xác suất 80% hoặc 20% từ điểm. |
| Hạn duyệt NCKH | 01/12/2026–20/02/2027 (82 ngày lịch), M0 13/12, M1 27/12, M2 24/01, M3 14/02. D_CP=82, **đệm đến hạn duyệt = 0 ngày**; 84 ngày/22/02 chỉ là trần 12 tuần, KHÔNG phải ngày được duyệt. |
| Lịch BTL riêng | Bảo vệ học phần 15/01/2027; M_FINAL due 14/01, khóa nội bộ 13/01 để an toàn trước 24 giờ (giờ thi chưa xác nhận). #31 đến hạn 11/01. Không ép lịch kỹ thuật NCKH kết thúc 15/01. |
| Trigger | (T1) bất kỳ gói TF=0/dư địa theo cổng=0 dự báo trễ ≥1 ngày; (T2) chậm cổng nghiệm thu hoặc đến hạn nhưng chưa có evidence/owner chưa cập nhật; (T3) SPI thực <0,95 khi có PV/EV đã kiểm chứng; (T4) blocker GPU, dữ liệu, người phụ trách hoặc hồ sơ FINAL khiến deadline dự báo trễ. |
| Chiến lược | Mitigate: giám sát ≥2 lần/tuần, ưu tiên đầu vào lõi và nhánh cùng găng, quản lý blocker, pair work theo RACI, lịch GPU xác nhận. Nếu trigger xảy ra: lập recovery plan, CR nếu tác động baseline; không tự tăng ngân sách, giảm scope hoặc đổi ngày. |
| Tình trạng | CẢNH BÁO ĐỎ quản trị tại M1 theo trạng thái Project/Issue; chờ owner xác nhận actual finish, ETA, artifact và kiểm tra nghiệm thu. Không khẳng định số ngày trễ kỹ thuật hoặc EV thực tế khi chưa có dữ liệu. |

**Sửa lỗi 29/12:** dòng R03 trong mục 4.1 trước đây ghi “82/84 ngày, đệm 2 ngày”, dễ bị hiểu là còn 2 ngày tự động. Đã sửa đúng theo Task 04 và Tệp 01. Giữ nguyên P/I, 82 ngày, các mốc, BAC và phạm vi. Điểm Z theo nhánh cố định tại 82 ngày = 0 (50% minh họa); tại trần 84 ngày Z=0,4116 (~65,97%). Đây không phải xác suất toàn mạng hoặc số đo thực tế, không dùng để hạ risk:high.

### 7.2. Nhật ký kiểm tra GitHub thực tế — 29/12/2026

Đã mở Project Table (đọc cột Project Status, không nhầm biểu tượng Issue Status), nhóm M0/M1/M2/M3; kiểm tra metadata repository Issue. So với kế hoạch Task 04: 4/21 gói lõi Done (#1–#4), 17/21 Todo; 3 dự phòng (#8/#17/#22) Backlog. Đó là trạng thái GitHub, không phải tỷ lệ nghiệm thu nghiên cứu. 7 gói có Target Date trước ngày kiểm tra nhưng còn Todo/open, và ngoài #7 (chờ xác nhận phần lõi M1), ba gói #14/#15/#21 đã tới Start Date vẫn Todo. Số chênh dưới đây = ngày 29/12 trừ Target Date theo ngày lịch, chưa phải actual schedule variance.

| WBS / Issue | Owner | Target Date | TF kỹ thuật / theo cổng (ngày) | Project Status | Ngày sau hạn / bằng chứng cần |
|---|---|---|---|---|---|
| 2.1 [#5](https://github.com/nhuy3011/project-qldacnttt/issues/5) | Vân | 21/12 | 0 / 0 | Todo | 8; manifest, dữ liệu đã lọc |
| 2.2 [#6](https://github.com/nhuy3011/project-qldacnttt/issues/6) | Vân | 26/12 | 0 / 0 | Todo | 3; split/hash, parse, đáp án |
| 3.1 [#9](https://github.com/nhuy3011/project-qldacnttt/issues/9) | Du | 20/12 | 0 / 0 | Todo | 9; parser và test |
| 3.2 [#10](https://github.com/nhuy3011/project-qldacnttt/issues/10) | Du | 27/12 | 0 / 0 | Todo | 2; test Verifier |
| 3.3 [#11](https://github.com/nhuy3011/project-qldacnttt/issues/11) | Du | 25/12 | 0 / 0 | Todo | 4; interface/tool-call test |
| 3.4 [#12](https://github.com/nhuy3011/project-qldacnttt/issues/12) | Du | 27/12 | 0 / 0 | Todo | 2; sandbox regression |
| 4.1 [#13](https://github.com/nhuy3011/project-qldacnttt/issues/13) | Diệu | 27/12 (M1) | 11 / 0 | Todo | 2; baseline config/result |
| 2.3 [#7](https://github.com/nhuy3011/project-qldacnttt/issues/7) | Vân | 03/01 | 1 / 1 | Todo | Chưa quá Target; phần lõi M1 27/12 chưa xác minh |
| 4.2 [#14](https://github.com/nhuy3011/project-qldacnttt/issues/14) | Diệu | 04/01 | 0 / 0 | Todo | Start 25/12; xác nhận giao diện/dữ liệu sẵn sàng |
| 4.3 [#15](https://github.com/nhuy3011/project-qldacnttt/issues/15) | Diệu | 06/01 | 0 / 0 | Todo | Start 28/12; xác nhận Verifier/Sandbox |
| 6.1 [#21](https://github.com/nhuy3011/project-qldacnttt/issues/21) | Ý | 14/02 | 0 / 0 | Todo | Start 14/12; LOE, cần manifest/config/log, không suy luận 63 ngày việc nối tiếp |

Các issue #5/#6/#7/#9–#16/#18/#21/#23/#24 đều open tại lượt truy xuất; các issue kỹ thuật này có 0 comment tại lượt kiểm tra. Các gói #16, #18–#20, #23/#24 còn Todo nhưng chưa tới Target Date; không tự chuyển Done thay owner. Cổng M1 27/12 đã qua, chưa có xác nhận nghiệm thu D1/D2/Baseline từ nhóm trong Issue. Mục 6.7 (#34) đã ghi nhận thiếu bundle hiện vật, không phủ định rằng nhóm có thể làm ngoài kho. T1 phải xác nhận ETA trước khi kết luận; T2 đã phát cảnh báo metadata/evidence; SPI thực **chưa có** (SPI 0,9213 ở mục 3 chỉ là tình huống giả lập 50%, không phải kết quả ngày 29/12). R03 giữ đỏ, chưa giảm P/I.

### 7.3. Kiểm toán CPM và mô phỏng tác động (không phải actual)

Đã chạy tính toán độc lập ngày 29/12, lấy 21 duration và 38 liên kết trực tiếp từ bảng CPM Task 04 (blob `8d51946dbdcd2b37b17484e7e33647b4967c5b4a` tại lượt đọc). Lập đồ thị có hướng, sắp topo, đổi FS(k) thành w=D(u)+k, SS(k) thành w=k, FF(k) thành w=D(u)-D(v)+k; ES(v)=max(ES(u)+w, release(v), 0), EF=ES+D; LS(u)=min(deadline(u)-D(u), LS(v)-w), TF=LS−ES. Kế hoạch kỹ thuật: 21/21 ES/LS khớp bảng, 38/38 liên kết thỏa, không chu trình/float âm, EF dự án=82, 18 gói TF=0. Khi thêm release #18=38/#23=63, deadline #13=27, #16/#18=55, #19=69, #20/#21/#23=76, #24=82, TF=0 cho 20 gói, #7=1; không có float âm baseline.

Chuỗi chính: #1 SS+0 #2 FS+0 #3 FS+7 #4 FS+0 #5 SS+2 #6 FS−2 #14 FS+0 #16 FS−6 #19 FS−4 #20 FF+6 #24. Nhánh song song #9→#10→#15 và #9→#11→#12→#15 cũng chi phối #16. #19 có FF+13 tới #24, #21→#23 FF+0→#24 FF+6 là nhánh LOE/tài liệu. #7 chặn #16 FS+0; #13/#18 có hạn cổng riêng. Phụ thuộc được đọc từ PDM, không dùng mặc định FS trên GitHub: mô tả #14 phụ thuộc #6/#11, #15 phụ thuộc #10/#12, #16 phụ thuộc #14/#15 (PDM thêm cổng #7), #18 phụ thuộc #6/#10/#13, #23 phụ thuộc #18/#21, #24 phụ thuộc #19/#20/#23. Không chuyển tất cả thành native blocked-by vì lead/lag SS/FF khác FS.

Mô phỏng thay duration D của **một gói theo giả thiết**, giữ cùng đồ thị và release #18/#23, bỏ hạn cứng ở forward pass để đo dự báo; so với hạn 55/76/82. Không dùng số ngày quá hạn từ bảng 7.2 làm duration tăng hoặc dự báo thực. EF là index nửa mở (Day 0 = 01/12), ngày cuối = Day 0 + EF−1.

| Kịch bản giả lập đã chạy | EF #16 (M2) | EF #18 | EF #20 | EF #23 | EF #24 | Dự báo so hạn 82 |
|---|---:|---:|---:|---:|---:|---|
| Baseline | 55 | 55 | 76 | 76 | 82 | 20/02, 0 ngày |
| #6 kéo dài 2 ngày | 57 | 55 | 78 | 76 | 84 | 22/02, +2 |
| #10 kéo dài 2 ngày | 57 | 55 | 78 | 76 | 84 | 22/02, +2 |
| #7 kéo dài 1 ngày | 55 | 55 | 76 | 76 | 82 | 20/02, hết float #7 |
| #7 kéo dài 2 ngày | 56 | 55 | 77 | 76 | 83 | 21/02, +1 |
| #21 kéo dài 2 ngày | 55 | 55 | 76 | 78 | 84 | 22/02, +2 do nhánh tài liệu |
| #6 và #10 cùng kéo dài 2 ngày | 57 | 55 | 78 | 76 | 84 | +2, không cộng thành +4 |
| #6 +2; #14 rút 2 ngày | 55 | 55 | 76 | 76 | 82 | Khôi phục mô hình về hạn, chưa chứng minh khả thi |

Kết quả tính toán là stress test của baseline, chưa phải kế hoạch điều chỉnh đã duyệt. Nén một nhánh không bảo đảm rút toàn dự án: Task 04 đã thử Fast Tracking/Crashing, EF #24 vẫn 82 do nhánh #18 và #21/#23. Chỉ xem kịch bản #14 −2 khi pilot tài nguyên/đầu vào và QA đạt, không tăng tốc bằng việc bỏ bước kiểm thử. Nếu #10/#12 hoặc #21 cũng trễ, phải tính lại toàn mạng. Chưa đủ actual start, remaining duration, ngày bàn giao, GPU quota để chạy forecast thực; không điền ETA giả.

### 7.4. Phương án ứng phó và xử lý blocker

| Hành động / phụ thuộc | Chủ trì + hỗ trợ đúng RACI/cân bằng | Hạn kiểm soát đề xuất (không đổi Target gốc) | Điều kiện/hiện vật để gỡ blocker |
|---|---|---|---|
| A1 — Chốt M1, xác minh D1 và phần lõi #7 | Vân, Ý/Hằng review; phối hợp #34 | 30/12 báo ETA và vị trí bundle; 03/01 kiểm tra #7 | Dataset/split/hash, parse, mẫu tối thiểu, review QA; nếu leakage, cách ly theo mục 6. |
| A2 — Chốt D2 trước chạy reward và SFT | Du, Hằng/Vân backup K4, Diệu tích hợp | 30/12 báo ETA; 01–05/01 kiểm tra test, báo PM blocker | Parser/Verifier/Sandbox test, lệnh chạy và log, giao diện ổn định. Không coi fixture #34 là nghiệm thu D2. |
| A3 — Bảo vệ #14/#15/#16 và GPU | Diệu, Du hỗ trợ reward và backup K5, Ý theo dõi log; #30 | 30/12 xác minh GPU/pilot/ETA; rà 04/01, 06/01, 11/01 | Lịch Lab/Cloud, quota/VRAM, pilot, notebook/log, checkpoint, dữ liệu đã kiểm; giới hạn Cloud thuê bù tối đa 20h trong nhu cầu 120 GPU-h, chi tiêu chỉ khi PM duyệt. |
| A4 — Bảo vệ #18/#19 và test cố định | Hằng, Vân kiểm test, Du hỗ trợ lỗi verifier | 04/01 kiểm tra điều kiện; 08/01 rà khởi động eval; 11/01 rà M2 forecast | Frozen test/hash, config/seed, script KPI; chỉ chấm kết quả đủ điều kiện, không công bố số chưa đo. |
| A5 — Bảo vệ nhánh LOE #21→#23→#24 | Ý, các owner cung cấp manifest/checkpoint/log | 30/12 kiểm kê nơi lưu; 04/01 rà lại; 11/01 tổng hợp | Repo/commit/config/log và hướng dẫn tái lập theo đúng acceptance criteria; dự kiến thiếu thì CR, không kéo cả #21 sang Done vì có file quản trị. |
| A6 — Escalate và giữ scope | Ý (PM) + người bị ảnh hưởng/QA | Trong 1 ngày sau phát hiện trigger | Mỗi owner báo actual start/finish (nếu có), remaining effort/duration, ETA, blocker và link chứng cứ; PM lập PDM forecast + kiểm tra BAC/nguồn lực; CR nếu đổi baseline. #8/#17/#22 tiếp tục Backlog. |

**Kiểm tra khả năng phân tải:** kế hoạch GĐ1 207,5/234h; Vân chỉ còn 1h, Du 3h ở GĐ1, tránh dồn thêm giờ khi chưa có báo cáo tải thực tế. GĐ2 146/198h, công suất kế hoạch còn trống theo người: Ý 9,5h (33−23,5), Vân 10,5h (33−22,5), Du 10h (42−32), Diệu 9h (48−39), Hằng 13h (42−29), tổng 52h. Đây là khoảng trống kế hoạch, không phải cam kết còn rảnh sau lịch thi. Đề xuất thử phân bổ **tối đa 6h trong GĐ2** từ quỹ dự phòng nguồn lực đang quản lý tập trung: Ý 2h kiểm soát/review log; Hằng 2h QA dữ liệu/Verifier; Du 2h hỗ trợ tích hợp reward, nếu các owner xác nhận rảnh và RACI phù hợp. Khi dùng đủ giả định: GĐ2 152/198h; Ý 25,5/33, Hằng 31/42, Du 34/42 đều ≤100%. Chi phí quy đổi 6×200.000=1.200.000đ nằm dưới đề xuất earmark R03 2.000.000đ ở mục 4.3; **chưa duyệt giải ngân, chưa phát sinh AC**. Không cộng 6h vào BAC 110.880.000 đ lần nữa khi chỉ dùng dự phòng đã có; ghi nhận/duyệt qua PM và cập nhật EVM theo chứng từ. Nếu quá hạn/tải/kỹ năng/tiền mặt, xét CR theo Task 01; không lấy 55h đệm tổng làm bằng chứng còn rảnh.

### 7.5. Theo dõi và cảnh báo theo hai lịch

| Ngày kiểm soát (kế hoạch) | Việc cần rà | Kết quả / điều kiện quyết định |
|---|---|---|
| 29/12 (đã làm) | Kiểm tra Issue, Target, R03, tái tính CPM và stress test | Cảnh báo M1 thiếu evidence; 7 Issue quá Target/Todo; sửa hiểu nhầm đệm, chưa có ETA thực. |
| 30/12 | Kiểm tra #26 và phản hồi A1–A5; đối chiếu M1 | Nếu chưa có ETA/hiện vật: giữ đỏ, yêu cầu owner ghi comment và escalates. |
| 03–04/01 | #29 đến hạn 03/01; #7 03/01 và #14 04/01 | Rà D1/D2/GPU; dự báo EF #16/#18 ≤55 và người phụ trách, lập CR nếu vượt. |
| 06–07/01 | #27 06/01, #28 07/01, #15 06/01; đánh giá #18 bắt đầu 08/01 | Rà liên kết chất lượng–HSMT–BAC và công việc kỹ thuật; không hạ chuẩn QA. |
| 11/01 | #30/#31/#34 đến hạn | Rà bằng chứng xử lý top 3 rủi ro; nếu còn blocker, trình PM chấp nhận rủi ro/hồ sơ quản trị có điều kiện, không đóng giả. |
| 12–13/01 | #32 12/01; #33/#35 13/01; khóa nội bộ | Đối chiếu Plan–Actual, SHA cá nhân, 5 tệp + slide + 2 ảnh live; nếu thiếu thì ưu tiên hồ sơ bắt buộc, thông báo PM/GVHD kèm hạn chế; xác nhận giờ bảo vệ để đủ ≥24h. |

Duy trì nhịp tối thiểu 2 lần/tuần và kiểm tra hằng ngày khi đỏ; các ngày trên là lịch đề xuất, không phải các cuộc họp/kiểm thử đã diễn ra. Chỉ số theo dõi: số gói quá Target chưa có nghiệm thu; số gói TF≤1; ETA−Target (ngày; chỉ tính khi owner cung cấp ETA); EF forecast−deadline; SPI = EV/PV nếu PV>0 và EV xác minh; % Issue đóng chỉ dùng cho hồ sơ Plan–Actual, không dùng thay EV. Khi trễ mốc, ghi Issue, ngày cảnh báo, owner, tác động WBS/PERT/CPM/BAC, phương án, người quyết định, link CR/commit và ngày kiểm tra tiếp. Chỉ chuyển cảnh báo từ đỏ sang vàng/xanh sau evidence được QA kiểm, forecast và cổng phù hợp, PM đồng ý điểm P/I mới.

### 7.6. Điều kiện trình review / nghiệm thu

- [x] Đối chiếu R03, P/I/owner, Issue và nhãn; sửa câu “đệm 2 ngày” sai bối cảnh, không đổi baseline.
- [x] Rà Project và metadata Issue thật ngày 29/12; tái tính CPM 21 gói/38 cạnh, stress test các nhánh; phân biệt giả lập với actual.
- [x] Lập trigger, phương án, giới hạn nguồn lực/BAC, danh sách người phụ trách và ngày kiểm soát, phương thức CR; kết nối #30/#34 và #35.
- [ ] Owner cung cấp ETA, actual và hiện vật; QA xác nhận D1/D2/cổng M1 và cập nhật forecast; không coi tài liệu quản lý là minh chứng kỹ thuật.
- [ ] PM/QA review nội dung #31; rà lại trước 11/01; nếu hồ sơ quản lý đã đủ nhưng rủi ro kỹ thuật chưa giải quyết, ghi quyết định chấp nhận có điều kiện riêng, không đóng nhầm các issue kỹ thuật.
- [ ] PM xác nhận giờ thi; cập nhật ảnh live lúc chốt 13/01 theo #35, không sử dụng snapshot 29/12 như ảnh đóng dự án.

**Kết luận:** R03 đang được quản trị, không coi là đã loại bỏ. Trình In Review sau commit có nội dung thực chất `[final]` và `Refs #31` (F10/F11); giữ Issue open chờ review và quyết định xử lý blocker. Không sử dụng `Closes #31` trước nghiệm thu. Các thông tin số liệu BAC/EVM và các mục xử lý R02 của thành viên khác được giữ nguyên.


---

## 8. Kế hoạch ứng phó rủi ro thiếu GPU và tài nguyên tính toán – R01 (FINAL-08)

### 8.1. Thông tin nhiệm vụ

| Nội dung | Thông tin |
|---|---|
| Mã nhiệm vụ | FINAL-08 |
| Issue | [#30 – Ứng phó rủi ro thiếu GPU và tài nguyên tính toán](https://github.com/nhuy3011/project-qldacnttt/issues/30) |
| Mã rủi ro | R01 |
| Risk Owner | Nguyễn Thị Diệu (@dieung100206) |
| Vai trò | Dev/ML/RL |
| Ngày bắt đầu | 28/12/2026 |
| Ngày hoàn thành dự kiến | 11/01/2027 |
| Milestone | M_FINAL – Đồ án Cuối kỳ CSE392 |
| Nhãn | final-project, risk:high, priority:high |
| Chiến lược ứng phó | Mitigate – Giảm thiểu rủi ro |

### 8.2. Mục tiêu và phạm vi thực hiện

Nhiệm vụ nhằm xây dựng phương án quản trị rủi ro thiếu tài nguyên tính toán phục vụ đề tài nghiên cứu:

**Nâng cao năng lực lập luận toán Giải tích của mô hình ngôn ngữ lớn thông qua học tăng cường và tính toán ký hiệu.**

Các mục tiêu cụ thể:

1. Xác định xác suất, mức độ ảnh hưởng và điểm rủi ro R01.
2. Đánh giá khả năng đáp ứng tài nguyên GPU, RAM và lưu trữ.
3. Xây dựng phương án sử dụng tài nguyên phù hợp với điều kiện của nhóm sinh viên.
4. Đề xuất phương án giảm quy mô thử nghiệm và tối ưu bộ nhớ.
5. Kiểm soát chi phí thuê tài nguyên trong giới hạn ngân sách.
6. Xác định trigger, người phụ trách và phương án xử lý.
7. Lưu nhật ký giám sát và minh chứng kiểm tra.
8. Kiểm tra tính nhất quán với Scope, Schedule, Resource và Cost Baseline.

Phạm vi nhiệm vụ tập trung vào quản trị rủi ro và xây dựng phương án ứng phó. Không sử dụng kết quả lập kế hoạch để thay thế kết quả thực nghiệm NCKH.

### 8.3. Nhận diện và đánh giá rủi ro

#### 8.3.1. Nguyên nhân phát sinh

Dự án sử dụng mô hình ngôn ngữ lớn kết hợp SFT, RLVR và SymPy Verifier. Các công việc huấn luyện và đánh giá có thể yêu cầu tài nguyên GPU vượt quá khả năng của máy tính cá nhân.

Những nguyên nhân chính gồm:

- Nhóm gồm 5 sinh viên, ngân sách nghiên cứu có giới hạn.
- Laptop cá nhân có RAM 16 GB, khả năng GPU/VRAM chưa được xác minh đầy đủ.
- GPU miễn phí trên Kaggle và Google Colab phụ thuộc hạn mức và tình trạng cấp phát.
- Phiên chạy Cloud có thể bị gián đoạn.
- Huấn luyện SFT hoặc RLVR có thể phát sinh lỗi Out of Memory (OOM).
- Checkpoint, dữ liệu và log thực nghiệm có thể vượt dung lượng lưu trữ khả dụng.
- Việc thuê GPU kéo dài có thể phát sinh chi phí ngoài dự toán.

#### 8.3.2. Đánh giá xác suất và ảnh hưởng

Áp dụng thang điểm từ 1 đến 5 theo Risk Register tại mục 4.

| Chỉ tiêu | Giá trị | Giải thích |
|---|---:|---|
| Probability (P) | 4 | Khả năng xảy ra cao do nguồn GPU chưa được bảo đảm |
| Impact (I) | 5 | Ảnh hưởng nghiêm trọng đến huấn luyện, đánh giá và đường găng |
| Risk Score | 20 | P × I = 4 × 5 |
| Mức rủi ro | Cao | Thuộc ngưỡng 15–25 |

Công thức:

Risk Score = Probability × Impact

Risk Score = 4 × 5 = 20/25

#### 8.3.3. Ngưỡng phân loại

| Khoảng điểm | Mức độ | Hướng xử lý |
|---|---|---|
| 1–5 | Thấp | Theo dõi định kỳ |
| 6–14 | Trung bình | Lập biện pháp kiểm soát |
| 15–25 | Cao | Ưu tiên ứng phó, giao Risk Owner và báo cáo PM |

R01 thuộc nhóm ba rủi ro cao của dự án, cùng với R02 – rủi ro dữ liệu/benchmark và R03 – rủi ro đường găng.

Giữ nguyên P = 4, I = 5 cho đến khi có minh chứng kiểm chứng và quyết định của PM. Điểm đánh giá mang tính định tính, không phải xác suất thống kê.

### 8.4. Phân tích và đề xuất nguồn lực thực tế

#### 8.4.1. Phương án hạ tầng phù hợp với sinh viên

Do dự án được thực hiện bởi nhóm sinh viên nghiên cứu khoa học, nhóm không đề xuất mua GPU chuyên dụng hoặc xây dựng máy chủ huấn luyện riêng.

Phương án ưu tiên sử dụng máy tính cá nhân kết hợp tài nguyên điện toán đám mây miễn phí và thuê GPU theo giờ khi cần thiết.

| STT | Tài nguyên | Cấu hình hoặc quy mô | Mục đích |
|---:|---|---|---|
| 1 | Laptop cá nhân | 5 máy Intel Core i7 | Phát triển mã nguồn, tài liệu |
| 2 | RAM | 16 GB/máy | Xử lý dữ liệu, kiểm thử |
| 3 | Lưu trữ cá nhân | 512 GB/máy | Lưu mã nguồn, dữ liệu và log |
| 4 | Kaggle Notebooks | NVIDIA T4 16 GB/GPU khi được cấp | Inference, pilot, SFT |
| 5 | Google Colab Free | GPU tùy phiên được cấp phát | Kiểm thử và dự phòng |
| 6 | Cloud GPU thuê theo giờ | RTX 3090 24 GB VRAM hoặc tương đương | SFT/RLVR khi nguồn miễn phí không đáp ứng |
| 7 | Lưu trữ trực tuyến | Theo dung lượng thực tế được cấp | Sao lưu dữ liệu, adapter và log |
| 8 | GitHub | Kho mã nguồn và tài liệu hiện có | Quản lý phiên bản, minh chứng |

**Chi phí đầu tư mua phần cứng mới đề xuất: 0 VNĐ.**

Kaggle cung cấp lựa chọn T4 x2, mỗi GPU có 16 GB VRAM riêng. Không mặc định rằng hai GPU có thể được sử dụng như một GPU 32 GB.

GPU, quota, thời lượng phiên và dung lượng lưu trữ miễn phí phải được kiểm tra thực tế trước khi lập lịch chạy.

#### 8.4.2. Đánh giá khả năng đáp ứng

| Tài nguyên | Trạng thái | Đánh giá |
|---|---|---|
| Laptop Core i7 | Đã được PM xác nhận cấu hình chung | Phù hợp phát triển và kiểm thử |
| RAM 16 GB | Đã được PM xác nhận cấu hình chung | Phù hợp xử lý dữ liệu quy mô kiểm soát |
| Lưu trữ 512 GB | Đã được PM xác nhận tổng dung lượng | Đã đối chiếu ổ C còn 20,4 GB / 201 GB, ổ D còn 165 GB / 273 GB (30/12/2026) |
| GPU T4 16 GB | Có phương án sử dụng miễn phí | Thấy tùy chọn GPU T4 x2 trên Kaggle; chưa thấy quota giờ còn lại |
| GPU RTX 3090 | Có phương án thuê theo giờ | Chỉ thuê khi được PM phê duyệt |
| GPU-hours | Có ước lượng kế hoạch | Chưa xác nhận đủ số giờ được cấp |
| Huấn luyện RLVR | Phụ thuộc pilot | Chưa kết luận đủ tài nguyên |

Máy tính cá nhân không được mặc định có khả năng huấn luyện đầy đủ LLM. Các tác vụ tính toán nặng được thực hiện trên GPU phù hợp sau khi kiểm tra thực tế.

### 8.5. Ước lượng nhu cầu GPU theo WBS

Kế thừa nhu cầu GPU-hours trong Task 03:

| WBS | Issue | Công việc | GPU-hours kế hoạch |
|---|---|---|---:|
| 4.1 | #13 | Thiết lập Baseline LLM | 12 |
| 4.2 | #14 | Cold-start SFT bằng LoRA/QLoRA | 24 |
| 4.4 | #16 | Huấn luyện RLVR | 48 |
| 5.2 | #19 | Ablation Study | 36 |
| | | **Tổng cộng** | **120** |

Quy ước:

- Một GPU hoạt động trong một giờ được tính là một GPU-hour.
- Hai GPU được sử dụng đồng thời trong một giờ được tính là hai GPU-hours.
- GPU-hours khác với giờ công của thành viên dự án.

Nhu cầu 120 GPU-hours là ước lượng đường cơ sở, không phải thời gian đã sử dụng thực tế hoặc tài nguyên đã được nhà cung cấp cam kết.

### 8.6. Phương án giảm thiểu nhu cầu tài nguyên

#### 8.6.1. Lựa chọn quy mô mô hình

| Mục đích | Mô hình đề xuất | Phương án |
|---|---|---|
| Pilot | Qwen3-1.7B Base hoặc tương đương | Kiểm tra pipeline và nhu cầu bộ nhớ |
| Thực nghiệm chính | Qwen3-4B Base | Sử dụng nếu pilot xác nhận khả thi |
| Mô hình lớn hơn | Chưa ưu tiên | Chỉ xem xét khi đủ tài nguyên và được duyệt |

Mô hình nhỏ 1.7B chỉ được sử dụng để chạy pilot và kiểm tra kỹ thuật, không tự động thay thế mô hình thực nghiệm chính thuộc phạm vi 3B–7B của dự án.

Nếu cần thay đổi quy mô mô hình chính, phải đánh giá ảnh hưởng đến mục tiêu nghiên cứu và trình PM/GVHD xem xét.

#### 8.6.2. Các kỹ thuật tối ưu

| Kỹ thuật | Mục đích |
|---|---|
| LoRA | Chỉ tinh chỉnh một phần tham số |
| QLoRA 4-bit | Giảm bộ nhớ cần cho trọng số mô hình |
| Gradient Checkpointing | Giảm bộ nhớ lưu activation |
| Gradient Accumulation | Duy trì effective batch size với micro-batch nhỏ |
| Giảm micro-batch size | Hạn chế lỗi thiếu VRAM |
| Giới hạn sequence length phù hợp | Kiểm soát bộ nhớ và thời gian xử lý |
| Lưu adapter checkpoint | Hạn chế mất kết quả khi phiên chạy bị ngắt |
| Early Stopping có tiêu chí | Hạn chế huấn luyện không hiệu quả |

Các kỹ thuật được lựa chọn dựa trên kết quả pilot, không khẳng định trước rằng mọi cấu hình đều chạy được với GPU 16 GB.

#### 8.6.3. Quy trình pilot

1. Xác nhận GPU, VRAM, RAM và dung lượng trống.
2. Chuẩn bị môi trường và phiên bản thư viện.
3. Chạy thử một tập dữ liệu nhỏ đã được kiểm tra.
4. Thử inference và SFT với micro-batch nhỏ.
5. Kiểm tra khả năng gọi SymPy Verifier và tính reward.
6. Chạy pilot RLVR riêng nếu điều kiện cho phép.
7. Ghi nhận VRAM cao nhất, thời gian xử lý, lỗi OOM và khả năng lưu checkpoint.
8. Ước lượng thời gian thực nghiệm đầy đủ.
9. Báo PM để quyết định giữ nguyên hay điều chỉnh phương án.

Không sử dụng kết quả pilot quy mô nhỏ làm kết quả benchmark chính thức.

Không được tự ý bỏ cấu hình Ablation, thay đổi tập test hoặc hạ tiêu chí chất lượng để giảm chi phí.

### 8.7. Kế hoạch giám sát tài nguyên

#### 8.7.1. Các chỉ số giám sát

| Chỉ số | Phương pháp theo dõi | Ngưỡng cảnh báo đề xuất |
|---|---|---|
| GPU availability | Kiểm tra Lab/Kaggle/Colab | Không có GPU phù hợp trước lượt chạy |
| VRAM utilization | nvidia-smi hoặc PyTorch | Sử dụng từ 90% trở lên kéo dài hoặc phát sinh OOM |
| RAM utilization | Task Manager hoặc công cụ hệ thống | Sử dụng từ 90% trở lên kéo dài |
| Storage | Kiểm tra dung lượng trống | Không đủ cho dữ liệu và checkpoint kế tiếp |
| GPU-hours | Nhật ký phiên chạy | Dự báo vượt kế hoạch 120 GPU-hours |
| Cloud cost | Dashboard và hóa đơn | Dự báo vượt 600.000 VNĐ |
| Thời gian chạy | Training log | Dự báo chậm mốc nghiệm thu |
| Khả năng phục hồi | Kiểm tra checkpoint | Không thể tiếp tục từ checkpoint hợp lệ |

Các ngưỡng cảnh báo bổ sung là đề xuất kiểm soát cần được PM rà soát.

#### 8.7.2. Lịch giám sát

| Ngày dự kiến | Công việc | Người thực hiện |
|---|---|---|
| 30/12/2026 | Kiểm kê cấu hình, GPU và quota | Diệu |
| 04/01/2027 | Rà soát khả năng chạy SFT, pilot và bộ nhớ | Diệu, Du |
| 06/01/2027 | Kiểm tra dự báo GPU-hours, chi phí và tiến độ | Diệu, PM |
| 11/01/2027 | Tổng hợp nhật ký và minh chứng, trình nghiệm thu | Diệu |

Thực hiện giám sát tối thiểu hai lần mỗi tuần. Nếu rủi ro được kích hoạt, kiểm tra hằng ngày trong thời gian xử lý.

Các ngày trên là lịch kế hoạch, không phải xác nhận các hoạt động đã được thực hiện.

### 8.8. Điều kiện kích hoạt và phương án ứng phó

| Trigger | Điều kiện kích hoạt | Phương án ứng phó | Người phụ trách |
|---|---|---|---|
| T1 | Không có GPU miễn phí trước lượt huấn luyện | Kiểm tra nguồn Lab, Kaggle hoặc Colab khác được phép sử dụng | Diệu |
| T2 | Phát sinh lỗi GPU Out of Memory | Giảm micro-batch, sử dụng QLoRA/checkpointing, chạy lại pilot | Diệu |
| T3 | RAM hoặc lưu trữ không đủ | Xử lý dữ liệu theo từng batch, sao lưu và phân bổ dung lượng | Diệu, Vân |
| T4 | Phiên GPU bị gián đoạn | Khôi phục checkpoint hợp lệ và tiếp tục chạy | Diệu |
| T5 | GPU-hours dự báo vượt 120 giờ | Rà soát cấu hình, giảm lãng phí, đánh giá lại thời gian | Diệu, PM |
| T6 | Nguồn miễn phí không đủ | Xem xét thuê GPU trong hạn mức được phê duyệt | Diệu, PM |
| T7 | Chi phí thuê vượt 600.000 VNĐ hoặc cần vượt 20 GPU-hours thuê | Dừng phát sinh chi phí mới, trình yêu cầu thay đổi CR | PM |
| T8 | Thiếu tài nguyên làm chậm công việc trên đường găng | Báo PM, phối hợp Issue #31 để lập phương án phục hồi tiến độ | Diệu, PM |
| T9 | Phương án giảm quy mô làm ảnh hưởng tiêu chí đánh giá | Dừng thay đổi, trình PM/GVHD xem xét | Diệu, Hằng, PM |

Quy trình xử lý khi trigger xuất hiện:

Phát hiện rủi ro → Ghi nhật ký → Đánh giá ảnh hưởng → Báo PM → Phê duyệt phương án → Thực hiện → Kiểm tra lại.

### 8.9. Phương án sử dụng và thuê GPU

#### 8.9.1. Thứ tự ưu tiên

**Phương án A – Tài nguyên miễn phí**

- Tận dụng GPU phòng Lab nếu được hỗ trợ.
- Sử dụng Kaggle hoặc Google Colab theo quota thực tế.
- Ưu tiên chạy pilot và các công việc có thể chia thành phiên nhỏ.
- Không dựa vào giả định luôn có GPU miễn phí.

**Phương án B – Tối ưu mô hình**

- Sử dụng LoRA/QLoRA.
- Điều chỉnh micro-batch và gradient accumulation.
- Chia nhỏ phiên huấn luyện.
- Lưu checkpoint định kỳ.
- Ưu tiên mô hình 4B nếu đáp ứng tiêu chí nghiên cứu.

**Phương án C – Thuê GPU theo giờ**

- Tham khảo NVIDIA RTX 3090 24 GB VRAM hoặc GPU tương đương.
- Chỉ thuê phần tài nguyên còn thiếu.
- Kiểm tra giá, GPU khả dụng và các khoản phí bổ sung trước khi thuê.
- Chỉ sử dụng khi PM phê duyệt.
- Tắt phiên tính toán khi không sử dụng để tránh phát sinh chi phí.

**Phương án D – Quản lý thay đổi**

Nếu cả ba phương án trên không đáp ứng, Risk Owner lập báo cáo về tác động đến WBS, tiến độ, chi phí và chất lượng.

PM/GVHD xem xét CR trước khi thay đổi phạm vi hoặc đường cơ sở.

### 8.10. Dự toán và kiểm soát chi phí

#### 8.10.1. Chi phí hạ tầng đề xuất

| Hạng mục | Kinh phí kế hoạch |
|---|---:|
| Laptop cá nhân hiện có | 0 VNĐ |
| Mua GPU hoặc máy chủ mới | 0 VNĐ |
| Kaggle/Colab Free | 0 VNĐ trong hạn mức miễn phí |
| GPU Lab được hỗ trợ | 0 VNĐ nếu được cấp miễn phí |
| Cloud GPU dự phòng | Tối đa 600.000 VNĐ |

Đơn giá lập ngân sách hiện hành:

30.000 VNĐ/GPU-hour.

Số giờ thuê tối đa: 20 GPU-hours.

Chi phí thuê GPU tối đa theo dòng ngân sách:

20 × 30.000 = 600.000 VNĐ.

Đây là đơn giá và hạn mức lập kế hoạch, không phải giá đã thanh toán.

#### 8.10.2. Tham khảo giá thị trường

Theo bảng giá RTX 3090 trên Runpod, mức giá tham khảo tại thời điểm rà soát là khoảng 0,22–0,50 USD/GPU-hour tùy loại dịch vụ và tài nguyên khả dụng.

Với tỷ giá giả định phục vụ lập kế hoạch là 26.000 VNĐ/USD:

| Thời gian thuê | Chi phí GPU ước tính |
|---|---:|
| 5 GPU-hours | 28.600–65.000 VNĐ |
| 10 GPU-hours | 57.200–130.000 VNĐ |
| 20 GPU-hours | 114.400–260.000 VNĐ |

Chi phí trên chưa bao gồm thuế, lưu trữ, truyền dữ liệu và các khoản phí khác nếu có.

Giá thị trường được dùng để tham khảo tính khả thi. Giữ trần dự toán 600.000 VNĐ cho đến khi PM có quyết định điều chỉnh chính thức.

Nguồn tham khảo: [Runpod – RTX 3090 GPU Rental](https://www.runpod.io/gpu-models/rtx-3090).

#### 8.10.3. Các kịch bản phân bổ GPU-hours

| Kịch bản giả định | GPU-hours miễn phí | GPU-hours cần thuê | Chi phí theo dự toán | Quyết định đề xuất |
|---|---:|---:|---:|---|
| Đủ tài nguyên | 120 | 0 | 0 VNĐ | Không thuê |
| Thiếu nhẹ | 110 | 10 | 300.000 VNĐ | Xem xét thuê |
| Thiếu trong giới hạn | 100 | 20 | 600.000 VNĐ | Trình PM phê duyệt |
| Thiếu vượt giới hạn | 90 | 30 | 900.000 VNĐ | Lập CR, không tự ý thuê |

Công thức:

GPU-hours thiếu hụt = max(0, Nhu cầu GPU-hours - GPU-hours phù hợp đã xác nhận khả dụng).

GPU-hours thuê dự kiến phải được đối chiếu với lịch cấp phát thực tế, tốc độ pilot, khối lượng công việc còn lại và ngân sách còn lại.

20 GPU-hours thuê ngoài được dùng để bù vào nhu cầu 120 GPU-hours, không cộng thành 140 GPU-hours.

Các kịch bản là mô phỏng lập kế hoạch, không phải số GPU-hours đã sử dụng.

#### 8.10.4. Đối chiếu ngân sách dự án

| Nội dung | Giá trị baseline |
|---|---:|
| Tổng PERT E | 500 giờ |
| Đơn giá nhân công quy đổi | 200.000 VNĐ/giờ |
| Chi phí nhân công | 100.000.000 VNĐ |
| Cloud GPU | 600.000 VNĐ |
| Chi phí trực tiếp khác | 200.000 VNĐ |
| Tổng chi phí cơ sở | 100.800.000 VNĐ |
| Dự phòng 10% | 10.080.000 VNĐ |
| **BAC BTL** | **110.880.000 VNĐ** |

Khoản BAC phản ánh tổng giá trị dự toán dự án, bao gồm giá trị giờ công quy đổi, không phải số tiền mặt sinh viên phải đóng.

Chi phí tiền mặt kế hoạch tối đa của BTL là 880.000 VNĐ, gồm chi trực tiếp và dự phòng tương ứng.

Hạn mức ứng phó R01 đề xuất tại mục 4.3 là 2.000.000 VNĐ trong quỹ dự phòng chung, chủ yếu phục vụ nguồn lực khắc phục và tối ưu.

Khoản này không phải một ngân sách tiền mặt riêng và không được cộng thêm lần thứ hai vào BAC.

Mọi chi phí thực tế phải có chứng từ và được PM phê duyệt.

### 8.11. Đánh giá tác động đến đường cơ sở

| Đường cơ sở | Tác động của rủi ro | Biện pháp kiểm soát |
|---|---|---|
| Scope Baseline | Có nguy cơ không đáp ứng đủ thực nghiệm | Không tự ý loại bỏ deliverable lõi |
| Schedule Baseline | Có thể chậm SFT, RLVR, Ablation | Phối hợp Issue #31 |
| Resource Baseline | Thiếu GPU, RAM hoặc lưu trữ | Ưu tiên miễn phí và tối ưu cấu hình |
| Cost Baseline | Có thể tăng chi phí thuê GPU | Kiểm soát trần 600.000 VNĐ |
| Quality Baseline | Giảm quy mô có thể ảnh hưởng KPI | Giữ tiêu chí nghiệm thu và kiểm tra công bằng |

Hồ sơ Task 03 và Tệp 01 hiện ghi GPU mục tiêu 24–80 GB VRAM.

FINAL-08 đề xuất phương án phù hợp hơn với điều kiện sinh viên: sử dụng GPU T4 16 GB làm lựa chọn ưu tiên và RTX 3090 24 GB thuê theo giờ làm dự phòng.

Đây là đề xuất điều chỉnh phương án triển khai tài nguyên, chưa phải baseline mới đã được phê duyệt.

Sau khi PM chấp thuận, cần cập nhật đồng bộ:

- Tài liệu cơ cấu và năng lực nguồn lực.
- Tài liệu dự toán chi phí và hạ tầng.
- RBS.
- Resource Baseline trong Tệp 01.
- Risk Register R01 trong Tệp 02.
- Các tài liệu kế hoạch hoặc hồ sơ mời thầu có mô tả cấu hình GPU.

Nếu phương án mới tác động đến các chỉ tiêu baseline, thực hiện quản lý thay đổi theo quy trình CR.

Giữ nguyên phạm vi lõi, BAC và các mốc NCKH hiện hành trong thời gian chờ quyết định.

Ngày bảo vệ BTL 15/01/2027 không phải ngày kết thúc toàn bộ nghiên cứu NCKH.

### 8.12. Phân công trách nhiệm

| Thành viên | Vai trò | Trách nhiệm |
|---|---|---|
| Nguyễn Thị Diệu | Risk Owner, ML/RL | Kiểm kê GPU, chạy pilot, theo dõi GPU-hours, đề xuất ứng phó |
| Nguyễn Thị Như Ý | PM | Kiểm soát ngân sách, tiến độ, phê duyệt phương án và CR |
| Lê Việt Du | Tool/CAS | Hỗ trợ kiểm thử Verifier, Reward và pipeline |
| Ngô Thị Thanh Vân | Data | Kiểm soát dữ liệu và hỗ trợ lưu trữ |
| Nguyễn Thị Hằng | QA/Evaluation | Kiểm tra chất lượng và tính nhất quán của benchmark |

Phân công này phục vụ kiểm soát rủi ro R01, không thay đổi RACI chính thức của các gói WBS.

### 8.13. Nhật ký kiểm tra tài nguyên và minh chứng

#### 8.13.1. Bảng kiểm kê tài nguyên

| Nội dung kiểm tra | Kết quả thực tế | Minh chứng | Trạng thái |
|---|---|---|---|
| CPU laptop | Cần kiểm tra chi tiết | Ảnh Task Manager | Chờ xác minh |
| RAM | Cần kiểm tra mức sử dụng | Ảnh Task Manager | Chờ xác minh |
| GPU và VRAM | Cần kiểm kê cấu hình | Ảnh hoặc log GPU | Chờ xác minh |
| Dung lượng ổ đĩa trống | C: 20,4 GB / 201 GB; D: 165 GB / 273 GB | Ảnh chụp Devices and drives | Đã đối chiếu (30/12/2026) |
| Kaggle GPU | Thấy tùy chọn GPU T4 x2; chưa thấy quota giờ còn lại | Ảnh Accelerator và quota | Đối chiếu một phần |
| Colab GPU | Chưa xác nhận lượt cấp phát/quota trên ảnh | Ảnh runtime và log | Chờ xác minh |
| Pilot SFT/RLVR | Chưa có kết quả kiểm chứng | Notebook và training log | Chờ thực hiện |

#### 8.13.2. Nhật ký theo dõi rủi ro

| Ngày kiểm tra | Rủi ro | P | I | Điểm | Kết quả thực tế | Hành động | Minh chứng |
|---|---|---:|---:|---:|---|---|---|
| 30/12/2026 | R01 | 4 | 5 | 20 | Đã đối chiếu ảnh lưu trữ/Kaggle/Colab/Cloud (chưa có log pilot) | Cập nhật bảng & liên kết ảnh 8.13.3, chờ PM nghiệm thu | images/r01_storage.png, images/r01_kaggle_quota.png, images/r01_colab_runtime.png, images/r01_cloud_pricing.jpg |

Các dòng nhật ký thực tế phải được cập nhật sau từng lượt kiểm tra.

Không tự điền số liệu GPU-hours, VRAM sử dụng hoặc chi phí khi chưa có kết quả thực.

#### 8.13.3. Danh mục minh chứng cần lưu

| Tên minh chứng đề xuất | Nội dung |
|---|---|
| images/r01_gpu.png | Cấu hình GPU và VRAM |
| images/r01_ram.png | Dung lượng và mức sử dụng RAM |
| images/r01_storage.png | Dung lượng lưu trữ khả dụng |
| images/r01_kaggle_quota.png | Tài nguyên và quota GPU trên Kaggle |
| images/r01_colab_runtime.png | Runtime hoặc GPU được cấp trên Colab |
| images/r01_cloud_pricing.jpg | Giá GPU thuê tham khảo |
| r01_pilot_log.txt | Log kiểm thử pilot, nếu đã thực hiện |
- ![Minh chứng GPU](images/r01_gpu.png)
- ![Minh chứng RAM](images/r01_ram.png)
- ![Minh chứng lưu trữ](images/r01_storage.png)
- ![Hạn mức Kaggle](images/r01_kaggle_quota.png)
- ![Runtime Colab](images/r01_colab_runtime.png)
- ![Giá thuê Cloud GPU](images/r01_cloud_pricing.jpg)
Chỉ bổ sung các ảnh và log được thu thập thực tế. Không sử dụng ảnh minh họa từ Internet làm bằng chứng tài nguyên đã cấp cho nhóm.

Không lưu token, khóa API hoặc thông tin thanh toán cá nhân vào repository.

### 8.14. Đánh giá rủi ro sau ứng phó

Sau mỗi lượt ứng phó, Risk Owner kiểm tra:

1. Nguồn GPU có đáp ứng công việc tiếp theo hay không.
2. Pilot có hoàn thành mà không phát sinh OOM hay không.
3. Chi phí thuê có nằm trong hạn mức hay không.
4. Checkpoint có thể khôi phục được hay không.
5. Tiến độ có đáp ứng milestone hay không.
6. Các tiêu chí nghiệm thu có được giữ nguyên hay không.

Chỉ đề xuất giảm điểm P hoặc I sau khi có minh chứng đủ tin cậy và PM chấp thuận.

Tại thời điểm lập phương án, giữ R01:

- P = 4.
- I = 5.
- Risk Score = 20/25.
- Mức độ: Cao.
- Chiến lược: Mitigate.

Không kết luận rủi ro đã được loại bỏ khi chưa có kết quả kiểm chứng.

### 8.15. Nguồn tài liệu đối chiếu

**Nguồn nội bộ:**

1. [Tệp 01 – Tổng hợp dự án và Baseline](01_tong_hop_du_an_va_baseline.md).
2. Risk Register tại mục 4 của tài liệu này.
3. [Task 03 – Dự toán chi phí và hạ tầng](../03-uoc-luong-nguon-luc/05_du_toan_chi_phi_va_ha_tang.md).
4. [Task 03 – Cơ cấu phân rã nguồn lực RBS](../03-uoc-luong-nguon-luc/06_co_cau_phan_ra_nguon_luc_rbs.md).
5. [Issue #13 – Baseline LLM](https://github.com/nhuy3011/project-qldacnttt/issues/13).
6. [Issue #14 – Cold-start SFT](https://github.com/nhuy3011/project-qldacnttt/issues/14).
7. [Issue #16 – Huấn luyện RLVR](https://github.com/nhuy3011/project-qldacnttt/issues/16).
8. [Issue #19 – Ablation Study](https://github.com/nhuy3011/project-qldacnttt/issues/19).
9. [Issue #29 – BAC, EVM và Risk Register](https://github.com/nhuy3011/project-qldacnttt/issues/29).
10. [Issue #31 – Rủi ro đường găng](https://github.com/nhuy3011/project-qldacnttt/issues/31).

**Nguồn tham khảo bên ngoài:**

1. [Kaggle – Thông báo về GPU T4 x2](https://www.kaggle.com/product-announcements/735239).
2. [Google Colab – FAQ và giới hạn tài nguyên](https://research.google.com/colaboratory/faq.html).
3. [Runpod – RTX 3090 GPU Rental](https://www.runpod.io/gpu-models/rtx-3090).
4. [Hugging Face – Quantized Model Fine-tuning](https://huggingface.co/docs/transformers/en/quantization/finetune).

Các thông tin về dịch vụ, hạn mức và giá thuê cần được xác nhận lại tại thời điểm sử dụng thực tế.

### 8.16. Checklist nghiệm thu FINAL-08

| STT | Tiêu chí | Trạng thái bản dự thảo |
|---:|---|---|
| 1 | Xác định P, I và điểm rủi ro | Đã lập |
| 2 | Xác định ngưỡng rủi ro cao | Đã lập |
| 3 | Xây dựng phương án nguồn lực thực tế | Đã đề xuất |
| 4 | Xây dựng phương án giảm quy mô thử nghiệm | Đã đề xuất |
| 5 | Xác định trigger và hành động ứng phó | Đã lập |
| 6 | Kiểm soát chi phí thuê tài nguyên | Đã lập |
| 7 | Đối chiếu baseline và Risk Register | Đã đối chiếu số liệu, chờ PM duyệt phương án GPU mới |
| 8 | Bổ sung nhật ký và minh chứng thực tế | Đã cập nhật (30/12/2026) |
| 9 | Commit cá nhân trên nhánh nhóm | Đã commit (cd15e79) |
| 10 | Chuyển In Review và bàn giao PM | Đã chuyển In Review |
| 11 | PM nghiệm thu và đóng Issue | Chờ phê duyệt |

### 8.17. Kết luận

R01 là rủi ro mức cao, có khả năng ảnh hưởng trực tiếp đến công việc huấn luyện, đánh giá mô hình và tiến độ nghiên cứu.

Phương án đề xuất phù hợp với điều kiện của nhóm sinh viên, không yêu cầu đầu tư mua máy chủ hoặc GPU chuyên dụng.

Nhóm ưu tiên nguồn GPU miễn phí, tối ưu mô hình bằng LoRA/QLoRA và chỉ thuê GPU theo giờ khi thực sự cần thiết.

Mọi phát sinh chi phí, điều chỉnh phạm vi hoặc thay đổi đường cơ sở phải được PM kiểm soát và phê duyệt.

Sau khi hoàn thiện nhật ký, minh chứng và kiểm tra tính nhất quán, Risk Owner thực hiện commit trên nhánh nhom10-66httt2 với Refs #30, chuyển trạng thái In Review và bàn giao PM nghiệm thu.

Refs #30.

- [ ] Commit tài liệu có liên kết Issue #30.
- [ ] Chuyển In Review để PM kiểm tra.
- [ ] PM nghiệm thu và quyết định đóng Issue.

R01 vẫn được giữ ở mức rủi ro cao khi chưa có đủ bằng chứng giảm thiểu.



---

## 9. Biên bản tự kiểm tra chéo FINAL-03 – 30/12/2026 (Refs #29)

Rà soát bởi người phụ trách, có trợ lý AI hỗ trợ tính lại và đối chiếu GitHub; chưa phải kết quả nghiệm thu độc lập của reviewer/PM. Căn cứ đề BTL CSE392 v2 trang 4, 6, 8–9 (F01/F03/F04/F10–F12), [Baseline mục 2.2–2.4](01_tong_hop_du_an_va_baseline.md), [HSMT mục 1 và 4.5](04_ho_so_goi_thau_rut_gon.md), [PERT Task 03](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md), [dự toán Task 03 mục 6.4](../03-uoc-luong-nguon-luc/05_du_toan_chi_phi_va_ha_tang.md).

| Kiểm tra | Kết quả đối chiếu | Kết luận tự kiểm |
|---|---|---|
| BAC | 390 + 97 + 13 = 500h; 500 × 200.000 + 600.000 + 200.000 = 100.800.000; × 1,10 = **110.880.000 VNĐ**, khớp Tệp 01 mục 2.4 và Tệp 04 mục 1 | Khớp; không cộng 75h dự phòng công suất/35h gói điều kiện; không dùng dự toán lịch sử 44.643.000 đ thay BAC |
| PV theo giai đoạn | 41,5 + 166 = 207,5h; 146h; 120 + 26,5 = 146,5h; tổng 500h. Tổng PV kỳ: 9.130.000 + 36.586.000 + 32.516.000 + 26.598.000 + 6.050.000 = 110.880.000 | Khớp giờ cân bằng và lũy kế; phân kỳ nội giai đoạn là đề xuất, chờ PM khóa |
| Ngày mốc | M0 13/12, M1 27/12, M2 24/01, M3 14/02, bảo vệ NCKH 20/02; GĐ2 28 ngày, giữa kỳ 14 ngày; M_FINAL BTL tách riêng | Khớp Tệp 01 mục 2.3; M2 nghiệm thu D3, có phần chuẩn bị/eval, không khẳng định D4 đã nghiệm thu ở M2 |
| EVM tại 50% thời gian (giả lập) | PV = 45.716.000 + 0,50 × 32.516.000 = 61.974.000; EV = 45.716.000 + 0,35 × 32.516.000 = 57.096.600; AC = 309 × 200.000 + 200.000 = 62.000.000 | Khớp; EV/AC không phải actual |
| Tính lại chỉ số | SV = −4.877.400; CV = −4.903.400; SPI = 0,9212992545; CPI = 0,9209129032; EAC = 120.402.265,634; ETC = 58.402.265,634; VAC = −9.522.265,634 | Khớp sau làm tròn mục 3.2; đủ sáu chỉ số bắt buộc và ETC; hai hành động mục 3.3 |
| Risk Register và issue | R01–R03: 4×5=20; R04–R07: 3×4=12; R08: 3×3=9; R09: 2×4=8; R10: 2×3=6; 10 rủi ro có owner/trigger/chiến lược | Khớp F04; [#30](https://github.com/nhuy3011/project-qldacnttt/issues/30) (Diệu), [#34](https://github.com/nhuy3011/project-qldacnttt/issues/34) (Vân), [#31](https://github.com/nhuy3011/project-qldacnttt/issues/31) (Ý) đang mở, đều có risk:high và M_FINAL |
| Dự phòng | 2.000.000 + 1.800.000 + 2.000.000 + 3.200.000 + 1.080.000 = 10.080.000 | Khớp BAC, không cộng lần hai, không ghi AC khi thiếu chứng từ/CR |

**Kết quả:** chưa phát hiện sai lệch số học trong F03/F04 hoặc mâu thuẫn BAC/PV với hồ sơ hiện hành. Slide #33 chưa có tệp trên nhánh khi kiểm kê, cần Hằng đối chiếu khi phát hành. Tại [#29](https://github.com/nhuy3011/project-qldacnttt/issues/29), PM phân công @nguyennhang416 review chéo ngày 30/12; chưa có yêu cầu sửa cụ thể hay xác nhận nghiệm thu. Giữ issue mở/In Review; tiếp nhận và ghi nhật ký khi reviewer/PM phản hồi, không tự chuyển Done. Phần thực nghiệm R02 phụ thuộc #34; không dùng EVM mô phỏng làm bằng chứng thực nghiệm.


---

## 10. Cập nhật kiểm soát R02 ngày 30/12/2026 – BLOCKED hiện vật thực nghiệm (Refs #34)

### 10.1. Kiểm kê nguồn hiện vật mới nhất

Đối chiếu lại nhánh nhóm từ bản tài liệu có commit [ce14815](https://github.com/nhuy3011/project-qldacnttt/commit/ce148159802bebec7757ffa1417687b6ef9656ae), danh sách tệp recursive (không bị cắt), GitHub Actions (0 artifact) và Releases (không có bản phát hành). Các issue kỹ thuật dưới đây vẫn mở, không có comment/link hiện vật tại thời điểm kiểm tra. Không suy luận rằng toàn bộ dữ liệu ngoài GitHub không tồn tại; nguồn lưu bên ngoài chưa được cung cấp.

| Gate / nguồn | Hiện vật cần nhận và cách xác minh | Kết quả ngày 30/12 | Owner phối hợp |
|---|---|---|---|
| D1 #5–#7 | URL nguồn/giấy phép, số mẫu theo chủ đề và split, dataset/generated/test, manifest/hash, report loại trùng/near-duplicate và parse/đáp án; kiểm >=2.000 mẫu chuẩn hóa, >=3.000 mẫu generator, parse >95%, test 100%, không leakage | **BLOCKED** – chưa có bundle thật, chưa xác định số lượng/chất lượng/split | Vân (Data), Du (parser), Hằng (QA) |
| D2 #9/#10/#12 | Commit parser/Verifier/sandbox, phiên bản, ca đối chứng và log gốc: tương đương/không tương đương, số học, lỗi, miền/điểm kỳ dị, nguyên hàm, timeout 2–5s, file/OS/mạng/bộ nhớ | **BLOCKED** – không thấy log/module của nhóm; ca smoke SymPy cũ không thay thế Verifier thực | Du cung cấp; Hằng review QA |
| D4 #18–#20 | JSONL dự đoán đủ 5 cấu hình trên frozen test cùng hash; Pass@1, tool-error, timeout và case study; config, seed, raw predictions | **BLOCKED** – chưa có benchmark thật; không tính KPI | Hằng (eval), Diệu (ML), Vân (test) |
| D5 #21 | Manifest, source commit, version, log URI, seed, lệnh tái lập; truy vết dữ liệu gốc được phép chia sẻ | **BLOCKED** – chưa có log/manifest thực | Ý/PM, các owner |

### 10.2. Kiểm thử lại công cụ hiện có

Chạy lại mã [audit_r02.py](audit_r02.py) và [test_audit_r02.py](test_audit_r02.py) bằng Python 3.12.16 trong thư mục tạm, không sửa mã hoặc dữ liệu nhóm. Kết quả thực chạy: **16/16 kịch bản đối chứng đúng kỳ vọng**, gồm 1 READY_FOR_HUMAN_REVIEW, 1 BLOCKED và 14 FAIL có chủ đích. Chạy audit với thư mục trống: exit code 2, BLOCKED, 10 kiểm tra báo thiếu, metrics = {}. Kết quả lặp lại nhất quán với [log test](audit_r02_test.txt) và [báo cáo thiếu hiện vật](audit_r02_missing.json) đã lưu. Không có dataset/Verifier/benchmark thật để chạy; không tạo mẫu nghiên cứu giả, không công bố tỷ lệ parse, Pass@1 hay KPI mới. Công cụ sàng lọc trùng theo fingerprint/nhóm; QA vẫn phải soát trùng ngữ nghĩa, nguồn, đáp án, và xác minh log gốc độc lập.

### 10.3. Quyết định và kế hoạch gỡ blocker

- Giữ R02 P=4, I=5, P×I=20/25 (Cao), nhãn risk:high, owner Vân; dự phòng 1.800.000 VNĐ nằm trong BAC 110.880.000, chưa đề nghị giải ngân hoặc ghi AC. Trigger thiếu hiện vật đang xảy ra; chưa có bằng chứng giảm P/I. Tiếp tục kiểm soát theo mục 6.2–6.7.
- Khi nhận bundle có quyền sử dụng, đối chiếu manifest với byte gốc và nguồn; chạy python audit_r02.py /duong/dan/bundle; lưu báo cáo thật và SHA-256, đối chiếu thủ công nguồn/near-duplicate/đáp án. FAIL: cách ly lô, xử lý lỗi và đánh giá lại cùng frozen test; BLOCKED: ghi rõ tệp thiếu; READY_FOR_HUMAN_REVIEW chỉ gửi reviewer, không tự nghiệm thu. Không lưu dữ liệu riêng tư/không có giấy phép vào repo công khai.
- Báo PM @nhuy3011 và reviewer @levietdu2006-bit: xác nhận nguồn lưu và phối hợp Hằng/Diệu/Du bàn giao đúng artifact; mục tiêu kiểm soát trước 11/01/2027, M_FINAL 14/01/2027. Nếu chưa đến mốc thực nghiệm NCKH, đề nghị PM xác nhận bằng văn bản phạm vi nghiệm thu **hồ sơ quản trị rủi ro có điều kiện**; phải ghi blocker công khai và không xác nhận các gate kỹ thuật đạt.
- Trạng thái #34: **BLOCKED về hiện vật thực tế / giữ In Progress** cho đến khi có đủ minh chứng hoặc PM đồng ý nghiệm thu có điều kiện. Chỉ chuyển In Review sau khi đủ điều kiện, không tự Done hoặc đóng issue. Chuẩn bị nội dung báo cáo với trợ lý AI hỗ trợ kiểm kê/chạy lại test, không phải kết quả nghiệm thu độc lập.


### 10.4. Phiếu tiếp nhận minh chứng R02 (chưa có hiện vật – không điền số giả)

Mỗi owner gửi link/commit của hiện vật gốc và xác nhận quyền sử dụng tại #34; Vân ghi lại thông tin vào bảng dưới đây khi nhận. Nếu hiện vật chỉ lưu ngoài GitHub, gửi link có quyền truy cập cho PM/reviewer, không đăng dữ liệu riêng tư vào kho công khai.

| Bên bàn giao | Gói hiện vật cần nhận | Link/commit + phiên bản/hash | Quyết định hiện tại |
|---|---|---|---|
| Vân – #5/#6/#7 | Dataset, generator, danh sách nguồn và license, thống kê N theo split/topic, log loại trùng và parse/đáp án | Chưa cung cấp | BLOCKED – chưa xác định N |
| Du – #9/#10/#12 | Parser, Verifier, sandbox; suite ca kiểm thử + log đầu ra, runtime/timeout | Chưa cung cấp | BLOCKED – chưa xác nhận test thực |
| Hằng và Diệu – #18/#19/#20 | Dự đoán gốc, 5 cấu hình, phiên bản model, điều kiện eval giống nhau, frozen test/hash, report lỗi | Chưa cung cấp | BLOCKED – chưa có KPI |
| Ý – #21 | Manifest, seed, log URI, lệnh tái lập và xác nhận phương án nghiệm thu | Chưa cung cấp | BLOCKED – chờ quyết định PM |

**Điểm kiểm soát trước khi bàn giao:** (1) owner cung cấp link + ghi ngày nhận; (2) xác minh phiên bản và hash; (3) chạy audit trên bundle thật, lưu exit code và báo cáo; (4) reviewer Du cùng QA kiểm tra log gốc và mẫu lỗi; (5) PM xác nhận gate nào đạt/chưa đạt và có cho phép nghiệm thu hồ sơ quản trị rủi ro có điều kiện hay không. Nếu thiếu bất kỳ đầu vào, ghi rõ blocker, không tick hoàn thành. Duy trì #34 mở; ngày mục tiêu 11/01/2027, không thay đổi baseline NCKH. Refs #34.
