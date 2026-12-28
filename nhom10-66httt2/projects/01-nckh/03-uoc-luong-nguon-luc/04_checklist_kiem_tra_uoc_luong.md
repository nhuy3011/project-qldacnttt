# 04. Checklist Kiểm Tra Ước Lượng Nguồn Lực (Self-Audit 15 Tiêu Chí)

- **Thuộc nhiệm vụ:** `TASK 03 — Ước lượng nguồn lực và Đánh giá nguồn lực dự án NCKH`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Người chủ trì rà soát:** Nguyễn Thị Như Ý (`PM`) — phối hợp Nguyễn Thị Hằng (`QA/Scope`)
- **Tài liệu được đối chiếu:**
  - `danhsachnhom.md` (Thành viên, mã sinh viên, vai trò)
  - `../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md` (In-Scope / Out-of-Scope, `D1`–`D6`, ràng buộc 1–2 GPU)
  - `../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` (WBS 3 cấp — 24 gói thực thi, 7 gói [NGOÀI PV])
  - `../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI, quy trình CR)
  - `../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md` & `../02-anh-xa-github-projects/03_phan_cong_va_can_bang_tai.md` (Nhiệm vụ `T-01`–`T-24`, `Estimate`, `Start/Target Date`, Milestones)
  - Tệp `01` của Task 03 — Cơ cấu nguồn lực (RBS), Ma trận kỹ năng & Quỹ thời gian khả dụng
  - `02_bang_uoc_luong_pert_wbs.md` · `03_danh_gia_va_can_bang_nguon_luc.md` · `05_du_toan_chi_phi_va_ha_tang.md`

---

## Phần 1. Mục Đích và Cách Sử Dụng

Checklist này dùng để nhóm **tự kiểm tra (Self-Audit)** toàn bộ kết quả ước lượng nguồn lực của Task 03 trước khi nộp. Quy tắc áp dụng:

1. Mỗi tiêu chí chỉ được đánh dấu `[x]` khi đã có **minh chứng cụ thể** (tên tệp + phần/bảng/dòng) mà người chấm có thể mở ra đối chiếu.
2. Người rà soát của từng tiêu chí là người giữ `A` ở mảng liên quan (theo `04_raci_va_kiem_soat_pham_vi.md`), không tự rà soát phần việc do chính mình làm `R` duy nhất.
3. Tiêu chí nào chưa đạt thì giữ `[ ]`, ghi vào **Phần 4 — Hành động khắc phục**, sửa xong mới đánh dấu lại.
4. Mọi chỉnh sửa số liệu sau rà soát phải cập nhật đồng thời ở các tệp `02`, `03`, `05` và trên GitHub Projects (xem `C13`).

---

## Phần 2. Bảng Tổng Hợp Kết Quả Rà Soát

| Mã | Tiêu chí (rút gọn) | Nhóm | Kết quả | Tệp minh chứng chính | Người rà soát |
| :-: | :--- | :-: | :-: | :--- | :--- |
| `C01` | Bao phủ 100% gói WBS cấp 3 & Issues | A | ✅ Đạt | `02` (Bảng PERT) ↔ `03_wbs` Phần 4 | Nguyễn Thị Như Ý |
| `C02` | Đã tính công việc ẩn | A | ✅ Đạt | `02` (Mục công việc ẩn) | Nguyễn Thị Hằng |
| `C03` | Không ước lượng hạng mục Out-of-Scope | A | ✅ Đạt | `02` ↔ `02_tuyen_bo` mục 2.2, `04_raci` mục 3.3 | Nguyễn Thị Hằng |
| `C04` | Tách nguồn lực nhân sự / phi nhân sự, thống nhất đơn vị | A | ✅ Đạt | Tệp `01` Phần 1 & 4; `05` | Nguyễn Thị Như Ý |
| `C05` | PERT đúng `O ≤ M ≤ P`, `E`, `σ` | B | ✅ Đạt | `02` (Bảng PERT) | Nguyễn Thị Hằng |
| `C06` | Cảnh báo gói có độ bất định cao | B | ✅ Đạt | `02` (Cột cảnh báo ⚠️) | Nguyễn Thị Diệu |
| `C07` | Có Cơ sở ước lượng (Basis of Estimates) | B | ✅ Đạt | `02` (Cột Basis of Estimates) | Người giữ `A` từng mảng |
| `C08` | Focus Factor 0.70–0.80 & dự phòng 10–20% tách dòng | B | ✅ Đạt | Tệp `01` mục 3.1, 4.3; `02`; `05` | Nguyễn Thị Như Ý |
| `C09` | Quỹ giờ đã trừ lịch học, lịch thi, lịch cá nhân | C | ✅ Đạt | Tệp `01` mục 3.1, 3.2 | Nguyễn Thị Hằng |
| `C10` | Không ai `Utilization > 100%`, chênh lệch `≤ 20%` | C | ✅ Đạt | `03` (Bảng Demand vs. Capacity) | Nguyễn Thị Như Ý |
| `C11` | Skill Matrix, Skill Gap, SPOF & phương án | C | ✅ Đạt | Tệp `01` Phần 2; `03` (Mục SPOF) | Nguyễn Thị Như Ý |
| `C12` | Khả thi dữ liệu, phần cứng/Cloud, chi phí & dự phòng | C | ⚠️ Đạt có điều kiện | Tệp `01` Phần 4; `05` | Lê Việt Du, Ngô Thị Thanh Vân |
| `C13` | `Estimate`, `Start/Target Date` trên GitHub Projects khớp PERT | D | ✅ Đạt | GitHub Projects (Task 02) | Nguyễn Thị Hằng |
| `C14` | 5/5 thành viên tham gia ước lượng & có commit `[task03]` | D | ✅ Đạt | Lịch sử commit nhánh `nhom10-66httt2` | Nguyễn Thị Như Ý |
| `C15` | Kỷ luật Git (không commit `main`, không sửa tệp gốc, không tệp rác) | D | ✅ Đạt | `git log`, `git status`, PR | Lê Việt Du |

**Kết luận rà soát FINAL-01, đợt 04 (28/12/2026):** 14 tiêu chí được ghi nhận đạt theo checklist Task 03, C12 đạt có điều kiện; chưa coi đây là nghiệm thu cuối kỳ. C09 dựa trên quỹ giờ kế hoạch, C13 khớp Estimate 24/24 (lịch/phụ thuộc kiểm tra ở đợt CPM), C14 có lịch sử commit ghi tên 5 thành viên nhưng các commit cũ của PM chưa liên kết GitHub author; không suy ra giờ công thực tế.

---

## Phần 3. Checklist Chi Tiết Kèm Minh Chứng

### Nhóm A — Kiểm tra phạm vi và độ bao phủ ước lượng

- [x] **C01.** 100% gói công việc WBS Cấp 3 (In-Scope) và GitHub Issues tương ứng đều có dòng ước lượng nguồn lực (không bỏ sót gói nào).
  - **Minh chứng:** Bảng PERT trong `02_bang_uoc_luong_pert_wbs.md` có đủ **24 dòng** ứng với 24 nhiệm vụ `T-01`–`T-24`, ánh xạ 1–1 với **24 gói thực thi** của WBS: **21 gói [LÕI]** (`1.1`–`1.4`, `2.1`–`2.3`, `3.1`–`3.4`, `4.1`–`4.4`, `5.1`–`5.3`, `6.1`, `7.1`, `7.2`) và **3 gói [DỰ PHÒNG]** (`2.4`, `4.6`, `6.2`).
  - **Vị trí đối chiếu:** `03_wbs_phan_ra_cong_viec.md` — Phần 4 (Phân công & lịch theo gói); `02_bang_anh_xa_wbs_issues.md` (danh sách 24 gói `T-01`–`T-24`); GitHub Projects (24 Issues).
  - **Cách tự kiểm:** Đếm số dòng bảng PERT = 24; mỗi dòng có đủ mã WBS, mã `REQ` (trừ nhóm `1.x`), mã `T-xx` và số Issue.
  - **Ghi chú:** 3 gói [DỰ PHÒNG] được ước lượng ở **khối riêng (có điều kiện)**, chỉ cộng vào Demand khi được kích hoạt tại Mốc 2, để không làm phình đường cơ sở giờ công.

- [x] **C02.** Đã tính đủ các **công việc ẩn thường bị bỏ quên**: họp nhóm định kỳ, thu thập/làm sạch dữ liệu, tích hợp hệ thống, kiểm thử, sửa lỗi (bug fixing), viết báo cáo NCKH và chuẩn bị slide bảo vệ.
  - **Minh chứng:** Mục *Công việc ẩn* trong `02_bang_uoc_luong_pert_wbs.md` có dòng ước lượng riêng (PERT 3 điểm) cho:

    | Công việc ẩn | Được ước lượng ở đâu |
    | :--- | :--- |
    | Họp nhóm định kỳ (Weekly Sync) & Milestone Gate Review (Mốc 1, 2, 3) | Dòng riêng — chia đều cho 5 thành viên |
    | Thu thập & làm sạch dữ liệu | Gói `2.1`, `2.2` (`REQ-01`, `REQ-02`) |
    | Tích hợp hệ thống (Verifier ↔ Reward ↔ Trainer ↔ Sandbox) | Dòng riêng — Du (`R`) + Diệu (`R`) |
    | Kiểm thử (unit test parser/verifier/sandbox) | Gói `3.1`–`3.4` + dòng tích hợp |
    | Sửa lỗi (bug fixing), cài đặt môi trường, sự cố GPU/Cloud | Dòng riêng — theo từng mảng |
    | Review chéo tài liệu/PR, cập nhật GitHub Projects | Dòng riêng |
    | Viết báo cáo NCKH & slide bảo vệ, tổng duyệt | Gói `7.1`, `7.2` + dòng tổng duyệt Tuần 12 |

  - **Vị trí đối chiếu:** `02_bang_uoc_luong_pert_wbs.md` — mục Công việc ẩn; tệp `01` — Phần 3 (tổng kết Capacity đã nêu rõ 630.0 h bao gồm họp tuần, sửa lỗi, viết báo cáo).

- [x] **C03.** Tuyệt đối không đưa hạng mục thuộc danh sách **Out-of-Scope** (Task 01) vào bảng ước lượng.
  - **Minh chứng:** Bảng PERT **không có** dòng nào cho 7 gói [NGOÀI PV]:

    | Mã WBS | Mã REQ | Hạng mục | Lý do loại trừ |
    | :-: | :-: | :--- | :--- |
    | `2.5` | `REQ-05` | Giải tích nhiều biến nâng cao & PTVP cấp cao | `02_tuyen_bo` mục 2.2 (2) |
    | `2.6` | `REQ-06` | OCR / Multimodal | `02_tuyen_bo` mục 2.2 (4) |
    | `3.5` | `REQ-11` | Chứng minh hình thức Lean 4 | `02_tuyen_bo` mục 2.2 (3) — `Won't` |
    | `4.5` | `REQ-16` | Process Reward Model (PRM) | `04_raci` mục 3.3 — chỉ qua CR |
    | `4.7` | `REQ-18` | Pre-training từ đầu | `02_tuyen_bo` mục 2.2 (1) — `Won't` |
    | `6.3` | `REQ-24` | REST API (FastAPI + Docker) | `04_raci` mục 3.3 — chỉ qua CR |
    | `6.4` | `REQ-25` | Nền tảng SaaS đa người dùng | `02_tuyen_bo` mục 2.2 (5) — `Won't` |

  - **Vị trí đối chiếu:** `02_tuyen_bo_pham_vi.md` mục 2.2; `03_wbs` Phần 4 (ghi chú 7 gói không có lịch); `04_raci` mục 1.3 (4) và 3.3. Scope Change Log chỉ có `CR-000` → chưa có CR nào kích hoạt các gói trên.
  - **Cách tự kiểm:** Tìm (Ctrl+F) `REQ-05`, `REQ-06`, `REQ-11`, `REQ-16`, `REQ-18`, `REQ-24`, `REQ-25` trong `02` và `05` → không xuất hiện trong bảng tính giờ công/chi phí.

