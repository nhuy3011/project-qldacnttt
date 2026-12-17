# 03. Đánh Giá Khả Thi và Cân Bằng Nguồn Lực (Resource Evaluation & Leveling)

- **Thuộc nhiệm vụ:** `TASK 03 — Ước lượng nguồn lực và Đánh giá nguồn lực dự án NCKH`
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Người phụ trách chính:** Ngô Thị Thanh Vân (`Data / BA`) — phối hợp rà soát: Nguyễn Thị Như Ý (`PM`), Lê Việt Du (`SymPy`), Nguyễn Thị Diệu (`ML/RL`), Nguyễn Thị Hằng (`QA/Scope`)
- **Tài liệu đầu vào tham chiếu:**
  - [01_co_cau_va_nang_luc_nguon_luc.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md) (Cơ cấu RBS, Skill Matrix `K1`–`K7`, Quỹ giờ khả dụng `630.0 h` với `Focus Factor = 0.75`)
  - [04_checklist_kiem_tra_uoc_luong.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/04_checklist_kiem_tra_uoc_luong.md) (Checklist 15 tiêu chí `C01`–`C15`)
  - [03_wbs_phan_ra_cong_viec.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md) & [04_raci_va_kiem_soat_pham_vi.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md)
  - [01_phan_tich_va_liet_ke_nhiem_vu.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/02-anh-xa-github-projects/01_phan_tich_va_liet_ke_nhiem_vu.md) (24 nhiệm vụ `T-01`–`T-24` & Milestones)
  - Các tệp đồng bộ cùng thư mục: `02_bang_uoc_luong_pert_wbs.md` *(đối chiếu PERT `O, M, P, E, σ`)* và `05_du_toan_chi_phi_va_ha_tang.md` *(đối chiếu giờ GPU & ngân sách)*

> **Ghi chú đồng bộ số liệu:** Toàn bộ số liệu giờ công kỳ vọng (`E`) trong tài liệu này đã được rà soát điều chỉnh cân bằng và đồng bộ **100%** hai chiều với [02_bang_uoc_luong_pert_wbs.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md), [05_du_toan_chi_phi_va_ha_tang.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/05_du_toan_chi_phi_va_ha_tang.md), [02_bang_anh_xa_wbs_issues.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md) và [03_phan_cong_va_can_bang_tai.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/02-anh-xa-github-projects/03_phan_cong_va_can_bang_tai.md) *(giữ nguyên 4 gói `WBS 1.1`–`1.4` đã hoàn thành)*.

---

## Phần 1. Cơ Sở Đánh Giá và Tiêu Chí Nghiệm Thu Nguồn Lực

### 1.1. Nguồn cung (Capacity) và Cấu trúc nguồn cầu (Demand)

1. **Tổng công suất khả dụng (Capacity — từ tệp `01`):**
   - Áp dụng `Focus Factor = 0.75` trên tổng `840.0` giờ danh nghĩa (đã trừ lịch học chính khóa, lịch thi giữa kỳ/cuối kỳ và việc cá nhân):
   - **Tổng quỹ giờ khả dụng toàn nhóm:** **`630.0 person-hours`** trong 12 tuần, phân bổ theo 3 giai đoạn:
     - **Giai đoạn 1 (Tuần 1–4):** `234.0 h` *(Ý `42.0`, Vân `48.0`, Du `48.0`, Diệu `48.0`, Hằng `48.0`)*
     - **Giai đoạn 2 (Tuần 5–8):** `198.0 h` *(Ý `33.0`, Vân `33.0`, Du `42.0`, Diệu `48.0`, Hằng `42.0`)*
     - **Giai đoạn 3 (Tuần 9–12):** `198.0 h` *(Ý `45.0`, Vân `33.0`, Du `33.0`, Diệu `39.0`, Hằng `48.0`)*
2. **Phạm vi nguồn cầu (Demand) đưa vào tính tải cơ sở:**
   - **Bao gồm (`C01`, `C02`, `C11`):** Toàn bộ **21 gói `[LÕI]`** (`1.1`–`1.4`, `2.1`–`2.3`, `3.1`–`3.4`, `4.1`–`4.4`, `5.1`–`5.3`, `6.1`, `7.1`–`7.2`) + **Công việc ẩn** *(họp tuần & Milestone Gate, tích hợp hệ thống `Verifier ↔ Reward ↔ Trainer ↔ Sandbox`, sửa lỗi/sự cố GPU, review chéo PR & cập nhật GitHub Projects, tổng duyệt bảo vệ)* + **Giờ Pair Work / Tự học xử lý SPOF** (`K4`, `K5`).
   - **Tách riêng khối có điều kiện (`C01`):** **3 gói `[DỰ PHÒNG]`** (`2.4` / `T-08`, `4.6` / `T-17`, `6.2` / `T-22`) **không** cộng vào Utilization cơ sở, chỉ xét kích hoạt sau Mốc 2 (Tuần 9–10) nếu còn dư công suất.
   - **Loại trừ tuyệt đối (`C03`):** **7 gói `[NGOÀI PV]`** (`2.5`, `2.6`, `3.5`, `4.5`, `4.7`, `6.3`, `6.4`) có Demand = `0 h`.
   - **Quỹ dự phòng (`C08`):** `Contingency Reserve = 15%` tách thành dòng riêng, không giấu đệm vào giờ từng gói.

### 1.2. Công thức và 4 ngưỡng đạt chuẩn cân bằng nguồn lực (`C10`)

