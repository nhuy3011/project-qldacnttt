# 01. Tổng hợp dự án và chốt đường cơ sở (Baseline)

**Đồ án cuối kỳ CSE392 — Nhóm 10, lớp 66HTTT2** | **GVHD:** Đỗ Oanh Cường  
**Phiên bản:** v1.0 — 28/12/2026 — trình PM nghiệm thu, chưa phê duyệt Done.  
**Issue:** [FINAL-01 #26](https://github.com/nhuy3011/project-qldacnttt/issues/26) | [GitHub Project #10](https://github.com/users/nhuy3011/projects/10) | Nhánh nhom10-66httt2.  
**Căn cứ:** PROJECT_CUOI_KY_QLDACNTT_CSE392_v2.pdf, trang 3–4 (Tệp 01/02), trang 8 (F01), trang 9 (quy tắc commit); hồ sơ Task 01–04 sau [365f919](https://github.com/nhuy3011/project-qldacnttt/commit/365f9196b89e6580f8facdd79e99e77c7865dfb7). Các chỉ tiêu dưới đây là **kế hoạch**, không phải số liệu thực nghiệm đã đạt.

## 1. Project Charter rút gọn (1 trang)

**Tên đề tài:** Nâng cao năng lực lập luận toán Giải tích của mô hình ngôn ngữ lớn thông qua học tăng cường và tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*).

**Bài toán:** LLM sinh token có thể mắc lỗi lập luận và tính toán trong Giải tích một biến. Nhóm nghiên cứu kết hợp LLM 3B–7B, RLVR (GRPO/PPO) và SymPy làm bộ kiểm chứng/công cụ tính toán với SFT LoRA/QLoRA; đánh giá có đối chứng và tái lập. Dữ liệu tiếng Anh/LaTeX gồm giới hạn–liên tục, đạo hàm, tích phân, chuỗi cơ bản/ODE cấp 1 đơn giản.

**Ba mục tiêu SMART** (gộp OBJ-01–04, giữ ngưỡng gốc):

| Mục tiêu | Kết quả đo lường / hạn |
|---|---|
| G1 — Dữ liệu và cầu nối ký hiệu (OBJ-01/02, D1/D2) | M1 27/12/2026: dữ liệu chuẩn hóa 2.000–5.000+ mẫu, mục tiêu generator ≥3.000 mẫu sạch không trùng test; parse toàn tập >95%, test 100%, không leakage; Verifier/Sandbox qua unit test, timeout 2–5 giây, giới hạn bộ nhớ, chặn truy cập OS. #7 nghiệm thu phần lõi tại M1, 8h hoàn thiện mở rộng đến 03/01/2027 theo Task 02–04. |
| G2 — Huấn luyện (OBJ-03, D3) | Baseline Zero-shot/CoT #13 tại M1; đến M2 24/01/2027 SFT tuân thủ tool-use >90%, reward ổn định, RLVR hội tụ không OOM, đủ checkpoint/adapter/log, cải thiện so với Baseline; kiểm chứng KPI ở G3. |
| G3 — Đánh giá và tái lập (OBJ-04, D4–D6) | M3 14/02/2027: đánh giá một lệnh xuất JSON/CSV, 5 cấu hình Ablation Study, mục tiêu Pass@1 tăng +10% đến +15% so với Baseline theo Charter, phân tích lỗi, đủ config/seed/log/README, số liệu D4/D5/D6 đồng nhất 100%; bảo vệ NCKH 20/02/2027. |

| Thành viên | Vai trò | Trách nhiệm chính |
|---|---|---|
| Nguyễn Thị Như Ý (@nhuy3011) | PM | A khởi tạo, D5/D6; A/R WBS 6.1, 7.1; chủ trì 7.2 |
| Ngô Thị Thanh Vân (@Thanhvan1109206) | BA/Data | D1, dữ liệu/generator |
| Lê Việt Du (@levietdu2006-bit) | Tester/QA, SymPy | D2, parser/verifier/sandbox và kiểm thử |
| Nguyễn Thị Diệu (@dieung100206) | Dev/ML/RL | D3, Baseline/SFT/reward/RLVR |
| Nguyễn Thị Hằng (@nguyennhang416) | QA/Scope, UI/UX | D4, đánh giá/Ablation/phân tích lỗi, kiểm soát phạm vi |

**Ràng buộc:** 12 tuần NCKH (01/12/2026–20/02/2027, 82 ngày lịch); 5 laptop Core i7, RAM 16 GB, lưu trữ 512 GB theo kiểm kê; 1–2 GPU mục tiêu 24–80 GB VRAM, phụ thuộc Lab/Cloud và pilot. Không pretrain từ đầu, không mở rộng trái CR. 630h khả dụng, 575h kế hoạch gồm dự phòng, BAC BTL 110.880.000 VNĐ. M_FINAL BTL 14/01/2027, thi 15/01/2027, chốt nội bộ chậm nhất 13/01/2027; **không phải hạn NCKH**. GVHD hướng dẫn, PM tích hợp và kiểm soát cổng nghiệm thu.

Nguồn: [Charter](../01-pham-vi-du-an/01_tong_quan_va_muc_tieu.md), [Scope](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [RACI](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md), [danh sách nhóm](../../../danhsachnhom.md).

## 2. Chốt ba baseline kế thừa Task 01–04

### 2.1. Scope Baseline — Phạm vi

**7 hạng mục cấp 2; 31 gói cấp 3 = 21 lõi + 3 dự phòng có điều kiện + 7 ngoài phạm vi.** 27 REQ và 4 gói khởi tạo; 24 Issue thực thi #1–#24 gồm 3 Backlog.

| WBS cấp 2 | Lõi (In-Scope) | Dự phòng | Out-of-Scope | Sản phẩm/Issue |
|---|---|---|---|---|
| 1 — Khởi tạo | 1.1–1.4 | — | — | Hồ sơ quản trị, #1–#4 |
| 2 — Dữ liệu | 2.1–2.3 | 2.4 | 2.5, 2.6 | D1, #5–#8 |
| 3 — SymPy | 3.1–3.4 | — | 3.5 | D2, #9–#12 |
| 4 — ML/RLVR | 4.1–4.4 | 4.6 | 4.5, 4.7 | D3, #13–#17 |
| 5 — Đánh giá | 5.1–5.3 | — | — | D4, #18–#20 |
| 6 — Tái lập | 6.1 | 6.2 | 6.3, 6.4 | D5, #21–#22 |
| 7 — Báo cáo | 7.1–7.2 | — | — | D5/D6, #23–#24 |
| **Tổng** | **21** | **3** | **7** | **24 Issue** |

- Dự phòng: 2.4/REQ-04 (#8, test song ngữ, 10h), 4.6/REQ-17 (#17, multi-turn tool RL, 13h), 6.2/REQ-23 (#22, Web demo nội bộ nhẹ, 12h). 35h chỉ kích hoạt sau M2 theo điều kiện Scope và CR duyệt; không cộng effort cơ sở. 6.2 không phải Deliverable bắt buộc.
- Loại trừ: 2.5 Giải tích đa biến/ODE nâng cao; 2.6 OCR/multimodal; 3.5 Lean 4; 4.5 PRM; 4.7 pretrain; 6.3 REST API; 6.4 SaaS. Không tạo Issue thực thi hoặc phân bổ giờ/chi phí.
- [CR-01 #25](https://github.com/nhuy3011/project-qldacnttt/issues/25) mô phỏng ứng dụng Android/iOS bị từ chối; không tăng WBS. Thay đổi phải qua CR, xét WBS/RACI/effort/CPM/BAC trước duyệt.
- RACI: một A/gói, R gói thực thi theo assignee; #21/#23 PM A/R, #24 PM chủ trì và 4 đồng assignees; 7 gói ngoài phạm vi không có R triển khai. Snapshot Task 02 ngày 28/12: 4 Done, 17 Todo, 3 Backlog; đối chiếu metadata 24/24, không coi trạng thái là chứng nhận sản phẩm kỹ thuật.

Nguồn: [Scope](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [WBS/Dictionary](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [RACI/CR](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md), [ánh xạ Issues](../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md), [cấu hình Project](../02-anh-xa-github-projects/01_cau_hinh_github_project.md).

### 2.2. Resource Baseline — Nguồn lực sau cân bằng

Đơn vị person-hour. PERT E = (O + 4M + P)/6; phương sai = ((P−O)/6)². Cộng phương sai theo giả định độc lập, không cộng trực tiếp σ.

| Thành phần | Giờ công |
|---|---:|
| 21 gói WBS lõi | 390 |
| 4 nhóm công việc ẩn | 97 |
| Backup SPOF K4/K5 | 13 |
| **E cơ sở** | **500** |
| Dự phòng công suất 15% × 500 | 75 |
| **Nhu cầu kế hoạch** | **575** |
| Gross × Focus Factor (840 × 0,75) | **630** |
| **Công suất còn lại** | **55** |

Danh mục Estimate 24 Issue = 390 + 35 = **425h**. 35h gói có điều kiện không cộng trùng 75h dự phòng. Tổng E cơ sở 500h; phương sai 131,78h², σ ≈ 11,48h. Z effort (630−500)/11,48 ≈ 11,32 chỉ minh họa theo giả định chuẩn/độc lập, không phải xác suất hoàn thành lịch.

| Thành viên | E sau cân bằng (h) | Capacity (h) | Utilization |
|---|---:|---:|---:|
| Ý | 95 | 120 | 79,17% |
| Vân | 94 | 114 | 82,46% |
| Du | 100,5 | 123 | 81,71% |
| Diệu | 106,5 | 135 | 78,89% |
| Hằng | 104 | 138 | 75,36% |
| **Tổng** | **500** | **630** | **79,37%** |
| Kể cả dự phòng | **575** | **630** | **91,27%** |

Chênh giờ max/min (106,5−94)/94 = 13,30% ≤ 20%; Utilization chênh 7,10 điểm %. Theo giai đoạn: 207,5/234 = 88,68%; 146/198 = 73,74%; 146,5/198 = 73,99%. Vân GĐ1 47/48h = 97,9% chỉ còn 1h, phải theo dõi cục bộ; không lấy đệm toàn nhóm đảm bảo cho từng người. GPU kế hoạch 120 GPU-giờ, tối đa 20h thuê bù nếu thiếu Lab (không cộng thành 140h); VRAM/quota/pilot chưa xác minh.

Nguồn: [Năng lực](../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md), [PERT](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md), [cân bằng](../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md), [RBS](../03-uoc-luong-nguon-luc/06_co_cau_phan_ra_nguon_luc_rbs.md).

### 2.3. Schedule Baseline — PDM/CPM/Gantt

D_CP = **82 ngày lịch**, từ **01/12/2026 đến hết 20/02/2027**. Day 0 là bắt đầu 01/12, EF nửa mở ngày 82 là hết 20/02. 21 gói lõi + 3 dự phòng, 38 quan hệ PDM lõi + 4 có điều kiện; FS/SS/FF và lag/lead tính theo trọng số cạnh.

| Cổng | Hạn NCKH | Nghiệm thu kế hoạch |
|---|---|---|
| M0 | 13/12/2026 | #1–#4, Charter/Scope/WBS/RACI |
| M1 | 27/12/2026 | D1/D2 lõi + Baseline #13; #7 hoàn thiện mở rộng 03/01 |
| M2 | 24/01/2027 | D3 lõi, xét CR dự phòng |
| M3 / Code Freeze | 14/02/2027 | D4, D5/D6 bản chính, khóa cấu hình/mã |
| Bảo vệ NCKH | 20/02/2027 | D5/D6 hoàn thiện, bàn giao |

**Chuỗi kỹ thuật chính:** 1.1 —SS+0→ 1.2 —FS+0→ 1.3 —FS+7→ 1.4 —FS+0→ 2.1 —SS+2→ 2.2 —FS−2→ 4.2 —FS+0→ 4.4 —FS−6→ 5.2 —FS−4→ 5.3 —FF+6→ 7.2.

- Theo trọng số PDM: D2+D3+D4+D6+D14+D16+D19+D20+(7+2−2−6−4+6) = 79+3 = 82 ngày, D_i là duration Issue #i, không phải mã Deliverable.
- 18 gói TF=0 kỹ thuật (#1–#6, #9–#12, #14–#16, #19–#21, #23–#24); quản lý các nhánh SymPy, Reward và LOE #21→#23→#24. #7 TF=FF=1 ngày; #13 TF=11, FF=0; #18 TF=11, FF=11. Áp cổng/mốc cam kết: 20 gói lõi còn float theo lịch bằng 0, #7 còn 1 ngày. #21 là LOE/Hammock, không coi 63 ngày là tác vụ nối tiếp.
- σ_D=4,8586 ngày, phương sai 23,6058 ngày²; xấp xỉ σ duration từ độ phân tán effort × D/E theo nhánh cố định và giả định độc lập. Z=(T−82)/4,8586. Hạn 82 ngày: Z=0, xác suất minh họa 50,00%; trần 84 ngày (22/02/2027): Z=0,4116, 65,97%. 84 ngày không phải hạn duyệt. Chưa đo PERT duration thực tế, nhiều nhánh có thể chi phối; không bảo đảm xác suất thực.
- Gantt đối chiếu PDM/CPM/Issues; không cộng giờ PERT thành Duration. Fast-tracking/crashing cục bộ không tự động làm EF82 giảm; chạy lại mạng, kiểm tra nhánh song song trước CR.

**Lịch BTL riêng:** [M_FINAL](https://github.com/nhuy3011/project-qldacnttt/milestone/6) Due Date 14/01/2027; thi 15/01/2027; khóa nội bộ 13/01/2027 trước khi có giờ thi cụ thể để đáp ứng khóa trước giờ bảo vệ ≥24h. Không thay đổi baseline NCKH vì BTL.

Nguồn: [PDM](../04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/01_quan_he_phu_thuoc_va_thoi_luong.md), [CPM/Z](../04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/02_mang_cong_viec_va_duong_gang_cpm.md), [Gantt](../04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/03_bieu_do_gantt_va_toi_uu_tien_do.md), [checklist](../04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/04_checklist_kiem_tra_lich_bieu.md).

### 2.4. Đối chiếu BAC — Tệp 02 (không thay thế ba baseline)

Đề BTL trang 4: tổng PERT E × đơn giá Junior/Fresher IT VN 150.000–250.000 VNĐ/h + hạ tầng/Cloud + dự phòng 10%. Tệp 02 chọn 200.000 VNĐ/h; giữ 500h và 82 ngày.

| Khoản | Công thức | VNĐ |
|---|---|---:|
| Nhân công quy đổi | 500 × 200.000 | 100.000.000 |
| GPU/Cloud và hạ tầng | 600.000 + 200.000 | 800.000 |
| Cơ sở | Tổng trên | 100.800.000 |
| Dự phòng chi phí | 10% × 100.800.000 | 10.080.000 |
| **BAC BTL** | 100.800.000 + 10.080.000 | **110.880.000** |

Tiền mặt kế hoạch tối đa 880.000 VNĐ (hạ tầng + dự phòng 10%), không phải thực chi. Dự toán lịch sử Task 03 là 44.643.000 VNĐ (đơn giá theo vai trò, dự phòng 15%, tiền mặt tối đa 920.000 VNĐ); không dùng thay BAC BTL, không cộng lại 75h nhân lực hay 35h có điều kiện. PV kế hoạch Tệp 02 theo 5 mốc = 9.130.000 + 36.586.000 + 32.516.000 + 26.598.000 + 6.050.000 = **110.880.000 VNĐ**. EVM là mô phỏng, không phải thực chi/tiến độ thực tế. HSMT/EVM/slide dùng BAC này, nếu thay đổi phải qua CR.

Nguồn: [Dự toán Task 03](../03-uoc-luong-nguon-luc/05_du_toan_chi_phi_va_ha_tang.md), [Tệp 02: Cost/EVM/Risk](02_chi_phi_evm_va_rui_ro.md) (#29, không nghiệm thu thay người phụ trách).

## 3. Nhật ký rà soát và sửa lỗi Task 01–04

**Nguồn phát hiện:** tự rà soát nội bộ FINAL-01 (#26) ngày 28/12/2026, hồ sơ và commit thật; chưa có biên bản/nhận xét GVHD cụ thể trong nguồn đã kiểm tra. Không quy các lỗi dưới đây cho GVHD. PM bổ sung phản hồi thực tế (ngày, nguồn, yêu cầu, commit xử lý) trước Done.

| Mã / Task | Tồn đọng | Xử lý đã thực hiện / kiểm tra sau sửa | Commit |
|---|---|---|---|
| L01 / 01 | Charter trùng nội dung, lệch link/vai trò | Bỏ đoạn lặp, sửa liên kết, đối chiếu OBJ/D1–D6/RACI | [8145793](https://github.com/nhuy3011/project-qldacnttt/commit/81457933f95e2f39a4f19ec301b62b1aa028de82), [a660ef5](https://github.com/nhuy3011/project-qldacnttt/commit/a660ef594867617a2f6c5e775ff48a8cc19c3b4f), [ba51761](https://github.com/nhuy3011/project-qldacnttt/commit/ba51761863dfddb417a1b61da740269d5a569e4f) |
| L02 / 01 | Phạm vi dự phòng, Dictionary, cổng M1 chưa rõ | Chốt 21/3/7, điều kiện #7 và 3 gói dự phòng | [55fff01](https://github.com/nhuy3011/project-qldacnttt/commit/55fff0140e0bd062db73f3f298065d370b11c6b4), [98951c2](https://github.com/nhuy3011/project-qldacnttt/commit/98951c271d9629f59ee471a194dc08a2fb54bdb6) |
| L03 / 01 | A/R lệch assignee, CR-01 thiếu kết luận | Đối chiếu từng A/R, #21/#23 PM, #24 cả nhóm; CR từ chối | [394e726](https://github.com/nhuy3011/project-qldacnttt/commit/394e7264e4335f3e491529228eadc979645ab113), [84a5e84](https://github.com/nhuy3011/project-qldacnttt/commit/84a5e84f34e199979d76d306c768533ff0c1b1fb) |
| L04 / 02 | Thiếu Priority, lệch label/trạng thái/ngày/Estimate | Điền Priority 22 Issue thiếu, đồng bộ metadata/24 gói, reserve Backlog, snapshot | [c2b6b61](https://github.com/nhuy3011/project-qldacnttt/commit/c2b6b616e7af5c6b7baba85ab7d410c91ad42572) |
| L05 / 03 | Cấu hình, PERT và công suất chưa nhất quán | Kiểm kê 5 laptop, E=390+97+13=500, 35 có điều kiện; 575/630, điều kiện σ | [52eed33](https://github.com/nhuy3011/project-qldacnttt/commit/52eed33ed6bcb3481143f72290a22fd5cda3cd43), [2650fa2](https://github.com/nhuy3011/project-qldacnttt/commit/2650fa234db5ed096960e11716f38a6676fe156b) |
| L06 / 03 | Tải, SPOF/GPU, C12 đánh giá quá chắc | Soát theo người/giai đoạn, C12 có điều kiện, GPU quota/pilot chưa xác minh | [004bdd9](https://github.com/nhuy3011/project-qldacnttt/commit/004bdd9e5ecdd5a38d5a09108e6c58d34167d82b), [73d0136](https://github.com/nhuy3011/project-qldacnttt/commit/73d0136a56404630dd0cfc854f88ccd29411ad72) |
| L07 / 03 | RBS/dự toán khác chuẩn BAC BTL | Tách dự toán cũ/BAC, GPU thuê bù, chi trực tiếp, cập nhật checklist | [611c080](https://github.com/nhuy3011/project-qldacnttt/commit/611c0804f36bddfd35c01f86674d39236dfe4438), [ced77db](https://github.com/nhuy3011/project-qldacnttt/commit/ced77db63bc2b4dcdac2fbe8a9e7f1c1fe7a734e), [bdc58ab](https://github.com/nhuy3011/project-qldacnttt/commit/bdc58ab2660bf5c653922c95e1126d4d54a29467) |
| L08 / 04 | PDM/Duration/cổng và lag/lead lệch | Soát 38+4 cạnh, #7/#21, FS/SS/FF, quy ước ngày | [93b6921](https://github.com/nhuy3011/project-qldacnttt/commit/93b692140f459f3956cc5a9e042e193e50347334) |
| L09 / 04 | TF/FF/đường găng và Z lẫn effort/lịch | Tính lại CPM, TF/FF kỹ thuật và gate, D_CP=82, Z theo ngày | [452d821](https://github.com/nhuy3011/project-qldacnttt/commit/452d821335f185462968565c7e7757cd03c74f94) |
| L10 / 04 | Gantt/nén lịch chưa kiểm chứng, checklist thiếu nguồn | Đồng bộ Gantt, kiểm tra 4 kịch bản, EF82 không giảm khi nhánh khác chi phối; minh chứng | [1dab5a9](https://github.com/nhuy3011/project-qldacnttt/commit/1dab5a987155401e042c7eab0a9871f52c7b2278), [365f919](https://github.com/nhuy3011/project-qldacnttt/commit/365f9196b89e6580f8facdd79e99e77c7865dfb7) |

19 commit Task 01–04 được liên kết; không gồm commit Tệp 01 này hoặc commit riêng FINAL khác. Nhật ký theo [Issue #26](https://github.com/nhuy3011/project-qldacnttt/issues/26), không tạo minh chứng giả.

## 4. Kiểm tra chéo trước In Review

| Đối chiếu | Kết quả |
|---|---|
| WBS ↔ REQ ↔ RACI ↔ Issues | 31 gói, 24 Issue, 21 lõi + 3 dự phòng + 7 ngoài PV; CR bị từ chối |
| WBS ↔ PERT ↔ RBS | 390h lõi, 425h danh mục, 500h cơ sở, 575h kế hoạch ≤630h; tổng theo người/giai đoạn = 500 |
| PDM ↔ CPM ↔ Gantt | 82 ngày, 5 cổng, TF/Z đúng theo phương pháp; chưa đổi mốc |
| PERT ↔ BAC ↔ PV | (500×200.000+800.000)×1,1 = PV tổng = 110.880.000 VNĐ |
| BTL ↔ NCKH | M_FINAL 14/01/2027, thi 15/01, khóa nội bộ 13/01; NCKH 20/02/2027 |
| Nhật ký ↔ commit | 10 nhóm lỗi, 19 commit thật có liên kết |

**Điểm cần PM/GVHD xác nhận trước Done (không tự đổi baseline):**

1. Đối chiếu nhận xét GVHD thật với L01–L10, bổ sung nhật ký nếu còn. Không đánh dấu đã sửa toàn bộ lỗi GVHD khi thiếu nguồn.
2. Charter/Scope ghi Code Freeze trước hạn nộp ≥1 tuần; lịch khóa 14/02, kết thúc 20/02 (6 ngày lịch 15–20/02). Chưa có hạn nộp NCKH riêng; nếu hạn nộp là 20/02 thì chưa đủ 7 ngày. PM xác nhận hoặc duyệt CR điều chỉnh, không tự đổi mốc. Scope còn RAM 8–16 GB theo giả định cũ; Charter rút gọn dùng kiểm kê thực tế RBS 16 GB/laptop.
3. Xác nhận quota/VRAM GPU, pilot, nghiệm thu D1–D4 và minh chứng #7 phần lõi; assignee cập nhật các Issue quá hạn còn Todo theo bằng chứng, không đánh Done giả. Không coi baseline hay EVM là kết quả thực nghiệm.
4. Task 02/04 giữ đường dẫn thực tế để tránh gãy link; Priority Higt ánh xạ High, chưa đổi option chung. Chuẩn hóa cây thư mục theo mẫu đề cần cập nhật link đồng bộ. Ảnh Table/Board/Roadmap mới và kiểm tra PR/đóng góp tiếp tục FINAL-02/đợt chốt.

**Kết luận:** tổng hợp ba baseline và BAC, kiểm tra số học và liên kết; khóa v1.0 làm **bản trình In Review**. Chỉ PM sau kiểm tra các điểm mở, nhận xét GVHD và minh chứng hợp lệ mới phê duyệt Done và đóng #26. Mọi thay đổi sau bản này phải qua CR, commit liên kết Issue, cập nhật đồng bộ tài liệu liên quan.