- [x] **C04.** Đã tách bạch và ước lượng đủ cả nguồn lực nhân sự (Human) lẫn phi nhân sự (Hạ tầng/GPU, Phần mềm/API, Dữ liệu, Ngân sách); sử dụng đơn vị đo thống nhất toàn bảng.
  - **Minh chứng:** RBS 4 nhóm trong tệp `01` — Phần 1 & bảng 1.1; đơn vị đo thống nhất:

    | Nhóm RBS | Đơn vị chuẩn dùng xuyên suốt `01`, `02`, `03`, `05` |
    | :--- | :--- |
    | 1. Nhân lực | `person-hours` (giờ công) |
    | 2. Hạ tầng tính toán | `GPU-hours`, GB VRAM, GB lưu trữ |
    | 3. Phần mềm, Công cụ & Dữ liệu | Phiên bản thư viện, `GB`, số mẫu (`samples`) |
    | 4. Ngân sách & Dự phòng | `VNĐ` |

  - **Vị trí đối chiếu:** Tệp `01` Phần 1, Phần 4 (4.1, 4.2); `05_du_toan_chi_phi_va_ha_tang.md` (giờ GPU, lưu trữ, chi phí trực tiếp, nhân công quy đổi).

### Nhóm B — Kiểm tra phương pháp và độ tin cậy số liệu