$$\text{Utilization}_i (\%) = \frac{\text{Demand}_i}{\text{Available}_i} \times 100\%$$

Phương án phân bổ nguồn lực chỉ được nghiệm thu khi thỏa mãn **đồng thời 4 điều kiện**:
1. **Không quá tải cá nhân (toàn kỳ & từng giai đoạn):** $\text{Utilization}_i \le 100\%$ cho cả 5 thành viên ở tổng 12 tuần và trong từng giai đoạn `GĐ1`, `GĐ2`, `GĐ3`.
2. **Cân bằng tải giữa các thành viên:** $\max(\text{Utilization}) - \min(\text{Utilization}) \le 20$ điểm phần trăm.
3. **An toàn dự phòng cấp toàn nhóm:** $\sum E_{\text{lõi}} \times 1.15 \le 630.0\text{ h}$ (tức tổng Demand cơ sở $\sum E_{\text{lõi}} \le 547.83\text{ h}$).
4. **Không còn SPOF không kiểm soát:** Các kỹ năng yêu cầu $\ge 4$ (`K4`, `K5`) phải có nhân sự *backup* và quỹ giờ chuyển giao/tự học cộng sẵn vào Demand.

---

## Phần 2. Đánh Giá Tải Nguồn Lực Trước Khi Cân Bằng (Baseline Initial Load)

Khi gán giờ công kỳ vọng `E` trực tiếp theo vai trò chính (`A/R` mặc định ở [04_raci_va_kiem_soat_pham_vi.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md)) và đặt toàn bộ nhiệm vụ đúng vào khung tuần danh nghĩa, tổng nhu cầu giờ công cơ sở là **`500.0 person-hours`** *(chưa gồm 15% dự phòng)*, nhưng phân bố **lệch mạnh** theo giai đoạn và chênh lệch giờ giữa người ít nhất (`89.0 h`) và nhiều nhất (`111.0 h`) lên tới **`24.72%` (> 20%)**:

### 2.1. Bảng Demand vs. Capacity trước cân bằng (Theo thành viên & giai đoạn)

| Thành viên (Vai trò) | GĐ1: Tuần 1–4<br>*Demand / Cap (%)* | GĐ2: Tuần 5–8<br>*Demand / Cap (%)* | GĐ3: Tuần 9–12<br>*Demand / Cap (%)* | Tổng Demand (h) | Tổng Cap (h) | Utilization tổng (%) | Tình trạng ban đầu |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thị Như Ý** (`PM`) | 32.0 / 42.0 (`76.2%`) | 15.5 / 33.0 (`47.0%`) | 41.5 / 45.0 (`92.2%`) | 89.0 | 120.0 | **74.17%** | Thấp tải ở GĐ2; dồn cuối kỳ |
| **Ngô Thị Thanh Vân** (`Data`) | **59.5 / 48.0 (`124.0%`)** ⚠️ | 16.0 / 33.0 (`48.5%`) | 18.5 / 33.0 (`56.1%`) | 94.0 | 114.0 | **82.46%** | **Quá tải nặng GĐ1**; dư nhiều GĐ2–GĐ3 |
| **Lê Việt Du** (`SymPy`) | **56.5 / 48.0 (`117.7%`)** ⚠️ | 21.5 / 42.0 (`51.2%`) | 18.5 / 33.0 (`56.1%`) | 96.5 | 123.0 | **78.46%** | **Quá tải nặng GĐ1** (Mốc 1 + học `K5`) |
| **Nguyễn Thị Diệu** (`ML/RL`) | 32.0 / 48.0 (`66.7%`) | **52.5 / 48.0 (`109.4%`)** ⚠️ | 25.0 / 39.0 (`64.1%`) | 109.5 | 135.0 | **81.11%** | **Quá tải GĐ2** (đường găng RLVR) |
| **Nguyễn Thị Hằng** (`QA/Scope`) | 36.0 / 48.0 (`75.0%`) | 21.5 / 42.0 (`51.2%`) | **53.5 / 48.0 (`111.5%`)** ⚠️ | 111.0 | 138.0 | **80.43%** | **Quá tải GĐ3** (Ablation + Error + Docs) |
| **TOÀN NHÓM** | **216.0 / 234.0 (`92.3%`)** | **127.0 / 198.0 (`64.1%`)** | **157.0 / 198.0 (`79.3%`)** | **500.0** | **630.0** | **79.37%** | **4 điểm quá tải cục bộ; chênh giờ công `24.72%` (> 20%)** |

### 2.2. Chẩn đoán 5 điểm nghẽn trước cân bằng

1. **Quá tải GĐ1 của Vân (`124.0%`) và Du (`117.7%`):** Toàn bộ khối lượng tạo dữ liệu `D1` (`2.1`–`2.3`) và cầu nối SymPy `D2` (`3.1`–`3.4`) cùng chạy dồn vào Tuần 2–4 để kịp Mốc 1, cộng thêm giờ tự học `K5` của Du khiến cả hai vượt quỹ giờ Tuần 1–4.
2. **Quá tải GĐ2 của Diệu (`109.4%`):** Trùng kỳ thi giữa kỳ nhưng Diệu gánh đồng thời Cold-start SFT (`4.2`), Reward Function (`4.3`), RLVR (`4.4`) và xử lý lỗi tích hợp GPU (`An-2`), dẫn đến vượt ngưỡng `48.0 h`.
3. **Quá tải GĐ3 của Hằng (`111.5%`):** Gói Ablation Study 5 cấu hình (`5.2`), phân tích lỗi (`5.3`) cùng việc viết tài liệu (`7.1`, `7.2`) dồn vào Tuần 9–11 trước Code Freeze.
4. **Lệch pha công suất giữa 3 giai đoạn:** GĐ1 nhóm chạy tới `92.3%` trong khi GĐ2 chỉ dùng `64.1%`.
5. **Chênh lệch giờ làm việc tuyệt đối vượt `20%`:** Người ít nhất (`Ý: 89.0 h`) và nhiều nhất (`Hằng: 111.0 h`) chênh nhau `(111.0 - 89.0)/89.0 = 24.72%` (`> 20%`).

