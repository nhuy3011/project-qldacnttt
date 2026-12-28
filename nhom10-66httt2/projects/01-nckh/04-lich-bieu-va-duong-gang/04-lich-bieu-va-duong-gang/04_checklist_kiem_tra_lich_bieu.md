# 04. Checklist Kiểm Tra Lịch Biểu, Đường Găng và Đồng Bộ GitHub Projects (Self-Audit)

- **Thuộc nhiệm vụ:** `TASK 04 — Lập lịch biểu, sơ đồ mạng và xác định đường găng (Schedule & Critical Path)`
- **Nhóm thực hiện:** `nhom10-66httt2` — Lớp `66HTTT2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Người phụ trách chính (File 04 & Ảnh Roadmap):** Nguyễn Thị Như Ý (`PM` — `2451160856`)
- **Phân công hoàn thiện Task 04 được đối chiếu:**
  - **File 01** (*Effort → Duration & Quan hệ phụ thuộc*): Ngô Thị Thanh Vân (`BA / Data`)
  - **File 02 — Phần CPM & PDM** (*ES, EF, LS, LF, TF, FF & Mạng PDM*): Lê Việt Du (`TEST/QA / SymPy`)
  - **File 02 — Phần Z-score & File 03 — Phần Nén tiến độ** (*Fast Tracking & Crashing*): Nguyễn Thị Diệu (`DEV / ML-RL`)
  - **File 03 — Gantt & Schedule Baseline**: Nguyễn Thị Hằng (`UI/UX / QA-Scope`)
  - **File 04 & Ảnh Roadmap GitHub Projects**: Nguyễn Thị Như Ý (`PM`)
- **Tài liệu được đối chiếu:**
  - [danhsachnhom.md](../../../../danhsachnhom.md)
  - [03_wbs_phan_ra_cong_viec.md](../../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md) & [04_raci_va_kiem_soat_pham_vi.md](../../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md)
  - [02_bang_anh_xa_wbs_issues.md](../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md) & [03_phan_cong_va_can_bang_tai.md](../../02-anh-xa-github-projects/03_phan_cong_va_can_bang_tai.md)
  - [01_co_cau_va_nang_luc_nguon_luc.md](../../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md), [02_bang_uoc_luong_pert_wbs.md](../../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md), [03_danh_gia_va_can_bang_nguon_luc.md](../../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md)
  - [01_quan_he_phu_thuoc_va_thoi_luong.md](01_quan_he_phu_thuoc_va_thoi_luong.md) · [02_mang_cong_viec_va_duong_gang_cpm.md](02_mang_cong_viec_va_duong_gang_cpm.md) · [03_bieu_do_gantt_va_toi_uu_tien_do.md](03_bieu_do_gantt_va_toi_uu_tien_do.md)

---

## Phần 1. Mục Đích và Nguyên Tắc Kiểm Tra (Self-Audit)

Checklist này dùng để **Nhóm trưởng (PM)** kiểm tra tính chính xác toán học, tính nhất quán giữa 4 tệp Task 04 với Task 01–03, và mức độ sẵn sàng nghiệm thu trên GitHub Projects trước khi nộp. Quy tắc áp dụng:

1. Chỉ đánh dấu `[x]` (`✅ Đạt`) cho tiêu chí đã có **minh chứng đầy đủ trong tệp thực tế** và khớp số liệu kiểm chứng chéo.
2. Tiêu chí nào chưa hoàn tất tại thời điểm rà soát được giữ `[ ]` (`⏳ Chờ bổ sung` / `⚠️ Cần hoàn tất`) và ghi rõ người phụ trách, hạn xử lý vào **Phần 4 — Hành động khắc phục**.
3. Không tự ý sửa đổi số liệu gốc của các thành viên trong File 01–03 khi chưa thống nhất; mọi sai lệch phát hiện phải đối chiếu ngược về `Schedule Baseline` và `02_bang_anh_xa_wbs_issues.md`.

---

## Phần 2. Kết quả rà soát S01–S12 (FINAL-01 — Đợt 05, 28/12/2026)

| Mã | Tiêu chí | Kết quả | Minh chứng | Phụ trách |
|---|---|---|---|---|
| S01 | Bao phủ WBS 21 lõi, 3 dự phòng, 7 ngoài PV | Đạt | File 01 §2, File 02 §1, File 03 §2 | Vân / PM |
| S02 | Effort→Duration đúng lịch và capacity | Đạt về kế hoạch | File 01 §1–2, Task 03: 630 h, 500 h demand | Vân / PM |
| S03 | PDM Hard/Soft/Gate, FS/SS/FF + lag/lead | Đạt | File 01 §3–4 và File 02 §2: 38 lõi + 4 có điều kiện | Vân, Du / PM |
| S04 | Sơ đồ PDM đủ 21 gói, phân biệt găng | Đạt về dữ liệu sơ đồ | File 02 §2.2, 18 TF=0, 3 có float | Du / PM |
| S05 | Tính ES/EF/LS/LF/TF/FF, T dự án | Đạt | File 02 §3: tính lại 21/21 | Du / PM |
| S06 | Đường găng và rủi ro PERT | Đạt | File 02 §4: 6/7 rủi ro cao TF=0 | Du / PM |
| S07 | Z-score tiến độ | Đạt theo mô hình minh họa | File 02 §5; sigma_D=4.8586 ngày; giả định rõ | Diệu / PM |
| S08 | Gantt 24 thanh, 5 mốc | Đạt về dữ liệu sơ đồ | File 03 §1: 18 thanh crit, ngày cuối exclusive, dự phòng riêng | Hằng / PM |
| S09 | Schedule Baseline, Gate, kiểm soát GPU | Đạt về kế hoạch | File 03 §2, §3; khả thi GPU còn phụ thuộc pilot/quota | Hằng / PM |
| S10 | Fast Tracking/Crashing, tác động và chi phí | Đạt | File 03 §3: 4 kịch bản chạy lại mạng, không tự đổi baseline | Diệu / PM |
| S11 | Đồng bộ ngày, Estimate, nhãn găng; ảnh Roadmap mới | Một phần | Project #10 Table đã đối chiếu 24/24, 18 nhãn; ảnh cập nhật và kiểm tra view Roadmap để FINAL-02 | PM |
| S12 | 5/5 đóng góp, commit cá nhân/kỷ luật Git | Một phần | Có lịch sử 5/5; định dạng commit cũ của Diệu là docs(task04), PM commit cũ tên tác giả chưa liên kết account; xác minh main/PR khi chốt | Cả nhóm / PM |

**Kết luận:** 10/12 tiêu chí đạt về hồ sơ và phép tính (S02/S09 là kế hoạch, S04/S08 là dữ liệu sơ đồ, S07 là mô hình giả định), 2/12 một phần. Chưa nghiệm thu toàn bộ BTL, chưa có xác nhận GVHD hay minh chứng thực nghiệm mới. Các vấn đề pilot GPU/ảnh/commit/PR còn theo dõi.

## Phần 3. Minh chứng kiểm tra chi tiết

### A. Phạm vi, thời lượng, PDM

- [x] S01: 21 lõi 390 h + 110 h ẩn/SPOF = 500 h demand; 35 h dự phòng có điều kiện, 7 ngoài PV không có lịch. 75 h contingency effort riêng; không cộng vào 24 Issue.
- [x] S02: 24/24 Duration = (Target−Start)+1; 630 h khả dụng, Focus Factor=0,75. Duration là cửa sổ lịch có chờ/GPU/LOE, không bằng tổng effort chia công suất cả nhóm. Không khẳng định đã có GPU thực tế.
- [x] S03: 38 liên kết lõi, 4 điều kiện; tất cả ràng buộc lịch thỏa. Bổ sung #5→#13 SS+6; #2→#5/#9/#13 FS+0; #1→#21 FS+0; cổng #4, lag/lead và FF thống nhất File 01/02. Native Depends on trong Issue không cùng nghĩa với toàn bộ mạng bổ sung; không tự thiết lập chặn FS cho các cạnh SS/FF.

### B. CPM, đường găng, Z-score

- [x] S04: File 02 §2.2 có 21 nút, 38 cạnh, tô đỏ 18 gói TF=0. Chỉ số nửa mở Day 0=01/12/2026, Day 82=hết 20/02/2027.
- [x] S05: Forward/backward pass không chu trình, 21/21 gói; #7 TF=FF=1; #13 ES19 EF27 LS30 LF38 TF11 FF0; #18 ES27 EF44 LS38 LF55 TF11 FF11. Lịch #18 dùng 11 ngày float; #13/#18 không còn dư địa theo cổng. Không có float âm.
- [x] S06: 18 TF=0 gồm #1, #2, #3, #4, #5, #6, #9, #10, #11, #12, #14, #15, #16, #19, #20, #21, #23, #24; 6/7 gói PERT rủi ro cao nằm trong tập này, #7 cận găng. #21 là LOE/Hammock; phân biệt nhánh kỹ thuật và nhánh cổng/tài liệu.
- [x] S07: Phần 5 File 02 tính theo 8 thành phần duration có trọng số SS/FF; variance=23.6058 ngày², sigma=4.8586 ngày. Z82=0 (50%), Z84=0.4116 (65.97%) cho **nhánh giả định cố định**, không phải xác suất cả mạng hay Z effort Task 03. Cần số đo duration/GPU để mô phỏng đầy đủ.

### C. Gantt, Schedule Baseline và nén tiến độ

- [x] S08: 21 lõi + 3 dự phòng, 5 mốc, ngày kết thúc thanh exclusive; 18 crit; #21 Todo không đánh active. Giữ lịch gốc.
- [x] S09: M0 13/12/2026, M1 27/12/2026, M2 24/01/2027, M3 14/02/2027, bảo vệ NCKH 20/02/2027. BTL CSE392 bảo vệ 15/01/2027, M_FINAL hạn 14/01/2027; tách hai lịch. Khi trễ dự báo bất kỳ cạnh chặt/gate, báo PM ngay. Không tự kích hoạt dự phòng.
- [x] S10: Fast Tracking, Crashing, kết hợp giữ EF dự án 82; #20 có thể kết thúc sớm 2/5/7 ngày trong các kịch bản. Nhánh LOE/README vẫn chặn kết thúc. Chi phí crashing giả định 2.190.000 đ (Task 03: 21 h quy đổi 1.590.000 đ + 600.000 đ tiền mặt cho 20 GPU-hours thay thế trong 120 GPU-hours); BTL 21 h × 200.000 đ = 4.200.000 đ, không cộng 600.000 đ hai lần. Chỉ thực hiện khi CR/capacity/pilot được xác nhận.

### D. GitHub Projects, đóng góp thành viên

- [ ] S11: Đối chiếu trực tiếp [Table Project #10](https://github.com/users/nhuy3011/projects/10/views/2) ngày 28/12/2026: 24/24 dòng Start/Target Date, Estimate khớp Task 02 (425 h = 390 +35); 4 Done, 17 Todo, 3 Backlog theo trường Status. Gắn bổ sung nhãn critical-path cho [#24](https://github.com/nhuy3011/project-qldacnttt/issues/24), xác minh đã hiển thị; đủ 18 nhãn găng kỹ thuật, không gắn #7/#13/#18 hoặc reserve. FINAL-01 #26 vẫn In Progress. Chưa thay ảnh Roadmap/Board/Table trong kho, việc chụp minh chứng hiện hành tiếp tục ở FINAL-02.
- [ ] S12: Lịch sử nhánh thực tế cho thấy cả 5 thành viên có đóng góp Task 04; không dùng commit PM để giả làm commit của thành viên khác.

| Thành viên | Phần việc | Commit thực tế |
|---|---|---|
| Ý (PM) | Khung/checklist | [294348d](https://github.com/nhuy3011/project-qldacnttt/commit/294348d), [0bc7f8e](https://github.com/nhuy3011/project-qldacnttt/commit/0bc7f8e) (ghi tên tác giả; đợt FINAL-01 có account nhuy3011 xác nhận) |
| Vân | Duration/PDM | [b530768](https://github.com/nhuy3011/project-qldacnttt/commit/b530768) (Thanhvan1109206) |
| Du | CPM/PDM | [4682b4e](https://github.com/nhuy3011/project-qldacnttt/commit/4682b4e) (levietdu2006-bit) |
| Hằng | Gantt/Baseline | [e5af007](https://github.com/nhuy3011/project-qldacnttt/commit/e5af007) (nguyennhang416) |
| Diệu | Z-score và nén lịch | [40aa184](https://github.com/nhuy3011/project-qldacnttt/commit/40aa184) (dieung100206, 24/12/2026, docs(task04); không phải chưa có commit) |

## Phần 4. Nhật ký sửa lỗi FINAL-01 – Đợt 05

Tham chiếu [Issue #26](https://github.com/nhuy3011/project-qldacnttt/issues/26); các kết quả là tự rà soát, không gán cho GVHD khi chưa có ý kiến chính thức.

| Phát hiện | Khắc phục | Minh chứng |
|---|---|---|
| Ma trận PDM bất nhất File 01/02, sai link tương đối và nhầm tải ẩn | Đồng bộ 38 lõi +4 điều kiện, sửa link ../../ và Demand | [93b6921](https://github.com/nhuy3011/project-qldacnttt/commit/93b6921) |
| TF/FF #13 sai; bỏ sót quan hệ và Z-score trộn giờ công/ngày | Tính mạng, phân biệt gate, Z-score nhánh theo ngày | [452d821](https://github.com/nhuy3011/project-qldacnttt/commit/452d821) |
| Gantt thiếu nhãn găng, #21 active sai; phóng đại rút ngắn lịch | 18 crit, 5 gate, kiểm chứng lại kịch bản nén | [1dab5a9](https://github.com/nhuy3011/project-qldacnttt/commit/1dab5a9) |
| #24 thiếu critical-path | Thêm label, xác minh trên Project #10 | [Issue #24](https://github.com/nhuy3011/project-qldacnttt/issues/24) |
| Checklist cũ ghi S07/S10 và Diệu chưa có commit | Cập nhật tiêu chí và SHA theo lịch sử thật | File này; [40aa184](https://github.com/nhuy3011/project-qldacnttt/commit/40aa184) |

## Phần 5. Hành động còn mở

- [ ] PM/FINAL-02: chụp ảnh Table/Board/Roadmap sau cập nhật, lưu đúng hồ sơ; kiểm tra cột ngày, nhóm Milestone và native dependencies nếu cần (PDM lead/lag vẫn lưu tài liệu).
- [ ] PM/FINAL-01: tổng hợp 3 baseline và nhật ký sửa lỗi, liên kết SHA, phân biệt góp ý GVHD với tự rà soát; kiểm tra yêu cầu định dạng và cấu trúc đường dẫn, kỷ luật nhánh/PR. Hiện 4 file ở thư mục lồng hai tầng 04-lich-bieu-va-duong-gang; sửa liên kết tới đúng độ sâu, chưa di chuyển để tránh link gãy/chồng sửa nhóm.
- [ ] Nhóm: xác nhận kỹ thuật GPU/pilot, cập nhật tiến độ thực tế (không tự đánh Done), xác nhận đóng góp và nghiệm thu theo yêu cầu BTL; không lấy lịch NCKH làm ngày thi BTL.