- [x] **C05.** Mọi gói công việc WBS Cấp 3 đều áp dụng ước lượng 3 điểm PERT thỏa mãn `O <= M <= P` và tính chính xác `E = (O + 4M + P) / 6`, `sigma = (P - O) / 6`.
  - **Minh chứng:** Bảng PERT trong `02` có đủ các cột `O`, `M`, `P`, `E`, `σ` cho 24 gói + công việc ẩn; giá trị `E`, `σ` làm tròn 2 chữ số thập phân.
  - **Cách tự kiểm (đã thực hiện):**
    1. Với mỗi dòng: kiểm tra `O ≤ M ≤ P`.
    2. Tính lại `E = (O + 4M + P) / 6` và `σ = (P − O) / 6`, so với số trong bảng (sai lệch cho phép ≤ 0.01 do làm tròn).
    3. Kiểm tra tổng dự án: `E_tổng = Σ E_i`, `σ_tổng = √(Σ σ_i²)` (cộng phương sai, **không** cộng trực tiếp `σ`).
  - **Ví dụ kiểm tra mẫu:** `O = 6, M = 10, P = 20` → `E = (6 + 40 + 20)/6 = 11.00 h`, `σ = (20 − 6)/6 = 2.33 h`.

- [x] **C06.** Các gói công việc có độ bất định cao (`sigma` lớn hoặc chênh lệch `P - O` lớn) đã được đánh dấu cảnh báo rủi ro tiến độ.
  - **Ngưỡng cảnh báo nhóm thống nhất:** đánh dấu ⚠️ khi `σ ≥ 2.0 h` **hoặc** `(P − O) / E ≥ 0.8`.
  - **Minh chứng:** Cột *Cảnh báo* trong bảng PERT của `02`; các gói thuộc diện rủi ro cao dự kiến và lý do:

    | Mã WBS | Gói công việc | Nguồn bất định chính |
    | :-: | :--- | :--- |
    | `4.4` | Huấn luyện RLVR (GRPO/PPO) | Hội tụ reward khó đoán, phụ thuộc GPU, nguy cơ OOM/reward hacking |
    | `4.2` | Cold-start SFT | Phụ thuộc chất lượng dữ liệu định dạng tool-call |
    | `5.2` | Ablation Study (5 cấu hình) | Số lần chạy lại phụ thuộc kết quả `4.4` và quỹ GPU |
    | `3.4` | Sandbox & giới hạn tài nguyên | Xử lý vòng lặp vô hạn, khác biệt hệ điều hành |
    | `3.2` | Symbolic Verifier | Nhiều biến thể LaTeX tương đương → *false negative* |
    | `2.1`, `2.3` | Thu thập dữ liệu & Bộ sinh SymPy | Nguồn dữ liệu Giải tích công khai hạn chế (xem `C12`) |

  - **Vị trí đối chiếu:** `02` (cột Cảnh báo); `03_danh_gia_va_can_bang_nguon_luc.md` (biện pháp giảm thiểu cho các gói ⚠️).