---

## Phần 3. Phương Án Cân Bằng Nguồn Lực (Resource Leveling & Smoothing)

Nhóm áp dụng kết hợp **Resource Leveling** *(chuyển phần thực thi `R` trong phạm vi RACI cho người có kỹ năng `>= 3` còn dư tải)* và **Resource Smoothing** *(kéo sớm hoặc dời tác vụ phụ trong độ trễ cho phép — float — mà không làm trễ các cổng Mốc 1, Mốc 2, Code Freeze Tuần 11)*. **Tổng giờ công cơ sở giữ nguyên `500.0 h`** (không cắt giảm phạm vi lõi, **không đụng vào 4 gói `1.1`–`1.4` đã hoàn thành**).

### 3.1. Bảng 14 hành động điều chuyển cân bằng tải (Zero-sum Transfers)

| Mã ĐC | Chuyển từ (Thành viên / GĐ) | Chuyển sang (Thành viên / GĐ) | Giờ (h) | Gói WBS / Nhiệm vụ tác động | Cơ chế & Căn cứ RACI / Kỹ năng (`K1`–`K7`) |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **`L01`** | Vân — GĐ1 | Vân — GĐ2 | **8.0** | `2.3` (`T-07` — Bộ sinh SymPy) | **Smoothing:** Chốt đủ mẫu tối thiểu & tách tập test tại Mốc 1; dời 8.0 h sinh bổ sung biến thể nâng cao phục vụ RLVR sang đầu Tuần 5 (GĐ2). |
| **`L02`** | Vân — GĐ1 | Ý — GĐ1 | **2.5** | `2.2` (`T-06`) & rà soát `D1` | **Leveling:** Ý (`K2=3, K3=3`) hỗ trợ viết script kiểm tra trùng lặp/data leakage cho `train/val/test` và rà soát format LaTeX. |
| **`L03`** | Vân — GĐ1 | Hằng — GĐ1 | **2.0** | `2.2` (`T-06` — Chuẩn hóa LaTeX) | **Leveling:** Hằng đã giữ `R` ở `2.2` trong RACI (`K3=3`), chia sẻ kiểm thử tỷ lệ parse LaTeX `> 95%`. |
| **`L04`** | Du — GĐ1 | Du — GĐ2 | **5.5** | `SPOF-K5` (Tự học backup `RLVR`) | **Smoothing:** Dời 5.5 h thực hành pipeline `TRL/veRL` của Du sang đầu Tuần 5 (song song `4.2` SFT), vẫn kịp trước khi chạy RLVR `4.4` (Tuần 6–8). |
| **`L05`** | Du — GĐ1 | Diệu — GĐ1 | **4.0** | `3.3` (`T-11`) & `3.4` (`T-12`) | **Leveling:** Diệu giữ `R` ở `3.3` trong RACI (`K2=4`), hỗ trợ kết nối định dạng Tool-use & viết test cho Sandbox khi Diệu còn dư tải GĐ1. |
| **`L06`** | Du — GĐ1 | Hằng — GĐ1 | **2.0** | `3.1` (`T-09`), `3.2` (`T-10`) | **Leveling:** Hằng giữ `R` ở `3.1`, `3.2` trong RACI (`K2=3, K4=3`), đảm nhận thêm viết bộ unit test cho parser & Verifier. |
| **`L07`** | Diệu — GĐ2 | Diệu — GĐ1 | **5.0** | `4.2` (`T-14` — Cold-start SFT) | **Smoothing:** Kéo sớm 5.0 h chuẩn bị dữ liệu prompt tool-call & cấu hình LoRA sang cuối Tuần 4 (GĐ1). |
| **`L08`** | Diệu — GĐ2 | Du — GĐ2 | **5.0** | `4.3` (`T-15`) & `An-2` (Tích hợp) | **Leveling:** Du giữ `R` ở `4.3` trong RACI (`K2=4, K4=4`), nhận thêm kiểm thử tích hợp `Reward Function ↔ SymPy Verifier` theo batch. |
| **`L09`** | Diệu — GĐ2 | Ý — GĐ2 | **3.5** | `6.1` (`T-21`) & hỗ trợ log `4.4` | **Leveling:** Ý giữ `A` ở `6.1` (`K7=4`), thiết lập sẵn cấu hình YAML, script log W&B/TensorBoard và giám sát run giúp Diệu tập trung tune RLVR. |
| **`L10`** | Hằng — GĐ3 | Hằng — GĐ2 | **7.5** | `5.2` (`T-19` — Ablation Study) | **Smoothing:** Kéo sớm khâu viết script tổng hợp bảng đối chứng 5 cấu hình & chạy trước cấu hình Baseline/SFT sang Tuần 8 (GĐ2). |
| **`L11`** | Hằng — GĐ3 | Vân — GĐ3 | **6.0** | `5.3` (`T-20`) & `7.1` (`T-23`) | **Leveling:** Vân giữ `R` ở `5.3` & `7.1` trong RACI, phụ trách phân tích nhóm lỗi dữ liệu/LaTeX và viết phần tài liệu chuẩn bị dữ liệu. |
| **`L12`** | Hằng — GĐ3 | Du — GĐ3 | **5.0** | `5.3` (`T-20`) & `7.1` (`T-23`) | **Leveling:** Du giữ `R` ở `5.3` & `7.1` trong RACI, phụ trách phân tích lỗi tool-call/timeout và tài liệu hóa kiến trúc Sandbox. |
| **`L13`** | Ý — GĐ3 | Ý — GĐ2 | **4.5** | `7.2` (`T-24` — Báo cáo khoa học) | **Smoothing:** Soạn trước khung báo cáo, chương Cơ sở lý thuyết & Phương pháp (RLVR + SymPy) ngay trong Tuần 7–8 (GĐ2). |
| **`L14`** | Vân — GĐ2 | Diệu — GĐ3 | **1.5** | `5.2` (`T-19` — Ablation Study) | **Leveling:** Cân đối nhẹ giờ tổng hợp kết quả thực nghiệm đối chứng mô hình cho Diệu (`R` ở `5.2`) vào đầu GĐ3. |

