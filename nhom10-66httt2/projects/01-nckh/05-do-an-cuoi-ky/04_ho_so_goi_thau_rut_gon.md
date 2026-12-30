# 04. HỒ SƠ MỜI THẦU RÚT GỌN VÀ CHẤM THẦU MÔ PHỎNG

- **Dự án:** Nâng cao năng lực lập luận toán Giải tích của mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu
- **Nhóm:** nhom10-66httt2, lớp 66HTTT2
- **Học phần:** CSE392, Quản lý dự án CNTT
- **Người phụ trách:** Nguyễn Thị Diệu (@dieung100206), tiêu chí F07
- **Issue:** [#28](https://github.com/nhuy3011/project-qldacnttt/issues/28), hạn 07/01/2027
- **GVHD:** Đỗ Oanh Cường
- **Căn cứ:** [Tệp 01](01_tong_hop_du_an_va_baseline.md), [Tệp 02](02_chi_phi_evm_va_rui_ro.md), [Tệp 03](03_chat_luong_va_truyen_thong.md)



## Mục lục

1. Thông tin gói thầu
2. Tiêu chuẩn năng lực và kinh nghiệm
3. Yêu cầu kỹ thuật (TOR)
4. Điều khoản hợp đồng và bảo đảm
5. Chấm thầu mô phỏng
6. Kết luận
7. Biểu mẫu dự thầu

## Thuật ngữ

| Viết tắt | Ý nghĩa |
|---|---|
| HSMT / HSDT | Hồ sơ mời thầu / Hồ sơ dự thầu |
| TOR | Yêu cầu kỹ thuật, phạm vi công việc |
| BAC | Tổng ngân sách khi hoàn thành |
| WBS | Cấu trúc phân rã công việc |
| SLA | Cam kết mức độ dịch vụ |
| LLM | Mô hình ngôn ngữ lớn |
| RL | Học tăng cường |

## 1. Thông tin gói thầu

| Nội dung | Thông tin |
|---|---|
| Tên gói thầu | Cung cấp dịch vụ xây dựng và đánh giá hệ thống nâng cao năng lực lập luận Giải tích cho mô hình ngôn ngữ lớn |
| Chủ đầu tư (mô phỏng) | Nhóm dự án nhom10-66httt2, đại diện là PM Nguyễn Thị Như Ý |
| Giá gói thầu | **110.880.000 VNĐ**, bằng BAC ở mục 1.3 tệp 02 |
| Thời gian thực hiện | 82 ngày lịch, từ 01/12/2026 đến hết 20/02/2027 (Schedule Baseline) |
| Hình thức lựa chọn nhà thầu | Đấu thầu rộng rãi trong nước |
| Phương thức | Một giai đoạn, hai túi hồ sơ |
| Phương pháp đánh giá | Kết hợp kỹ thuật (30%) và giá (70%) |
| Loại hợp đồng | Trọn gói |

**Giải thích lựa chọn**

- Đấu thầu rộng rãi giúp nhiều nhà thầu cùng cạnh tranh.
- Gói thầu công nghệ thông tin cần xét cả chất lượng và giá. Hai túi hồ sơ giúp chấm kỹ thuật trước khi mở giá.
- Hợp đồng trọn gói phù hợp vì phạm vi đã được xác định theo WBS.
**Cơ cấu giá gói thầu (theo tệp 02)**

| Khoản mục | Giá trị (VNĐ) |
|---|---|
| Nhân công: 500 giờ × 200.000 | 100.000.000 |
| Cloud GPU dự phòng: 20 GPU-hours × 30.000 | 600.000 |
| In ấn, tài liệu | 200.000 |
| Dự phòng 10% | 10.080.000 |
| **Tổng** | **110.880.000** |

- Căn cứ: Luật Đấu thầu số 22/2023/QH15, được sửa đổi bởi Luật số 57/2024/QH15 và 90/2025/QH15; Nghị định 214/2025/NĐ-CP.

### 1.1. Bối cảnh và sự cần thiết

Mô hình ngôn ngữ lớn có thể mắc lỗi lập luận và tính toán trong Giải tích một biến. Gói thầu kết hợp LLM 3B–7B, học tăng cường RLVR (GRPO/PPO) và SymPy làm công cụ tính toán, kiểm chứng, cùng SFT bằng LoRA/QLoRA.

### 1.2. Mục tiêu gói thầu

| Mục tiêu | Kết quả cần đạt | Hạn |
|---|---|---|
| G1: Dữ liệu và cầu nối ký hiệu | 2.000–5.000+ mẫu chuẩn hóa, từ 3.000 mẫu sinh bằng SymPy, không trùng chéo; Verifier và Sandbox qua unit test | M1, 27/12/2026 |
| G2: Huấn luyện | SFT tuân thủ gọi công cụ trên 90%; RLVR hội tụ, không OOM; đủ checkpoint, log | M2, 24/01/2027 |
| G3: Đánh giá và tái lập | 5 cấu hình Ablation; Pass@1 tăng 10–15% so với Baseline; đủ config, seed, log, README | M3, 14/02/2027 |

### 1.3. Chỉ dẫn nhà thầu

| Nội dung | Quy định |
|---|---|
| Thời gian chuẩn bị hồ sơ dự thầu | Tối thiểu 09 ngày kể từ ngày phát hành hồ sơ mời thầu |
| Hiệu lực hồ sơ dự thầu | 60 ngày kể từ thời điểm đóng thầu |
| Hiệu lực bảo đảm dự thầu | 90 ngày kể từ thời điểm đóng thầu |
| Đồng tiền và ngôn ngữ | VNĐ, tiếng Việt |
| Giá dự thầu | Đã gồm thuế, phí, chi phí hạ tầng và dự phòng; không vượt giá gói thầu |
| Túi hồ sơ kỹ thuật | Đơn dự thầu, tư cách, năng lực, giải pháp, kế hoạch, nhân sự, bảo đảm dự thầu |
| Túi hồ sơ tài chính | Đơn dự thầu tài chính, bảng giá chi tiết, thư giảm giá (nếu có) |

### 1.4. Trình tự đánh giá

1. Mở túi hồ sơ kỹ thuật.
2. Kiểm tra tính hợp lệ.
3. Đánh giá năng lực, kinh nghiệm theo đạt / không đạt.
4. Chấm kỹ thuật, loại hồ sơ dưới 75 điểm.
5. Mở túi hồ sơ tài chính của nhà thầu đạt kỹ thuật.
6. Tính điểm giá, điểm tổng hợp và xếp hạng.
7. Đối chiếu tài liệu, phê duyệt và công khai kết quả, ký hợp đồng.

## 2. Tiêu chuẩn năng lực và kinh nghiệm (đạt / không đạt)

| Tiêu chí | Yêu cầu tối thiểu (đề xuất) |
|---|---|
| Tư cách hợp lệ | Có đăng ký hoạt động hợp pháp, không bị cấm tham gia đấu thầu |
| Doanh thu | Bình quân 3 năm gần nhất từ 170.000.000 VNĐ/năm (khoảng 1,5 lần giá gói thầu) |
| Hợp đồng tương tự | Ít nhất 01 hợp đồng AI/phần mềm đã hoàn thành, giá trị từ 55.440.000 VNĐ (50% giá gói thầu) |
| PM | 01 người, tốt nghiệp đại học ngành CNTT, từ 3 năm kinh nghiệm |
| Tech Lead | 01 người, từ 3 năm kinh nghiệm AI/học máy |
| QA | 01 người, từ 2 năm kinh nghiệm kiểm thử phần mềm |

**Tài liệu chứng minh:** giấy đăng ký doanh nghiệp; báo cáo tài chính 3 năm; hợp đồng tương tự kèm biên bản nghiệm thu; lý lịch, bằng cấp và cam kết tham gia của nhân sự.

| Nhân sự | Trách nhiệm chính |
|---|---|
| PM | Lập kế hoạch, quản lý tiến độ, chi phí, rủi ro, báo cáo chủ đầu tư |
| Tech Lead | Thiết kế giải pháp, quy trình huấn luyện, mô-đun kiểm chứng |
| QA | Lập ca kiểm thử, kiểm soát chất lượng dữ liệu và kết quả, lập biên bản nghiệm thu |

### 2.1. Kiểm tra tính hợp lệ

| Nội dung kiểm tra | NT-A | NT-B | NT-C |
|---|---|---|---|
| Đơn dự thầu ký hợp lệ | Đạt | Đạt | Đạt |
| Hiệu lực HSDT từ 60 ngày | Đạt | Đạt | Đạt |
| Bảo đảm dự thầu đúng giá trị, thời hạn | Đạt | Đạt | Đạt |
| Hồ sơ tách đúng hai túi | Đạt | Đạt | Đạt |
| Không đứng tên trong hai HSDT | Đạt | Đạt | Đạt |
| **Kết luận** | **Hợp lệ** | **Hợp lệ** | **Hợp lệ** |

### 2.2. Đánh giá năng lực (số liệu giả định)

| Tiêu chí | NT-A | NT-B | NT-C |
|---|---|---|---|
| Doanh thu bình quân (triệu VNĐ) | 450 | 320 | 180 |
| Số hợp đồng tương tự | 3 | 2 | 1 |
| Kinh nghiệm PM (năm) | 6 | 4 | 3 |
| Kinh nghiệm Tech Lead (năm) | 5 | 4 | 3 |
| Kinh nghiệm QA (năm) | 4 | 3 | 2 |
| **Kết luận** | **Đạt** | **Đạt** | **Đạt** |

## 3. Yêu cầu kỹ thuật (TOR)

### 3.1. Phạm vi công việc theo WBS

Phạm vi trong giá gói thầu gồm **21 gói công việc lõi**.

| WBS | Phân hệ | Gói lõi | Sản phẩm bàn giao |
|---|---|---|---|
| 1 | Khởi tạo, quản trị | 1.1–1.4 | Charter, Scope, WBS, RACI |
| 2 | Dữ liệu Giải tích | 2.1–2.3 | D1: bộ dữ liệu, bộ sinh dữ liệu |
| 3 | Cầu nối SymPy | 3.1–3.4 | D2: Parser, Verifier, Tool-use, Sandbox |
| 4 | Huấn luyện | 4.1–4.4 | D3: Baseline, SFT, Reward, RLVR |
| 5 | Đánh giá | 5.1–5.3 | D4: script đánh giá, Ablation, phân tích lỗi |
| 6 | Tái lập | 6.1 | D5: cấu hình, mã nguồn tái lập được |
| 7 | Báo cáo | 7.1–7.2 | D5, D6: README, báo cáo, slide |

**Yêu cầu chi tiết và điều kiện nghiệm thu**

| Mã | Yêu cầu | Điều kiện nghiệm thu |
|---|---|---|
| YC01 | Dữ liệu tiếng Anh/LaTeX: giới hạn, liên tục, đạo hàm, tích phân, chuỗi, ODE cấp 1 đơn giản | Parse toàn tập trên 95%, tập test 100%; 0 trùng chéo train/val/test |
| YC02 | Parser và Verifier xử lý biểu thức tương đương và số học | Đạt 100% unit test đã định nghĩa |
| YC03 | Sandbox thực thi mã an toàn | Timeout 2–5 giây; giới hạn RAM; chặn OS, mạng, file |
| YC04 | Baseline, SFT, RLVR | SFT gọi đúng công cụ trên 90%; không OOM; có checkpoint và reward log |
| YC05 | Đánh giá trên cùng tập test đã khóa | 1 lệnh xuất JSON/CSV gồm Pass@1, Tool Error Rate, tỷ lệ timeout |
| YC06 | Tái lập và báo cáo | Có YAML/JSON, seed, requirements.txt, log, README; số liệu D4–D6 trùng khớp |

**Ngoài phạm vi:** Giải tích đa biến và ODE nâng cao (2.5); OCR, đa phương thức (2.6); Lean 4 (3.5); PRM (4.5); huấn luyện từ đầu (4.7); REST API (6.3); SaaS (6.4).

**Tùy chọn có điều kiện, chưa tính trong giá:** 2.4 (test song ngữ), 4.6 (multi-turn tool RL), 6.2 (web demo nội bộ). Chỉ thực hiện sau mốc M2 khi có yêu cầu thay đổi (CR) được duyệt.

**Tài nguyên tính toán:** 1–2 GPU (VRAM 24–80 GB) theo baseline, khoảng 120 GPU-hours, ưu tiên GPU Lab hoặc miễn phí; thuê bù tối đa 20 GPU-hours.

**Tiến độ theo mốc baseline**

| Mốc | Ngày | Nội dung nghiệm thu |
|---|---|---|
| M0 | 13/12/2026 | Charter, Scope, WBS, RACI |
| M1 | 27/12/2026 | D1, D2 lõi và Baseline; phần mở rộng của gói 2.3 đến 03/01/2027 |
| M2 | 24/01/2027 | D3 lõi, script đánh giá |
| M3 | 14/02/2027 | D4, D5/D6 bản chính, khóa mã nguồn |
| Bảo vệ | 20/02/2027 | D5, D6 hoàn thiện, bàn giao |

**Chế độ báo cáo**

| Báo cáo | Tần suất | Nội dung |
|---|---|---|
| Báo cáo tuần | Hằng tuần | Việc đã làm, việc tiếp theo, vướng mắc; rà soát Issue |
| Báo cáo mốc | Mỗi mốc M0–M3 | Sản phẩm, kết quả kiểm thử, rủi ro |
| Báo cáo cuối | Khi bàn giao | Kết quả tổng thể, hạn chế, đề xuất |

### 3.2. Yêu cầu chất lượng và SLA (theo tệp 03)

| Đặc tính ISO/IEC 25010 | Chỉ tiêu |
|---|---|
| Phù hợp chức năng | Đạt YC01, YC02; SFT trên 90%; Pass@1 tăng 10–15% qua 5 cấu hình Ablation |
| Hiệu năng | Timeout Sandbox 2–5 giây/lượt, không treo pipeline; không OOM trong 120 GPU-hours |
| An toàn thông tin | Chặn 100% ca thử truy cập OS, mạng, file; 0 lộ API key; không đẩy tệp trọng số lên Git |
| Tính sử dụng | 100% đáp án cuối trong `\boxed{}`; chạy lại được theo README |
| Khả năng bảo trì | Tách mô-đun; đủ config, seed, dependency, log; 100% thay đổi gắn Issue |

**Hỗ trợ xử lý sự cố**

| Mức độ | Mô tả | Thời hạn phản hồi |
|---|---|---|
| Critical | Mất dữ liệu, lỗi bảo mật, dừng pipeline | Báo ngay, xác định người xử lý trong ngày |
| High | Hỏng chức năng lõi hoặc ảnh hưởng mốc | Trong 1 ngày |
| Medium, Low | Lỗi phụ, lỗi trình bày | Tại kỳ rà soát kế tiếp |

## 4. Điều khoản hợp đồng và bảo đảm

### 4.1. Thanh toán

| Đợt | Điều kiện | Tỷ lệ | Số tiền theo giá trúng thầu (VNĐ) |
|---|---|---|---|
| 1 | Nghiệm thu mốc M1 (D1, D2, Baseline) | 30% | 30.602.880 |
| 2 | Nghiệm thu mốc M2 (D3) | 40% | 40.803.840 |
| 3 | Nghiệm thu cuối, bàn giao D4–D6 | 30% | 30.602.880 |

### 4.2. Bảo đảm, bảo hành, phạt

- **Bảo đảm dự thầu:** 1% giá gói thầu = 1.108.800 VNĐ.
- **Bảo đảm thực hiện hợp đồng:** 3% giá hợp đồng = 3.060.288 VNĐ.
- **Bảo hành:** 12 tháng kể từ ngày nghiệm thu cuối.
- **Phạt chậm tiến độ:** 0,5% giá trị phần chậm cho mỗi tuần, tối đa 8%.
- **Nghiệm thu:** theo YC01–YC06 và chỉ tiêu ở mục 3.2.

### 4.3. Quyền và trách nhiệm

| Chủ đầu tư | Nhà thầu |
|---|---|
| Cung cấp yêu cầu, người đầu mối và phản hồi đúng hạn | Thực hiện đúng phạm vi, tiến độ, chất lượng |
| Tổ chức nghiệm thu, thanh toán theo hợp đồng | Báo cáo tiến độ hằng tuần, cảnh báo rủi ro sớm |
| Được kiểm tra mã nguồn và kết quả | Bàn giao đủ sản phẩm, đào tạo sử dụng, bảo hành |

### 4.4. Điều khoản khác

- **Sở hữu trí tuệ:** sản phẩm được tạo riêng cho gói thầu thuộc chủ đầu tư; mã nguồn mở, mô hình và dữ liệu bên thứ ba tuân theo giấy phép gốc.
- **Bảo mật:** không công bố dữ liệu, tài liệu của chủ đầu tư khi chưa được đồng ý.
- **Thay đổi:** mọi thay đổi phạm vi, tiến độ, chi phí phải có yêu cầu thay đổi được hai bên phê duyệt.
- **Chấm dứt:** khi một bên vi phạm nghiêm trọng mà không khắc phục trong thời hạn thông báo, hoặc do bất khả kháng kéo dài.
- **Tranh chấp:** ưu tiên thương lượng, sau đó giải quyết tại trọng tài hoặc tòa án theo pháp luật Việt Nam.

### 4.5. Rủi ro của gói thầu (theo Risk Register, tệp 02)

| Mã | Rủi ro | P × I | Biện pháp | Bên chịu chính |
|---|---|---|---|---|
| R01 | Thiếu GPU/RAM, gián đoạn Cloud | 4 × 5 = 20 | Pilot, QLoRA, checkpoint, theo dõi GPU-hours | Nhà thầu |
| R02 | Dữ liệu lỗi, trùng, leakage | 4 × 5 = 20 | Kiểm hash, khóa split và test | Nhà thầu |
| R03 | Chậm đường găng | 4 × 5 = 20 | Rà soát tiến độ hai lần mỗi tuần | Nhà thầu, chủ đầu tư giám sát |
| R04 | Verifier chấm sai | 3 × 4 = 12 | Unit test đối chứng, kiểm thử hồi quy | Nhà thầu |
| R05 | Reward hacking, RLVR không hội tụ | 3 × 4 = 12 | Theo dõi log, khôi phục checkpoint SFT | Nhà thầu |
| R09 | Phát sinh ngoài phạm vi | 2 × 4 = 8 | Quy trình CR | Hai bên |

### 4.6. Quy trình nghiệm thu

1. Nhà thầu gửi sản phẩm và yêu cầu nghiệm thu.
2. QA chạy các ca kiểm thử theo mã yêu cầu YC01–YC06.
3. Hai bên ghi nhận lỗi theo mức Critical, High, Medium, Low.
4. Nhà thầu khắc phục và kiểm thử lại.
5. Ký biên bản khi không còn lỗi Critical hoặc High.

## 5. Chấm thầu mô phỏng

### 5.1. Hồ sơ ba nhà thầu (giả định)

- **NT-A:** đội ngũ mạnh, giải pháp và kế hoạch kiểm thử rất chi tiết, giá cao nhất.
- **NT-B:** giải pháp đầy đủ, khả thi, giá hợp lý.
- **NT-C:** giá thấp, nhưng giải pháp kiểm chứng sơ sài, thiếu kế hoạch kiểm thử rõ ràng.

Cả ba được giả định hợp lệ và đạt tiêu chuẩn ở mục 2.

### 5.2. Thang điểm kỹ thuật (đạt từ 75/100)

| Tiêu chí | Tối đa | NT-A | NT-B | NT-C |
|---|---|---|---|---|
| **1. Giải pháp kỹ thuật** | **35** | **32** | **28** | **22** |
| 1.1. Hiểu bài toán, xử lý dữ liệu | 12 | 11 | 10 | 8 |
| 1.2. Học tăng cường, kiểm chứng ký hiệu | 13 | 12 | 10 | 8 |
| 1.3. Phương pháp đánh giá | 10 | 9 | 8 | 6 |
| **2. Kế hoạch và tiến độ** | **15** | **13** | **12** | **10** |
| 2.1. Phân rã công việc | 8 | 7 | 6 | 5 |
| 2.2. Tiến độ, quản lý rủi ro | 7 | 6 | 6 | 5 |
| **3. Bảo đảm chất lượng** | **25** | **23** | **20** | **15** |
| 3.1. Kế hoạch kiểm thử | 10 | 9 | 8 | 6 |
| 3.2. Đáp ứng chỉ tiêu chất lượng | 10 | 9 | 8 | 6 |
| 3.3. Khả năng chạy lại kết quả | 5 | 5 | 4 | 3 |
| **4. Nhân sự chủ chốt** | **15** | **13** | **12** | **10** |
| 4.1. PM | 5 | 5 | 4 | 4 |
| 4.2. Tech Lead | 5 | 4 | 4 | 3 |
| 4.3. QA | 5 | 4 | 4 | 3 |
| **5. Bảo hành, hỗ trợ** | **10** | **9** | **8** | **8** |
| 5.1. Bảo hành | 5 | 5 | 4 | 4 |
| 5.2. Hỗ trợ, đào tạo | 5 | 4 | 4 | 4 |
| **Tổng** | **100** | **90** | **80** | **65** |
| **Kết quả** | | Đạt | Đạt | Không đạt |

### 5.3. Công thức

- Điểm giá: `Đ_giá = G_min / G_i × 100`
- Điểm tổng hợp: `Đ_TH = 0,30 × Đ_KT + 0,70 × Đ_giá`
- `G_min` là giá thấp nhất trong các nhà thầu **đạt kỹ thuật**.

**Bảng giá dự thầu chi tiết (giả định, VNĐ, đã gồm thuế, phí, dự phòng)**

| Hạng mục | NT-A | NT-B | NT-C |
|---|---|---|---|
| Dữ liệu (WBS 2) | 22.862.900 | 21.451.700 | 18.748.900 |
| Cầu nối SymPy, Sandbox (WBS 3) | 23.951.600 | 21.451.700 | 17.762.200 |
| Huấn luyện (WBS 4) | 29.395.200 | 27.580.800 | 24.669.700 |
| Đánh giá (WBS 5) | 17.419.400 | 16.344.200 | 14.801.800 |
| Khởi tạo, tái lập, báo cáo (WBS 1, 6, 7) | 14.153.300 | 14.301.200 | 11.841.400 |
| Hạ tầng, in ấn | 880.000 | 880.000 | 880.000 |
| **Tổng** | **108.662.400** | **102.009.600** | **88.704.000** |
| Tỷ lệ so với giá gói thầu | 98% | 92% | 80% |

**Nhận xét chấm kỹ thuật**

| Nhà thầu | Điểm mạnh | Hạn chế |
|---|---|---|
| NT-A | Phương án kiểm thử chi tiết, nhân sự nhiều kinh nghiệm | Chi phí cao |
| NT-B | Giải pháp khả thi, chi phí cân đối | Phương án chạy lại thí nghiệm kém chi tiết hơn NT-A |
| NT-C | Giá thấp | Kiểm chứng ký hiệu và kiểm thử sơ sài |

### 5.4. Bảng tổng hợp

| Nhà thầu | Giá dự thầu (VNĐ) | Điểm kỹ thuật | Điểm giá | Điểm tổng hợp | Xếp hạng |
|---|---|---|---|---|---|
| NT-A | 108.662.400 | 90 | 93,88 | 92,71 | 2 |
| NT-B | 102.009.600 | 80 | 100,00 | **94,00** | **1** |
| NT-C | 88.704.000 | 65 | Không xét | Không xét | Loại |

- NT-A: `0,30 × 90 + 0,70 × (102.009.600 / 108.662.400 × 100) = 92,71`
- NT-B: `0,30 × 80 + 0,70 × 100 = 94,00`

## 6. Kết luận

Đề nghị lựa chọn **NT-B** với giá **102.009.600 VNĐ**.

- NT-B đạt yêu cầu kỹ thuật (80/100) và có điểm tổng hợp cao nhất (94,00).
- Giá của NT-B thấp hơn giá gói thầu 8.870.400 VNĐ (8%).
- NT-A có điểm kỹ thuật cao hơn nhưng giá cao hơn 6.652.800 VNĐ, nên điểm tổng hợp thấp hơn 1,29 điểm.
- NT-C chào giá thấp nhất nhưng không đạt ngưỡng kỹ thuật nên bị loại, giá không được tính vào `G_min`.

### 6.1. Phân tích độ nhạy

- Nếu giá NT-B giữ nguyên, NT-A chỉ vượt NT-B khi giá của NT-A thấp hơn khoảng 106.577.000 VNĐ.
- Nếu tính nhầm giá NT-C vào `G_min`, điểm của NT-A là 84,14 và NT-B là 84,87. Thứ hạng không đổi nhưng sai quy định của đề bài.

## 7. Biểu mẫu dự thầu

### 7.1. Mẫu đơn dự thầu (túi kỹ thuật)

> Kính gửi: Nhóm dự án nhom10-66httt2
>
> Sau khi nghiên cứu hồ sơ mời thầu, chúng tôi là 〔tên nhà thầu〕 cam kết thực hiện gói thầu theo đúng yêu cầu kỹ thuật trong thời gian 82 ngày lịch. Hồ sơ dự thầu có hiệu lực 60 ngày kể từ thời điểm đóng thầu.
>
> Đại diện hợp pháp: 〔họ tên, chức vụ, chữ ký〕

### 7.2. Mẫu bảng giá (túi tài chính)

| STT | Hạng mục | Đơn vị | Khối lượng | Đơn giá | Thành tiền |
|---|---|---|---|---|---|
| 1 | Dữ liệu | Gói | 1 | | |
| 2 | Mô-đun kiểm chứng | Gói | 1 | | |
| 3 | Huấn luyện mô hình | Gói | 1 | | |
| 4 | Đánh giá, phân tích lỗi | Gói | 1 | | |
| 5 | Tài liệu, đào tạo | Gói | 1 | | |
| 6 | Hạ tầng | Gói | 1 | | |
| | **Tổng giá dự thầu (đã gồm thuế, phí)** | | | | |

### 7.3. Mẫu kê khai nhân sự

| Họ tên | Vị trí | Bằng cấp | Số năm kinh nghiệm | Dự án tương tự |
|---|---|---|---|---|
| | PM | | | |
| | Tech Lead | | | |
| | QA | | | |

### 7.4. Mẫu biên bản nghiệm thu

| Mã yêu cầu | Kết quả (Đạt / Không đạt) | Minh chứng | Ghi chú |
|---|---|---|---|
| YC01 | | | |
| YC02 | | | |
| YC03 | | | |
| YC04 | | | |
| YC05 | | | |
| YC06 | | | |