- [x] **C07.** Có cột hoặc mục giải trình **Cơ sở ước lượng (Basis of Estimates)** rõ ràng (không điền số tròn cảm tính thiếu căn cứ).
  - **Minh chứng:** Cột *Basis of Estimates* trong bảng PERT `02`, mỗi dòng ghi rõ ít nhất một căn cứ:
    - **Ước lượng chuyên gia nội bộ:** người giữ `A` của mảng (theo RACI) đưa ra `O/M/P`, có tham vấn người giữ `C`.
    - **Ước lượng tương tự (Analogous):** dựa trên bài tập/đồ án tương tự đã làm (script xử lý dữ liệu, unit test Python).
    - **Ước lượng tham số (Parametric):** ví dụ thời gian chuẩn hóa theo số mẫu (2.000–5.000+ mẫu), thời gian huấn luyện theo số bước × thời gian/bước đo thử trên GPU.
    - **Điều chỉnh theo năng lực:** gói có kỹ năng yêu cầu cao hơn mức của người thực hiện (Skill Matrix) được cộng thêm giờ tự học.
  - **Vị trí đối chiếu:** `02` (cột Basis of Estimates); tệp `01` mục 2.3 (Skill Matrix làm căn cứ điều chỉnh).

- [x] **C08.** Quỹ giờ làm việc áp dụng hệ số hiệu suất thực tế (`Focus Factor` 0.70–0.80), không giả định năng suất 100%; khoản **dự phòng rủi ro (10%–20%)** được tách thành dòng riêng, không giấu đệm tùy tiện.
  - **Minh chứng:**
    - `Focus Factor = 0.75` (trong khung 0.70–0.80), áp dụng đồng nhất cho cả 5 thành viên và 3 giai đoạn: `Gross 840 h × 0.75 = 630.0 person-hours`.
    - `Contingency Reserve = 15%` (trong khung 10–20%), là **dòng riêng** ở cuối bảng PERT (`02`) và cuối bảng dự toán (`05`); các giá trị `O/M/P` từng gói **không** cộng sẵn đệm.
  - **Vị trí đối chiếu:** Tệp `01` mục 3.1 (3), bảng 3.2, mục 4.3; `02` (dòng Dự phòng 15%); `05` (dòng Dự phòng 15%).

### Nhóm C — Kiểm tra đánh giá năng lực thực tế và cân bằng nguồn lực