*Kiểm tra bảo toàn tổng giờ:* Tổng dịch chuyển ròng = `0.0 h` → Tổng Demand cơ sở sau cân bằng vẫn bằng **`500.0 person-hours`**.

### 3.2. Bảng Demand vs. Capacity SAU Cân Bằng (Đã Kiểm Chứng Đạt `C10` & Chênh lệch `≤ 20%`)

| Thành viên (Vai trò) | GĐ1: Tuần 1–4<br>*Demand / Cap (%)* | GĐ2: Tuần 5–8<br>*Demand / Cap (%)* | GĐ3: Tuần 9–12<br>*Demand / Cap (%)* | Tổng Demand (h) | Tổng Cap (h) | Utilization tổng (%) | Đánh giá đạt chuẩn |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thị Như Ý** (`PM`) | 34.5 / 42.0 (`82.1%`) | 23.5 / 33.0 (`71.2%`) | 37.0 / 45.0 (`82.2%`) | **95.0** | 120.0 | **79.17%** | ✅ An toàn cả 3 GĐ |
| **Ngô Thị Thanh Vân** (`Data`) | 47.0 / 48.0 (`97.9%`) | 22.5 / 33.0 (`68.2%`) | 24.5 / 33.0 (`74.2%`) | **94.0** | 114.0 | **82.46%** | ✅ Hết quá tải GĐ1 |
| **Lê Việt Du** (`SymPy`) | 45.0 / 48.0 (`93.8%`) | 32.0 / 42.0 (`76.2%`) | 23.5 / 33.0 (`71.2%`) | **100.5** | 123.0 | **81.71%** | ✅ Hết quá tải GĐ1 |
| **Nguyễn Thị Diệu** (`ML/RL`) | 41.0 / 48.0 (`85.4%`) | 39.0 / 48.0 (`81.2%`) | 26.5 / 39.0 (`67.9%`) | **106.5** | 135.0 | **78.89%** | ✅ Hết quá tải GĐ2 |
| **Nguyễn Thị Hằng** (`QA/Scope`) | 40.0 / 48.0 (`83.3%`) | 29.0 / 42.0 (`69.0%`) | 35.0 / 48.0 (`72.9%`) | **104.0** | 138.0 | **75.36%** | ✅ Hết quá tải GĐ3 |
| **TỔNG CƠ SỞ (`21` gói Lõi + Ẩn + SPOF)** | **207.5 / 234.0 (`88.7%`)** | **146.0 / 198.0 (`73.7%`)** | **146.5 / 198.0 (`74.0%`)** | **500.0** | **630.0** | **79.37%** | ✅ **Đạt 4/4 ngưỡng `C10`** |
| **Quỹ dự phòng rủi ro (`15%`)** *(tách dòng riêng)* | — | — | — | **75.00** | — | `+11.90%` | ✅ Tách riêng đúng `C08` |
| **TỔNG CỘNG KỂ CẢ DỰ PHÒNG (`× 1.15`)** | — | — | — | **575.00** | **630.0** | **91.27%** | ✅ **Còn đệm `55.00 h` toàn nhóm** |

**Kết quả kiểm tra 4 điều kiện `C10` & chênh lệch giờ làm việc sau cân bằng:**
- **Điều kiện 1 (Không ai quá tải):** Mức cao nhất theo tổng 12 tuần là **82.46%** (Vân) và cao nhất theo từng giai đoạn là **97.9%** (Vân GĐ1), **93.8%** (Du GĐ1), **85.4%** (Diệu GĐ1) — **100% $\le 100\%$**.
- **Điều kiện 2 (Chênh lệch Utilization `≤ 20%`):** $\max(\text{Util}) - \min(\text{Util}) = 82.46\% - 75.36\% = \mathbf{7.10}$ điểm phần trăm ($\le 20\%$).
- **Điều kiện 3 (Chênh lệch giờ công tuyệt đối `≤ 20%`):** Người ít nhất (`Vân: 94.0 h`, chiếm `18.80%`) và nhiều nhất (`Diệu: 106.5 h`, chiếm `21.30%`) chênh nhau $(106.5 - 94.0)/94.0 = \mathbf{13.30\%} \le 20\%$ (tính theo max là $\mathbf{11.74\%} \le 20\%$; chênh lệch tỷ trọng phần trăm chỉ `2.50` điểm phần trăm).
- **Điều kiện 4 (Bao gồm 15% dự phòng):** $500.0 \times 1.15 = \mathbf{575.00\text{ h}} \le 630.0\text{ h}$ (còn dư **55.00 h** làm vùng an toàn cho cả nhóm).