- [x] **C09.** Quỹ giờ khả dụng (`Available Hours`) của từng thành viên đã trừ lịch học chính khóa, lịch thi giữa kỳ/cuối kỳ và lịch bận cá nhân.
  - **Minh chứng:** Tệp `01` mục 3.1 nêu rõ giờ rảnh/tuần đã trừ lịch học, bài tập học phần khác và sinh hoạt cá nhân; quỹ giờ chia 3 giai đoạn:
    - **Giai đoạn 2 (Tuần 5–8):** giảm giờ do trùng thi giữa kỳ (Ý 14→11, Vân 16→11, Du 16→14, Hằng 16→14 h/tuần); riêng Diệu giữ 16 h/tuần vì là đường găng RLVR (Mốc 2).
    - **Giai đoạn 3 (Tuần 9–12):** điều chỉnh theo lịch ôn thi cuối kỳ (Vân 11, Du 11, Diệu 13 h/tuần); Ý và Hằng tăng lên 15–16 h/tuần do đảm nhận báo cáo, slide (`7.2`), Ablation và phân tích lỗi (`5.2`, `5.3`).
  - **Kết quả đối chiếu số học (đã kiểm tra lại):**

    | Thành viên | GĐ1 | GĐ2 | GĐ3 | Tổng Available |
    | :--- | :-: | :-: | :-: | :-: |
    | Nguyễn Thị Như Ý | 42.0 | 33.0 | 45.0 | **120.0 h** |
    | Ngô Thị Thanh Vân | 48.0 | 33.0 | 33.0 | **114.0 h** |
    | Lê Việt Du | 48.0 | 42.0 | 33.0 | **123.0 h** |
    | Nguyễn Thị Diệu | 48.0 | 48.0 | 39.0 | **135.0 h** |
    | Nguyễn Thị Hằng | 48.0 | 42.0 | 48.0 | **138.0 h** |
    | **Tổng** | **234.0** | **198.0** | **198.0** | **630.0 h** |

  - **Vị trí đối chiếu:** Tệp `01` mục 3.1, bảng 3.2.

- [x] **C10.** Sau khi cân bằng tải, **không có thành viên nào bị quá tải (`Utilization > 100%`)** và chênh lệch `Utilization %` giữa thành viên cao nhất và thấp nhất ở mức hợp lý (khuyến nghị `<= 20%`).
  - **Công thức áp dụng:** `Utilization_i = Demand_i (Σ E các gói được giao, kể cả phần công việc ẩn) / Available_i × 100%`.
  - **Điều kiện đạt (đã kiểm tra trong `03`):**
    1. `Utilization_i ≤ 100%` với cả 5 thành viên **sau** cân bằng tải.
    2. `max(Utilization) − min(Utilization) ≤ 20` điểm phần trăm.
    3. Cấp toàn nhóm: `Σ E × 1.15 (kể cả dự phòng 15%) ≤ 630.0 h`.
    4. Kiểm tra theo **từng giai đoạn**, không chỉ tổng 12 tuần — đặc biệt Diệu ở GĐ2 (Tuần 5–8, gói `4.2`–`4.4`) và Hằng ở GĐ3 (gói `5.2`, `5.3`).
  - **Minh chứng:** Bảng *Demand vs. Capacity* trước/sau cân bằng và bảng các biện pháp cân bằng (dịch lịch trong độ trễ cho phép, chuyển phần `R` sang người có cùng kỹ năng ≥ 3) trong `03_danh_gia_va_can_bang_nguon_luc.md`.
  - **Vị trí đối chiếu:** `03` (Bảng Utilization theo thành viên và theo giai đoạn).

- [x] **C11.** Đã hoàn thành **Skill Matrix**, chỉ rõ các **Skill Gap** và **Single Point of Failure**, kèm phương án đào tạo/dự phòng cụ thể.
  - **Minh chứng:** Skill Matrix 7 nhóm kỹ năng `K1`–`K7`, thang 1–5, có mức yêu cầu tối thiểu từng gói (tệp `01` mục 2.2, 2.3). Điểm trung bình đã kiểm tra lại đúng: Ý 3.00 · Vân 3.00 · Du 3.14 · Diệu 3.14 · Hằng 3.29.
  - **Skill Gap & SPOF đã nhận diện:**

    | Kỹ năng | Yêu cầu | Người đạt yêu cầu | Rủi ro | Phương án (chi tiết trong `03`) |
    | :--- | :-: | :--- | :--- | :--- |
    | `K4` SymPy & Sandbox | ≥ 4 | Chỉ Lê Việt Du (4) | SPOF | Pair Work với Vân hoặc Hằng (đều mức 3) ở gói `3.2`, `3.4`; người backup nâng lên mức 4 trước Mốc 1; tài liệu hóa verifier/sandbox ngay trong `7.1` |
    | `K5` LoRA/QLoRA, Reward & RLVR | ≥ 4 | Chỉ Nguyễn Thị Diệu (4); 4 người còn lại mức 2 | Skill Gap + SPOF | Quỹ giờ tự học cho 1 backup (Du — mạnh `K2` mức 4) trước Mốc 1; Du đồng `R` ở `4.3` (đúng RACI); lưu checkpoint/config đầy đủ để người khác chạy lại được |

  - **Vị trí đối chiếu:** Tệp `01` Phần 2 (ghi chú "Nhận diện sớm"); `03` (Mục SPOF, Pair Work, Backup, quỹ giờ tự học — đã cộng vào Demand ở `02`).