### 3.3. Bảng phân bổ giờ công chi tiết sau cân bằng (Khớp 100% PERT `02` & GitHub Projects)

| Nhóm / Mã NV | Mã WBS / REQ | Tên hạng mục công việc (Sau cân bằng) | GĐ | Ý (`PM`) | Vân (`Data`) | Du (`SymPy`) | Diệu (`ML`) | Hằng (`QA`) | Tổng `E` (h) |
| :--- | :---: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `T-01` | `1.1` / — | Tổng quan, Mục tiêu SMART & Stakeholders *(giữ nguyên)* | GĐ1 | 4.0 | 0.5 | 0.5 | 0.5 | 2.5 | **8.0** |
| `T-02` | `1.2` / — | Tuyên bố phạm vi dự án *(giữ nguyên)* | GĐ1 | 2.0 | 4.0 | 0.5 | 0.5 | 0.5 | **7.5** |
| `T-03` | `1.3` / — | Phân rã WBS 3 cấp & Từ điển WBS *(giữ nguyên)* | GĐ1 | 2.0 | 0.5 | 2.5 | 2.5 | 0.5 | **8.0** |
| `T-04` | `1.4` / — | Ma trận RACI & Quy trình kiểm soát phạm vi *(giữ nguyên)* | GĐ1 | 2.0 | 0.5 | 0.5 | 0.5 | 4.5 | **8.0** |
| `T-05` | `2.1` / `REQ-01` | Thu thập & lọc dữ liệu Giải tích một biến ⚠️ | GĐ1 | 2.5 | 13.0 | 1.5 | 1.5 | 1.5 | **20.0** |
| `T-06` | `2.2` / `REQ-02` | Chuẩn hóa LaTeX (`\boxed{...}`) *(ĐC `L02`, `L03`)* | GĐ1 | 4.0 | 7.5 | 3.5 | 2.0 | 5.0 | **22.0** |
| `T-07` | `2.3` / `REQ-03` | Bộ sinh bài toán SymPy ⚠️ *(ĐC `L01`: tách 8.5h sang GĐ2)* | GĐ1–2 | 1.5 *(1.0+0.5)* | 13.5 *(5.0+8.5)* | 5.0 *(2.5+2.5)* | 1.0 *(0.5+0.5)* | 2.0 *(1.0+1.0)* | **23.0** |
| `T-09` | `3.1` / `REQ-07` | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ *(ĐC `L06`)* | GĐ1 | 1.5 | 2.5 | 7.0 | 2.0 | 4.5 | **17.5** |
| `T-10` | `3.2` / `REQ-08` | Bộ kiểm chứng tương đương (*Symbolic Verifier*) ⚠️ | GĐ1 | 2.0 | 3.0 | 8.0 | 2.0 | 5.0 | **20.0** |
| `T-11` | `3.3` / `REQ-09` | Giao diện gọi công cụ SymPy (*Tool-use*) *(ĐC `L05`)* | GĐ1 | 1.0 | 1.0 | 6.0 | 6.5 | 1.5 | **16.0** |
| `T-12` | `3.4` / `REQ-10` | Cô lập Sandbox & giới hạn tài nguyên ⚠️ *(ĐC `L05`)* | GĐ1 | 1.5 | 2.0 | 7.5 | 3.0 | 5.0 | **19.0** |
| `T-13` | `4.1` / `REQ-12` | Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | GĐ1 | 1.5 | 1.0 | 1.0 | 7.0 | 2.0 | **12.5** |
| `T-14` | `4.2` / `REQ-13` | Cold-start SFT (LoRA/QLoRA) ⚠️ *(ĐC `L07`: sớm 5.0h GĐ1)* | GĐ1–2 | 1.0 *(0.5+0.5)* | 1.5 | 1.5 | 13.0 *(5.0+8.0)* | 1.0 | **18.0** |
| `T-15` | `4.3` / `REQ-14` | Hàm phần thưởng đa thành phần *(ĐC `L08`)* | GĐ1–2 | 1.0 | 1.0 | 5.0 | 8.0 *(1.5+6.5)* | 0.5 | **15.5** |
| `T-16` | `4.4` / `REQ-15` | Huấn luyện RLVR (GRPO/PPO) ⚠️ *(ĐC `L09`)* | GĐ2 | 3.5 | 1.0 | 3.0 | 13.5 | 1.0 | **22.0** |
| `T-18` | `5.1` / `REQ-19` | Pipeline đánh giá tự động (`Pass@1`, `Tool Error`) | GĐ2 | 1.0 | 1.5 | 2.5 | 1.5 | 10.5 | **17.0** |
| `T-19` | `5.2` / `REQ-20` | Ablation Study (5 cấu hình) ⚠️ *(ĐC `L10`, `L14`)* | GĐ2–3 | 1.5 | 2.0 | 2.5 | 6.5 | 17.5 *(7.5+10.0)* | **30.0** |
| `T-20` | `5.3` / `REQ-21` | Phân tích định tính lỗi & Case Study *(ĐC `L11`, `L12`)* | GĐ3 | 2.5 | 5.0 | 4.5 | 3.5 | 8.5 | **24.0** |
| `T-21` | `6.1` / `REQ-22` | Tái lập & theo dõi thực nghiệm (`Config, Seed, Log`) *(ĐC `L09`)* | GĐ1–3 | 7.0 *(2.5+2.5+2.0)* | 3.0 *(0.5+1.5+1.0)* | 3.0 *(0.5+1.5+1.0)* | 3.0 *(0.5+1.5+1.0)* | 3.0 *(0.5+1.5+1.0)* | **19.0** |
| `T-23` | `7.1` / `REQ-26` | Tài liệu kỹ thuật & `README.md` *(ĐC `L11`, `L12`)* | GĐ3 | 7.0 | 5.0 | 4.0 | 3.5 | 2.5 | **22.0** |
| `T-24` | `7.2` / `REQ-27` | Báo cáo khoa học tổng kết & Slide bảo vệ *(ĐC `L13`)* | GĐ2–3 | 18.5 *(4.5+14.0)* | 5.5 | 5.5 | 5.5 | 6.0 | **41.0** |
| **Công việc ẩn** | — | `An-1` Họp tuần & Gate Review (3 GĐ) | GĐ1–3 | 10.5 *(3.5+3.5+3.5)* | 8.0 *(3.0+2.5+2.5)* | 8.0 *(3.0+2.5+2.5)* | 8.5 *(3.0+3.0+2.5)* | 9.0 *(3.0+3.0+3.0)* | **44.0** |
| **Công việc ẩn** | — | `An-2` Tích hợp `Verifier ↔ Reward ↔ Sandbox` & fix GPU *(ĐC `L08`)* | GĐ2 | 3.0 | 4.5 | 7.5 | 3.5 | 2.5 | **21.0** |
| **Công việc ẩn** | — | `An-3` Review chéo PR, tài liệu & cập nhật GitHub Projects | GĐ1–3 | 10.0 *(3.0+3.5+3.5)* | 2.0 *(0.5+0.5+1.0)* | 2.0 *(0.5+0.5+1.0)* | 2.0 *(0.5+0.5+1.0)* | 2.0 *(0.5+0.5+1.0)* | **18.0** |
| **Công việc ẩn** | — | `An-4` Tổng duyệt thuyết trình bảo vệ Tuần 12 | GĐ3 | 3.0 | 2.5 | 2.5 | 3.0 | 3.0 | **14.0** |
| **SPOF Backup** | — | `SPOF-K4/K5` Pair Work `K4` (Vân, Hằng GĐ1) & Tự học `K5` (Du GĐ2) *(ĐC `L04`)* | GĐ1–2 | 0.0 | 2.5 | 5.5 | 2.5 *(2.0+0.5)* | 2.5 | **13.0** |
| **TỔNG CƠ SỞ** | — | **21 gói `[LÕI]` + 4 nhóm Công việc ẩn + Giờ SPOF Backup** | **12 tuần** | **95.0** | **94.0** | **100.5** | **106.5** | **104.0** | **500.0** |