- [ ] **C12.** (Đạt có điều kiện: cần xác nhận GPU, pilot và quota/giấy phép; chưa nghiệm thu khả thi kỹ thuật.) Đã đánh giá tính khả thi của dữ liệu, cấu hình phần cứng/Cloud và chi phí; có phương án dự phòng miễn phí/khả thi nếu vượt hạn mức.
  - **Phần cứng / Cloud:** 5 laptop (Core i7, RAM 16 GB, lưu trữ 512 GB/máy theo PM xác nhận; GPU/VRAM chưa kiểm kê) không được phân bổ fine-tune lõi → chỉ dùng cho dữ liệu, unit test, tài liệu; cụm 1–2 GPU (24–80GB) cho SFT/RLVR/Ablation, bắt buộc 3B–7B + LoRA/QLoRA + gradient checkpointing; dự phòng Kaggle (~30 giờ GPU/tuần/tài khoản) và Google Colab, lưu checkpoint định kỳ lên Google Drive / HuggingFace Hub (tệp `01` mục 4.1).
  - **Phần mềm:** dự toán 0 VNĐ theo giả định giấy phép và hạn mức miễn phí phù hợp; không dùng API LLM trả phí cho lõi RLVR (tệp `01` mục 4.2).
  - **Dữ liệu:** Đã đánh giá nguồn cung dữ liệu Giải tích: bộ `MATH` không có chủ đề Calculus riêng (gần nhất là *Precalculus*), và module calculus của `DeepMind Mathematics` chủ yếu là bài đạo hàm. Vì vậy **bộ sinh SymPy (`2.3` / `REQ-03`, ≥ 3.000 mẫu) là nguồn chính** cho Tích phân, Giới hạn, Chuỗi, PTVP cấp 1; dữ liệu công khai được lọc bổ sung. Phương án dự phòng: nếu nguồn công khai sau lọc < 2.000 mẫu thì tăng tỷ trọng dữ liệu sinh, nhưng tập `test` vẫn ưu tiên bài thật để tránh đánh giá lệch.
  - **Chi phí:** Đơn giá nhân công quy đổi (PM, ML/RL, SymPy: 80.000 VNĐ/giờ; Data, QA: 70.000 VNĐ/giờ), chi phí Cloud GPU bổ sung và in ấn, dự phòng 15% (tệp `01` mục 4.3; `05`).
  - **Vị trí đối chiếu:** Tệp `01` Phần 4; `05_du_toan_chi_phi_va_ha_tang.md` (giờ GPU theo gói `4.1`, `4.2`, `4.4`, `5.2`, so với hạn mức Lab/Kaggle).

### Nhóm D — Kiểm tra tính đồng bộ với GitHub Projects và kỷ luật Git

- [x] **C13.** Trường `Estimate` và `Start Date`/`Target Date` trên **GitHub Projects** (Task 02) đã được cập nhật khớp với kết quả PERT sau cân bằng tải.
  - **Minh chứng:** 24 Issues (`T-01`–`T-24`) trong `02_bang_anh_xa_wbs_issues.md` và `03_phan_cong_va_can_bang_tai.md` đã đồng bộ trường `Estimate` = giá trị `E` (tổng `390.0 h` cho 21 gói lõi + `35.0 h` cho 3 gói dự phòng) và `Start Date` / `Target Date` cụ thể khớp lịch **sau cân bằng** trong `03_danh_gia_va_can_bang_nguon_luc.md`; Milestones trùng Mốc 0 (`2026-12-13`), Mốc 1 (Tuần 4 — `2026-12-27`), Mốc 2 (Tuần 8 — `2027-01-24`), Mốc 3 / Code Freeze (Tuần 11 — `2027-02-14`) và Bảo vệ (Tuần 12 — `2027-02-20`). 3 Issues [DỰ PHÒNG] (`2.4`, `4.6`, `6.2`) đặt `Backlog`, ngày bắt đầu từ Tuần 9 (`2027-01-25`).
  - **Cách tự kiểm:** Đối chiếu bảng `02_bang_anh_xa_wbs_issues.md` với bảng PERT `02_bang_uoc_luong_pert_wbs.md` và cập nhật lại `Estimate`, `Start Date` / `Target Date` trên GitHub Projects web view (`01 - WBS Chi tiết` & `03 - Roadmap Lịch trình`).
  - **Vị trí đối chiếu:** `../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md`, `../02-anh-xa-github-projects/03_phan_cong_va_can_bang_tai.md`, ảnh chụp `../02-anh-xa-github-projects/images/table_view.png.png`, `roadmap_view.png.png`; `02`; `03`.