### 3.4. Khối lượng dự phòng có điều kiện (3 gói `[DỰ PHÒNG]` — Tách riêng khỏi đường cơ sở)

Theo quy tắc `C01` và `C10`, 3 gói `[DỰ PHÒNG]` chỉ được xem xét kích hoạt tại **Mốc 2 (Cuối Tuần 8)** khi RLVR lõi (`4.4`) đã hội tụ ổn định. Quỹ giờ dư tự nhiên toàn nhóm ở GĐ3 (Tuần 9–12) sau cân bằng là `198.0 - 146.5 = 51.5 h` *(Ý `8.0 h`, Vân `8.5 h`, Du `9.5 h`, Diệu `12.5 h`, Hằng `13.0 h`)*:

| Mã NV / WBS | Tên gói dự phòng | Nhân sự `A` / `R` | Ước lượng `E` dự kiến | Điều kiện kích hoạt tại Mốc 2 (qua CR Mức 2) |
| :--- | :--- | :--- | :---: | :--- |
| **`T-17` (`4.6` / `REQ-17`)** | RL đa lượt tương tác công cụ (*Multi-turn Tool RL*) | `A`: Diệu · `R`: Diệu, Du | **~13.0 h** *(Diệu 7.0h, Du 4.5h, Hằng 1.5h)* | **Ưu tiên số 1** nếu RLVR đơn lượt còn lỗi cú pháp lượt đầu làm `Pass@1` chưa đạt ngưỡng `+10–15%`. |
| **`T-08` (`2.4` / `REQ-04`)** | Tập kiểm thử song ngữ Anh–Việt ($\ge 200$ bài) | `A`: Vân · `R`: Vân, Hằng | **~10.0 h** *(Vân 4.0h, Hằng 4.5h, Ý 1.5h)* | Kích hoạt nếu `4.4` đạt KPI sớm và còn quỹ giờ của Vân (`8.5 h` dư GĐ3) + Hằng (`13.0 h` dư GĐ3). |
| **`T-22` (`6.2` / `REQ-23`)** | Giao diện Web Demo tương tác (Gradio / Streamlit) | `A`: Hằng · `R`: Hằng | **~12.0 h** *(Hằng 7.5h, Ý 3.0h, Du 1.5h)* | Chỉ làm bản nhẹ nội bộ nếu không kích hoạt đồng thời cả `T-17` và `T-08`. |

> **Giới hạn kiểm soát:** Tổng cả 3 gói là `~35.0 h < 51.5 h` quỹ dư GĐ3; tuy nhiên để tránh phân tán tải GPU/thời gian trước Code Freeze, tại Mốc 2 nhóm **chỉ kích hoạt tối đa 01–02 gói** thông qua phiếu **Change Request Mức 2**.

---

## Phần 4. Đánh Giá Skill Gap, SPOF và Rủi Ro Các Gói Bất Định Cao

### 4.1. Phương án khắc phục Skill Gap & Single Point of Failure (`C11`)

Đối chiếu với Ma trận kỹ năng (`K1`–`K7`) trong [01_co_cau_va_nang_luc_nguon_luc.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md), dự án có **2 điểm nghẽn nhân sự (SPOF)** cần xử lý bắt buộc:

| Kỹ năng | Yêu cầu gói việc | Người đạt chuẩn hiện tại | Mức rủi ro | Phương án khắc phục cụ thể (đã cộng giờ vào Bảng 3.3) |
| :--- | :---: | :--- | :---: | :--- |
| **`K4` — Tính toán ký hiệu (`SymPy`, `latex2sympy2`) & Sandbox cô lập** | `>= 4` | Chỉ **Lê Việt Du** (`4`); Vân (`3`), Hằng (`3`), Ý (`2`), Diệu (`2`) | **SPOF** | 1. **Pair Work bắt buộc trước Mốc 1:** Du làm cặp cùng **Hằng** và **Vân** (đều ở mức `3`) ở các gói `3.2` (*Symbolic Verifier*) và `3.4` (*Sandbox*) để nâng năng lực người *backup* lên mức `4`.<br>2. **Tài liệu hóa sớm:** Viết docstring và hướng dẫn cấu trúc `Verifier/Sandbox` ngay trong Tuần 4 để tích hợp vào `7.1` (`README.md`). |
| **`K5` — Fine-tune LLM (`LoRA/QLoRA`), Reward Function & RLVR (`GRPO/PPO`)** | `>= 4` | Chỉ **Nguyễn Thị Diệu** (`4`); 4 thành viên còn lại ở mức `2` | **Skill Gap + SPOF** | 1. **Chỉ định Backup có nền Python tốt nhất:** Chọn **Lê Việt Du** (`K2=4`) làm người *backup* chính cho `K5`, cấp **5.5 h tự học có hướng dẫn** (chạy thử notebook `TRL/GRPO` + đọc config của Diệu trước khi vào `4.4`).<br>2. **Đồng thực thi đúng RACI:** Du tham gia giữ `R` trực tiếp ở `4.3` (*Reward Function*) và `An-2` (*Tích hợp*).<br>3. **Chính sách bàn giao checkpoint/config:** Mọi lần chạy SFT/RLVR phải lưu config YAML, seed và checkpoint lên Drive/HF Hub để *backup* có thể chạy tiếp ngay nếu Diệu bận lịch thi. |

### 4.2. Biện pháp giảm thiểu cho 7 gói công việc có độ bất định cao (`C06`)

Theo tiêu chí cảnh báo trong `04_checklist_kiem_tra_uoc_luong.md` (`σ ≥ 2.0 h` hoặc `(P − O)/E ≥ 0.8`), nhóm thiết lập kế hoạch kiểm soát cho **7 gói rủi ro cao (⚠️)**:

| Mã WBS | Gói công việc | Nguồn bất định chính | Biện pháp giảm thiểu & Kế hoạch dự phòng |
| :-: | :--- | :--- | :--- |
| **`4.4`** | Huấn luyện RLVR (`GRPO/PPO`) | Reward hội tụ chậm/dao động, *reward hacking*, OOM VRAM | - Dùng LoRA/QLoRA + *gradient checkpointing*, test trước trên batch nhỏ (100 mẫu) để đo tốc độ bước/giây.<br>- Tách log *Reward* thành phần (`Outcome` vs `Format`) trên W&B/TB để phát hiện *reward hacking* sớm; luôn lưu checkpoint định kỳ. |
| **`4.2`** | Cold-start SFT | Chất lượng dữ liệu định dạng `<sympy>` / tool-call không đồng nhất | - Viết script validator kiểm tra 100% mẫu SFT qua parser `3.3` trước khi train; kéo sớm khâu chuẩn bị dữ liệu sang cuối Tuần 4 (`ĐC L07`). |
| **`5.2`** | Ablation Study (5 cấu hình) | Phụ thuộc thời gian hoàn thành `4.4` và hạn mức giờ GPU | - Khóa danh sách 5 cấu hình từ Tuần 7; chạy trước cấu hình Baseline & SFT ngay Tuần 8 (`ĐC L10`); ưu tiên đánh giá trên tập test cố định trước khi mở rộng. |
| **`3.4`** | Sandbox & giới hạn tài nguyên | Vòng lặp vô hạn, tràn RAM, khác biệt hành vi tiến trình Windows/Linux | - Chuẩn hóa chạy Sandbox qua `subprocess` / `multiprocessing` cô lập trên cùng HĐH Linux của môi trường GPU; khóa cứng `timeout = 2–5s` và chặn `os`/`sys`/`subprocess` bên trong mã LLM sinh. |
| **`3.2`** | Symbolic Verifier | Nhiều biến thể viết LaTeX tương đương gây *false negative* | - Kết hợp rút gọn biểu thức ký hiệu (`sympy.simplify`) với kiểm tra giá trị số tại nhiều điểm ngẫu nhiên; lập bộ test hồi quy cho các dạng phân số, căn, hằng số tích phân `+ C`. |
| **`2.1`**, **`2.3`** | Thu thập dữ liệu & Bộ sinh SymPy | Dữ liệu Giải tích mở khan hiếm (`MATH` thiếu mục Calculus riêng) | - Đặt bộ sinh SymPy (`2.3`, $\ge 3.000$ mẫu) làm nguồn huấn luyện chủ lực cho Tích phân, Giới hạn, Chuỗi, PTVP cấp 1; tập `test` ưu tiên bài toán thật đã chuẩn hóa và khử trùng hoàn toàn với tập sinh. |