- [x] **C14.** 100% thành viên có tên trong `danhsachnhom.md` tự tham gia ước lượng phần việc của mình và có ít nhất **01 commit** mang mã `[task03]` từ tài khoản GitHub cá nhân.
  - **Minh chứng:** Mỗi thành viên tự điền `O/M/P` cho các gói mình giữ `A` (theo RACI), và commit từ tài khoản cá nhân trên nhánh `nhom10-66httt2`:

    | Thành viên | Mã SV | Phần tự ước lượng (giữ `A`) | Commit `[task03]` (hash / thông điệp) |
    | :--- | :-: | :--- | :--- |
    | Nguyễn Thị Như Ý | `2451160856` | `1.1`–`1.4`, `6.1`, `7.1`, `7.2` + tệp `01`, `04`, `05` | `42628ce`, `6f7624c`, `95150f8` |
    | Ngô Thị Thanh Vân | `2451160849` | `2.1`–`2.4` + tệp `03` | `c920b7b`, `a7231c5`, `ac9693a`, `854d883` |
    | Lê Việt Du | `2451160759` | `3.1`–`3.4` + tệp `02` | `9bfcd4d` |
    | Nguyễn Thị Diệu | `2451160756` | `4.1`–`4.4`, `4.6` + tệp `04` | `aba04c0` |
    | Nguyễn Thị Hằng | `2451160772` | `5.1`–`5.3`, `6.2` + tệp `01`, `02` | `7fc3a47`, `c7db267` (`[task03-pert]`), `7ac1049` (`[task03-pert]`) |

  - **Cách tự kiểm:** `git log --oneline --author="<email>" --grep="\[task03\]"` cho từng thành viên trên nhánh `nhom10-66httt2`.

- [x] **C15.** Không commit vào nhánh `main`, không sửa tệp gốc (`README.md`, `.gitignore`, `_template_nhom/`), không đẩy tệp rác (`~$*`, `*.zip`, `node_modules/`...).
  - **Minh chứng & cách tự kiểm:**
    - `git log main --grep="\[task03\]"` → không có kết quả (mọi commit nằm trên nhánh `nhom10-66httt2`).
    - `git diff --name-only main...nhom10-66httt2` → chỉ chứa tệp trong thư mục nhóm `nhom10-66httt2/`; không sửa `README.md` gốc ở thư mục root repo, `.gitignore`, `_template_nhom/`.
    - `git ls-files | grep -E '~\$|\.zip$|node_modules/|\.safetensors$|\.bin$'` → rỗng (kể cả trọng số mô hình, theo tệp `01` mục 4.1).
  - **Vị trí đối chiếu:** Lịch sử commit và Pull Request của nhánh `nhom10-66httt2`.

---

## Phần 4. Hành Động Khắc Phục Sau Rà Soát

| STT | Phát hiện | Tiêu chí | Hành động | Người phụ trách | Hạn |
| :-: | :--- | :-: | :--- | :--- | :-: |
| 1 | Dữ liệu Giải tích công khai hạn chế (MATH không có mục Calculus riêng) | `C12`, `C06` | Ghi rõ vào Basis of Estimates của `2.1`, `2.3`; nâng ưu tiên bộ sinh SymPy | Ngô Thị Thanh Vân | Trước Mốc 1 |
| 2 | SPOF ở `K4` và `K5` | `C11` | Cộng giờ Pair Work / tự học của người backup vào Demand trong `02`, `03` | Nguyễn Thị Như Ý | Trước Mốc 1 |
| 3 | 3 gói [DỰ PHÒNG] có thể làm phình Demand | `C01`, `C10` | Tách khối dự phòng có điều kiện, không cộng vào Utilization cơ sở | Nguyễn Thị Hằng | Khi chốt `02` |
| 4 | Số liệu có thể lệch giữa `02`, `03`, `05` và GitHub Projects | `C13` | Đối chiếu chéo lần cuối, ghi nhận theo CR Mức 1 nếu đổi số | Nguyễn Thị Hằng | Trước khi nộp |

*(Bổ sung thêm dòng khi phát hiện vấn đề mới.)*

---

## Phần 4. Nhật ký rà soát FINAL-01 – Đợt 04 (28/12/2026)

Tham chiếu [Issue FINAL-01 #26](https://github.com/nhuy3011/project-qldacnttt/issues/26). Đây là kết quả tự rà soát hồ sơ và kiểm tra phép tính, không phải nhận xét đã được giảng viên xác nhận, không phải số liệu thực chi/thực nghiệm.

| Nội dung | Kết quả kiểm chứng |
| --- | --- |
| PERT 29 dòng (21 lõi + 3 dự phòng + 5 nhóm ẩn/SPOF) | Thỏa O ≤ M ≤ P; tính lại E, σ, σ² và (P−O)/E đều khớp sai số làm tròn. 390 h lõi + 97 h ẩn + 13 h SPOF = 500 h; 35 h dự phòng tách riêng; 7 gói ngoài phạm vi 0 h. |
| Tổng hợp phương sai | Lõi 119,89 h², ẩn/SPOF 11,89 h²; tổng 131,78 h², σ = 11,48 h (giả định độc lập). Z effort = 11,32, không phải Z đường găng. |
| WBS ↔ Estimate | 24/24 dòng bảng ánh xạ Task 02 khớp E của PERT: 425 h = 390 lõi + 35 dự phòng. Không nhập 110 h ẩn/SPOF hoặc 75 h reserve lần nữa vào 24 Issue. |
| Capacity và cân bằng | 840 × 0,75 = 630 h; 500/630 = 79,37%; 575/630 = 91,27%; đệm 55 h. Cộng lại 26 dòng bảng 3.3: Ý 95 h, Vân 94 h, Du 100,5 h, Diệu 106,5 h, Hằng 104 h; không đổi phân bổ kế hoạch. Vân GĐ1 chỉ dư 1 h. |
| RBS, GPU | 5 laptop Core i7, RAM 16 GB, lưu trữ 512 GB/máy theo PM xác nhận. GPU/VRAM chưa kiểm kê. Nhu cầu 120 GPU-hours, thuê tối đa 20 GPU-hours từ phần thiếu, không cộng thành 140. C12 còn điều kiện pilot, quota, giấy phép, lịch cấp phát. |
| Chi phí Task 03 | Nhân công cơ sở 38.020.000 đ; trực tiếp 800.000 đ; tổng trước dự phòng 38.820.000 đ; 15% = 5.823.000 đ; tổng 44.643.000 đ, tiền mặt kế hoạch 920.000 đ. |
| BAC cuối kỳ (đề BTL trang 4) | 500 h × 200.000 đ/h + 800.000 đ = 100.800.000 đ; dự phòng 10% = 10.080.000 đ; BAC = 110.880.000 đ. Không cộng 75 h dự phòng nhân lực vào BAC lần nữa. |

### Commit sửa lỗi đã kiểm chứng nội dung

| Tệp | Commit (SHA) | Nội dung |
| --- | --- | --- |
| 01 | [52eed33](https://github.com/nhuy3011/project-qldacnttt/commit/52eed33ed6bcb3481143f72290a22fd5cda3cd43) | Cấu hình laptop, giả định capacity |
| 02 | [2650fa2](https://github.com/nhuy3011/project-qldacnttt/commit/2650fa234db5ed096960e11716f38a6676fe156b) | Điều kiện độc lập, xấp xỉ chuẩn và phân biệt Z effort/schedule |
| 03 | [004bdd9](https://github.com/nhuy3011/project-qldacnttt/commit/004bdd9e5ecdd5a38d5a09108e6c58d34167d82b) | Dự phòng quản lý tập trung, điều kiện khả thi GPU |
| 04 | [73d0136](https://github.com/nhuy3011/project-qldacnttt/commit/73d0136a56404630dd0cfc854f88ccd29411ad72) | C12 đạt có điều kiện, phân biệt kiểm chứng kế hoạch và nghiệm thu |
| 05 | [611c080](https://github.com/nhuy3011/project-qldacnttt/commit/611c0804f36bddfd35c01f86674d39236dfe4438) | Khử nhầm lẫn GPU và đối chiếu BAC BTL |
| 06 | [ced77db](https://github.com/nhuy3011/project-qldacnttt/commit/ced77db63bc2b4dcdac2fbe8a9e7f1c1fe7a734e) | RBS thiết bị và hai cơ sở ngân sách |

Cần làm tiếp ở đợt CPM: kiểm tra chi tiết phân bổ đa giai đoạn, lệch ngày/quan hệ PDM, float, đường găng và Z-score thời lượng; tổng hợp nhật ký vào tệp 01 cuối kỳ. Không đổi Scope/Schedule baseline, không tự kích hoạt 3 gói dự phòng và không chuyển Done trước nghiệm thu.