---

## Phần 5. Đánh Giá Tính Khả Thi Dữ Liệu, Hạ Tầng GPU và Đồng Bộ GitHub Projects

### 5.1. Đánh giá tính khả thi dữ liệu, phần cứng/Cloud và chi phí (`C12`)

1. **Khả thi nguồn dữ liệu Giải tích (`D1`):**
   - Khảo sát thực tế cho thấy bộ `MATH` không có chủ đề *Calculus* riêng (gần nhất là *Precalculus*), còn module calculus của `DeepMind Mathematics` chủ yếu là bài đạo hàm. Vì vậy, kết hợp lọc từ nguồn công khai với **bộ sinh SymPy (`2.3` / `REQ-03`, $\ge 3.000$ mẫu)** là hoàn toàn khả thi và đảm bảo độ phủ đủ 4 nhóm chủ đề In-Scope.
   - Rủi ro đánh giá lệch (*synthetic bias*) được kiểm soát bằng quy tắc: tập `test` ưu tiên các bài toán chuẩn từ nguồn thật/đã hiệu đính và kiểm tra loại trùng tuyệt đối với dữ liệu sinh.
2. **Khả thi hạ tầng tính toán (GPU & Lưu trữ):**
   - **Phân tách vai trò phần cứng:** 5 laptop cá nhân (RAM 8–16 GB) chỉ xử lý code, dữ liệu, unit test và tài liệu; không chạy fine-tune local.
   - **Cụm 1–2 GPU (VRAM 24GB–80GB):** Hoàn toàn đáp ứng được mô hình **3B–7B** khi dùng **QLoRA (4-bit) / LoRA + gradient checkpointing + vLLM** cho sinh mẫu RLVR.
   - **Dự phòng miễn phí khi quá tải Lab/Server:** Tận dụng **Kaggle GPU (30 giờ/tuần/tài khoản)** và **Google Colab** để chạy test pipeline, Cold-start SFT hoặc đánh giá tách batch cho `5.1`/`5.2`, kết hợp lưu checkpoint định kỳ lên Google Drive / HuggingFace Hub (`50–100 GB`).
3. **Khả thi chi phí & bản quyền (`0đ` phần mềm):**
   - 100% mô hình nền (`Qwen2.5-Math` / `Llama-3` 3B–7B), thư viện (`PyTorch`, `TRL`/`veRL`, `SymPy`, `latex2sympy2`) và công cụ theo dõi (`W&B Academic`/`TensorBoard`) đều là mã nguồn mở, **0 VNĐ phí bản quyền**, không dùng API LLM thương mại trả phí cho lõi RLVR. Phần dự toán quy đổi giờ công và ngân sách thuê GPU dự phòng + 15% dự phòng được chi tiết hóa ở `05_du_toan_chi_phi_va_ha_tang.md`.

### 5.2. Kế hoạch đồng bộ kết quả sau cân bằng lên GitHub Projects (`C13`)

Sau khi nhóm rà soát chéo số liệu giữa tệp `02` (PERT) và tệp `03` này, **Nguyễn Thị Như Ý (`PM`)** và **Nguyễn Thị Hằng (`QA`)** cập nhật trực tiếp lên **GitHub Projects** của nhóm theo quy tắc:
1. **Trường `Estimate`:** Điền đúng giá trị tổng `E` (giờ, làm tròn 1 chữ số) của từng nhiệm vụ `T-01`–`T-24` theo Bảng 3.3 (không cộng phần công việc ẩn chung vào thẻ nhiệm vụ để tránh trùng lặp, công việc ẩn theo dõi qua thẻ/mốc tuần).
2. **Trường `Start Date` / `Target Date`:** Điều chỉnh khớp với **lịch sau cân bằng**:
   - Đánh dấu sớm `T-14` (cuối Tuần 4) và `T-19` (từ Tuần 8); kéo phần mở rộng `T-07` sang đầu Tuần 5.
   - Gắn Milestone đúng **Mốc 1 (cuối Tuần 4)**, **Mốc 2 (cuối Tuần 8)**, **Mốc 3 / Code Freeze (cuối Tuần 11)** và **Bảo vệ (Tuần 12)**.
3. **3 Issues `[DỰ PHÒNG]` (`T-08`, `T-17`, `T-22`):** Gắn nhãn `Dự phòng` (*Backlog / Conditional*), đặt ngày bắt đầu dự kiến từ **Tuần 9** và chỉ kéo vào *In Progress* nếu có quyết định tại Mốc 2.
