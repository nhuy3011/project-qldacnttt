# 03. Đánh Giá Khả Thi và Cân Bằng Nguồn Lực (Resource Evaluation & Leveling)

- **Thuộc nhiệm vụ:** `TASK 03 — Ước lượng nguồn lực và Đánh giá nguồn lực dự án NCKH`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Người phụ trách chính:** Ngô Thị Thanh Vân (`Data / BA`) — phối hợp rà soát: Nguyễn Thị Như Ý (`PM`), Lê Việt Du (`SymPy`), Nguyễn Thị Diệu (`ML/RL`), Nguyễn Thị Hằng (`QA/Scope`)
- **Tài liệu đầu vào tham chiếu:**
  - [01_co_cau_va_nang_luc_nguon_luc.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md) (Cơ cấu RBS, Skill Matrix `K1`–`K7`, Quỹ giờ khả dụng `468.0 h` với `Focus Factor = 0.75`)
  - [04_checklist_kiem_tra_uoc_luong.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/04_checklist_kiem_tra_uoc_luong.md) (Checklist 15 tiêu chí `C01`–`C15`)
  - [03_wbs_phan_ra_cong_viec.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md) & [04_raci_va_kiem_soat_pham_vi.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md)
  - [01_phan_tich_va_liet_ke_nhiem_vu.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/02-anh-xa-github-projects/01_phan_tich_va_liet_ke_nhiem_vu.md) (24 nhiệm vụ `T-01`–`T-24` & Milestones)
  - Các tệp đồng bộ cùng thư mục: `02_bang_uoc_luong_pert_wbs.md` *(đối chiếu PERT `O, M, P, E, σ`)* và `05_du_toan_chi_phi_va_ha_tang.md` *(đối chiếu giờ GPU & ngân sách)*

> **Ghi chú đồng bộ số liệu:** Tại thời điểm lập tài liệu này, `02_bang_uoc_luong_pert_wbs.md` và `05_du_toan_chi_phi_va_ha_tang.md` đang trong quá trình hoàn thiện chi tiết. Do đó, các bảng phân bổ giờ công kỳ vọng (`E`) trong tài liệu này được xây dựng dựa trên đường cơ sở `468.0 person-hours` của tệp `01` và các yêu cầu ràng buộc `C01`–`C15` của tệp `04` để làm chuẩn đối chiếu hai chiều khi khóa bảng PERT `02` và cập nhật GitHub Projects (`C13`).

---

## Phần 1. Cơ Sở Đánh Giá và Tiêu Chí Nghiệm Thu Nguồn Lực

### 1.1. Nguồn cung (Capacity) và Cấu trúc nguồn cầu (Demand)

1. **Tổng công suất khả dụng (Capacity — từ tệp `01`):**
   - Áp dụng `Focus Factor = 0.75` trên tổng `624.0` giờ danh nghĩa (đã trừ lịch học chính khóa, lịch thi giữa kỳ/cuối kỳ và việc cá nhân):
   - **Tổng quỹ giờ khả dụng toàn nhóm:** **`468.0 person-hours`** trong 12 tuần, phân bổ theo 3 giai đoạn:
     - **Giai đoạn 1 (Tuần 1–4):** `174.0 h` *(Ý `30.0`, Vân `36.0`, Du `36.0`, Diệu `36.0`, Hằng `36.0`)*
     - **Giai đoạn 2 (Tuần 5–8):** `144.0 h` *(Ý `24.0`, Vân `24.0`, Du `30.0`, Diệu `36.0`, Hằng `30.0`)*
     - **Giai đoạn 3 (Tuần 9–12):** `150.0 h` *(Ý `36.0`, Vân `24.0`, Du `24.0`, Diệu `30.0`, Hằng `36.0`)*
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
3. **An toàn dự phòng cấp toàn nhóm:** $\sum E_{\text{lõi}} \times 1.15 \le 468.0\text{ h}$ (tức tổng Demand cơ sở $\sum E_{\text{lõi}} \le 406.95\text{ h}$).
4. **Không còn SPOF không kiểm soát:** Các kỹ năng yêu cầu $\ge 4$ (`K4`, `K5`) phải có nhân sự *backup* và quỹ giờ chuyển giao/tự học cộng sẵn vào Demand.

---

## Phần 2. Đánh Giá Tải Nguồn Lực Trước Khi Cân Bằng (Baseline Initial Load)

Khi gán giờ công kỳ vọng `E` trực tiếp theo vai trò chính (`A/R` mặc định ở [04_raci_va_kiem_soat_pham_vi.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md)) và đặt toàn bộ nhiệm vụ đúng vào khung tuần danh nghĩa, tổng nhu cầu giờ công cơ sở là **`385.0 person-hours`** *(chưa gồm 15% dự phòng)*, nhưng phân bố **lệch mạnh** theo giai đoạn:

### 2.1. Bảng Demand vs. Capacity trước cân bằng (Theo thành viên & giai đoạn)

| Thành viên (Vai trò) | GĐ1: Tuần 1–4<br>*Demand / Cap (%)* | GĐ2: Tuần 5–8<br>*Demand / Cap (%)* | GĐ3: Tuần 9–12<br>*Demand / Cap (%)* | Tổng Demand (h) | Tổng Cap (h) | Utilization tổng (%) | Tình trạng ban đầu |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thị Như Ý** (`PM`) | 20.5 / 30.0 (`68.3%`) | 9.5 / 24.0 (`39.6%`) | 32.5 / 36.0 (`90.3%`) | 62.5 | 90.0 | **69.44%** | Thấp tải ở GĐ2; dồn cuối kỳ |
| **Ngô Thị Thanh Vân** (`Data`) | **38.0 / 36.0 (`105.6%`)** ⚠️ | 9.5 / 24.0 (`39.6%`) | 16.5 / 24.0 (`68.8%`) | 64.0 | 84.0 | **76.19%** | **Quá tải GĐ1**; dư nhiều GĐ2 |
| **Lê Việt Du** (`SymPy`) | **40.0 / 36.0 (`111.1%`)** ⚠️ | 19.5 / 30.0 (`65.0%`) | 17.5 / 24.0 (`72.9%`) | 77.0 | 90.0 | **85.56%** | **Quá tải GĐ1** (Mốc 1 + học `K5`) |
| **Nguyễn Thị Diệu** (`ML/RL`) | 27.5 / 36.0 (`76.4%`) | **40.5 / 36.0 (`112.5%`)** ⚠️ | 25.0 / 30.0 (`83.3%`) | 93.0 | 102.0 | **91.18%** | **Quá tải nặng GĐ2** (đường găng RLVR) |
| **Nguyễn Thị Hằng** (`QA/Scope`) | 28.0 / 36.0 (`77.8%`) | 22.5 / 30.0 (`75.0%`) | **38.0 / 36.0 (`105.6%`)** ⚠️ | 88.5 | 102.0 | **86.76%** | **Quá tải GĐ3** (Ablation + Error + Docs) |
| **TOÀN NHÓM** | **154.0 / 174.0 (`88.5%`)** | **101.5 / 144.0 (`70.5%`)** | **129.5 / 150.0 (`86.3%`)** | **385.0** | **468.0** | **82.26%** | **Chênh lệch `21.73%` (> 20%) & 4 điểm quá tải cục bộ** |

### 2.2. Chẩn đoán 5 điểm nghẽn trước cân bằng

1. **Quá tải GĐ1 của Vân (`105.6%`) và Du (`111.1%`):** Toàn bộ khối lượng tạo dữ liệu `D1` (`2.1`–`2.3`) và cầu nối SymPy `D2` (`3.1`–`3.4`) cùng chạy dồn vào Tuần 2–4 để kịp Mốc 1, cộng thêm giờ tự học `K5` của Du khiến cả hai vượt quỹ giờ Tuần 1–4.
2. **Quá tải GĐ2 của Diệu (`112.5%`):** Trùng kỳ thi giữa kỳ nhưng Diệu gánh đồng thời Cold-start SFT (`4.2`), Reward Function (`4.3`), RLVR (`4.4`) và xử lý lỗi tích hợp GPU (`An-2`), dẫn đến vượt ngưỡng `36.0 h` tới `4.5 h`.
3. **Quá tải GĐ3 của Hằng (`105.6%`):** Gói Ablation Study 5 cấu hình (`5.2`), phân tích lỗi (`5.3`) cùng việc viết tài liệu (`7.1`, `7.2`) dồn vào Tuần 9–11 trước Code Freeze.
4. **Lệch pha công suất ở GĐ2:** Trong khi Diệu quá tải ở GĐ2, Ý (`39.6%`) và Vân (`39.6%`) lại có quỹ giờ rảnh rất lớn ngay sau khi hoàn tất Mốc 0 và Mốc 1.
5. **Vi phạm ngưỡng chênh lệch `C10`:** $\max(\text{Util}) - \min(\text{Util}) = 91.18\% - 69.44\% = \mathbf{21.74\%} > 20\%$.

---

## Phần 3. Phương Án Cân Bằng Nguồn Lực (Resource Leveling & Smoothing)

Nhóm áp dụng kết hợp **Resource Leveling** *(chuyển phần thực thi `R` trong phạm vi RACI cho người có kỹ năng `>= 3` còn dư tải)* và **Resource Smoothing** *(kéo sớm hoặc dời tác vụ phụ trong độ trễ cho phép — float — mà không làm trễ các cổng Mốc 1, Mốc 2, Code Freeze Tuần 11)*. **Tổng giờ công cơ sở giữ nguyên `385.0 h`** (không cắt giảm phạm vi lõi).

### 3.1. Bảng 12 hành động điều chuyển cân bằng tải (Zero-sum Transfers)

| Mã ĐC | Chuyển từ (Thành viên / GĐ) | Chuyển sang (Thành viên / GĐ) | Giờ (h) | Gói WBS / Nhiệm vụ tác động | Cơ chế & Căn cứ RACI / Kỹ năng (`K1`–`K7`) |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **`L01`** | Vân — GĐ1 | Vân — GĐ2 | **2.0** | `2.3` (`T-07` — Bộ sinh SymPy) | **Smoothing:** Chốt đủ mẫu tối thiểu & tách tập test tại Mốc 1; dời 2.0 h sinh bổ sung biến thể nâng cao phục vụ RLVR sang đầu Tuần 5 (GĐ2). |
| **`L02`** | Vân — GĐ1 | Ý — GĐ1 | **2.5** | `2.2` (`T-06`) & rà soát `D1` | **Leveling:** Ý (`K2=3, K3=3`) hỗ trợ viết script kiểm tra trùng lặp/data leakage cho `train/val/test` và rà soát format LaTeX. |
| **`L03`** | Vân — GĐ1 | Hằng — GĐ1 | **2.5** | `2.2` (`T-06` — Chuẩn hóa LaTeX) | **Leveling:** Hằng đã giữ `R` ở `2.2` trong RACI (`K3=3`), chia sẻ kiểm thử tỷ lệ parse LaTeX `> 95%`. |
| **`L04`** | Du — GĐ1 | Du — GĐ2 | **4.0** | `SPOF-K5` (Tự học backup `RLVR`) | **Smoothing:** Dời 4.0 h thực hành pipeline `TRL/veRL` của Du sang đầu Tuần 5 (song song `4.2` SFT), vẫn kịp trước khi chạy RLVR `4.4` (Tuần 6–8). |
| **`L05`** | Du — GĐ1 | Hằng — GĐ1 | **3.0** | `3.1` (`T-09`), `3.4` (`T-12`) | **Leveling:** Hằng giữ `R` ở `3.1`, `3.2`, `3.4` trong RACI (`K2=3, K4=3`), đảm nhận thêm viết bộ unit test cho parser & timeout Sandbox. |
| **`L06`** | Diệu — GĐ2 | Diệu — GĐ1 | **3.5** | `4.2` (`T-14` — Cold-start SFT) | **Smoothing:** Kéo sớm 3.5 h chuẩn bị dữ liệu prompt tool-call & cấu hình LoRA sang cuối Tuần 4 (GĐ1) khi Diệu mới dùng `76.4%` quỹ giờ. |
| **`L07`** | Diệu — GĐ2 | Du — GĐ2 | **2.0** | `4.3` (`T-15`) & `An-2` (Tích hợp) | **Leveling:** Du giữ `R` ở `4.3` trong RACI (`K2=4, K4=4`), nhận thêm kiểm thử tích hợp `Reward Function ↔ SymPy Verifier` theo batch. |
| **`L08`** | Diệu — GĐ2 | Ý — GĐ2 | **2.5** | `6.1` (`T-21`) & hỗ trợ log `4.4` | **Leveling:** Ý giữ `A` ở `6.1` (`K7=4`), thiết lập sẵn cấu hình YAML, script log W&B/TensorBoard và giám sát run giúp Diệu tập trung tune RLVR. |
| **`L09`** | Hằng — GĐ3 | Hằng — GĐ2 | **3.0** | `5.2` (`T-19` — Ablation Study) | **Smoothing:** Kéo sớm khâu viết script tổng hợp bảng đối chứng 5 cấu hình & chạy trước cấu hình Baseline/SFT sang Tuần 8 (GĐ2). |
| **`L10`** | Hằng — GĐ3 | Vân — GĐ3 | **4.5** | `5.3` (`T-20`) & `7.1` (`T-23`) | **Leveling:** Vân giữ `R` ở `5.3` & `7.1` trong RACI, phụ trách phân tích nhóm lỗi dữ liệu/LaTeX và viết phần tài liệu chuẩn bị dữ liệu. |
| **`L11`** | Hằng — GĐ3 | Du — GĐ3 | **2.5** | `5.3` (`T-20`) & `7.1` (`T-23`) | **Leveling:** Du giữ `R` ở `5.3` & `7.1` trong RACI, phụ trách phân tích lỗi tool-call/timeout và tài liệu hóa kiến trúc Sandbox. |
| **`L12`** | Ý — GĐ3 | Ý — GĐ2 | **3.5** | `7.2` (`T-24` — Báo cáo khoa học) | **Smoothing:** Soạn trước khung báo cáo, chương Cơ sở lý thuyết & Phương pháp (RLVR + SymPy) ngay trong Tuần 7–8 (GĐ2) để giảm áp lực trước Code Freeze. |

*Kiểm tra bảo toàn tổng giờ:* Tổng dịch chuyển ròng = `0.0 h` → Tổng Demand cơ sở sau cân bằng vẫn bằng **`385.0 person-hours`**.

### 3.2. Bảng Demand vs. Capacity SAU Cân Bằng (Đã Kiểm Chứng Đạt `C10`)

| Thành viên (Vai trò) | GĐ1: Tuần 1–4<br>*Demand / Cap (%)* | GĐ2: Tuần 5–8<br>*Demand / Cap (%)* | GĐ3: Tuần 9–12<br>*Demand / Cap (%)* | Tổng Demand (h) | Tổng Cap (h) | Utilization tổng (%) | Đánh giá đạt chuẩn |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thị Như Ý** (`PM`) | 23.0 / 30.0 (`76.7%`) | 15.5 / 24.0 (`64.6%`) | 29.0 / 36.0 (`80.6%`) | **67.5** | 90.0 | **75.00%** | ✅ An toàn, đều cả 3 GĐ |
| **Ngô Thị Thanh Vân** (`Data`) | 31.0 / 36.0 (`86.1%`) | 11.5 / 24.0 (`47.9%`) | 21.0 / 24.0 (`87.5%`) | **63.5** | 84.0 | **75.60%** | ✅ Hết quá tải GĐ1 |
| **Lê Việt Du** (`SymPy`) | 33.0 / 36.0 (`91.7%`) | 25.5 / 30.0 (`85.0%`) | 20.0 / 24.0 (`83.3%`) | **78.5** | 90.0 | **87.22%** | ✅ Hết quá tải GĐ1 |
| **Nguyễn Thị Diệu** (`ML/RL`) | 31.0 / 36.0 (`86.1%`) | 32.5 / 36.0 (`90.3%`) | 25.0 / 30.0 (`83.3%`) | **88.5** | 102.0 | **86.76%** | ✅ Hết quá tải GĐ2 |
| **Nguyễn Thị Hằng** (`QA/Scope`) | 33.5 / 36.0 (`93.1%`) | 25.5 / 30.0 (`85.0%`) | 28.0 / 36.0 (`77.8%`) | **87.0** | 102.0 | **85.29%** | ✅ Hết quá tải GĐ3 |
| **TỔNG CƠ SỞ (`21` gói Lõi + Ẩn + SPOF)** | **151.5 / 174.0 (`87.1%`)** | **110.5 / 144.0 (`76.7%`)** | **123.0 / 150.0 (`82.0%`)** | **385.0** | **468.0** | **82.26%** | ✅ **Đạt 4/4 ngưỡng `C10`** |
| **Quỹ dự phòng rủi ro (`15%`)** *(tách dòng riêng)* | 22.73 | 16.57 | 18.45 | **57.75** | — | `+12.34%` | ✅ Tách riêng đúng `C08` |
| **TỔNG CỘNG KỂ CẢ DỰ PHÒNG (`× 1.15`)** | **174.23 / 174.0** | **127.07 / 144.0** | **141.45 / 150.0** | **442.75** | **468.0** | **94.60%** | ✅ **Còn đệm `25.25 h` toàn nhóm** |

**Kết quả kiểm tra 4 điều kiện `C10` sau cân bằng:**
- **Điều kiện 1 (Không ai quá tải):** Mức cao nhất theo tổng 12 tuần là **87.22%** (Du) và cao nhất theo giai đoạn là **93.1%** (Hằng GĐ1), **91.7%** (Du GĐ1), **90.3%** (Diệu GĐ2) — **100% $\le 100\%$**.
- **Điều kiện 2 (Chênh lệch tải hợp lý):** $\max(\text{Util}) - \min(\text{Util}) = 87.22\% - 75.00\% = \mathbf{12.22}$ điểm phần trăm ($\le 20\%$).
- **Điều kiện 3 (Bao gồm 15% dự phòng):** $385.0 \times 1.15 = \mathbf{442.75\text{ h}} \le 468.0\text{ h}$ (còn dư **25.25 h** làm vùng an toàn cho cả nhóm; phần dư lớn ở GĐ2 giúp bù cho GĐ1 nếu rủi ro Mốc 1 kích hoạt).
- **Điều kiện 4 (Đều theo giai đoạn):** Tỷ lệ tải chung toàn nhóm ở GĐ1 = `87.1%`, GĐ2 = `76.7%`, GĐ3 = `82.0%`, không còn hiện tượng dồn ứ vượt ngưỡng ở bất kỳ cá nhân nào.

### 3.3. Bảng phân bổ giờ công chi tiết sau cân bằng (Để đối chiếu với PERT `02` & GitHub Projects)

| Nhóm / Mã NV | Mã WBS / REQ | Tên hạng mục công việc (Sau cân bằng) | GĐ | Ý (`PM`) | Vân (`Data`) | Du (`SymPy`) | Diệu (`ML`) | Hằng (`QA`) | Tổng `E` (h) |
| :--- | :---: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `T-01` | `1.1` / — | Tổng quan, Mục tiêu SMART & Stakeholders | GĐ1 | 4.0 | 0.5 | 0.5 | 0.5 | 2.5 | **8.0** |
| `T-02` | `1.2` / — | Tuyên bố phạm vi dự án | GĐ1 | 2.0 | 4.0 | 0.5 | 0.5 | 0.5 | **7.5** |
| `T-03` | `1.3` / — | Phân rã WBS 3 cấp & Từ điển WBS | GĐ1 | 2.0 | 0.5 | 2.5 | 2.5 | 0.5 | **8.0** |
| `T-04` | `1.4` / — | Ma trận RACI & Quy trình kiểm soát phạm vi | GĐ1 | 2.0 | 0.5 | 0.5 | 0.5 | 4.5 | **8.0** |
| `T-05` | `2.1` / `REQ-01` | Thu thập & lọc dữ liệu Giải tích một biến ⚠️ | GĐ1 | 0.5 | 9.0 | 0.5 | 0.5 | 0.5 | **11.0** |
| `T-06` | `2.2` / `REQ-02` | Chuẩn hóa LaTeX (`\boxed{...}`) *(ĐC `L02`, `L03`)* | GĐ1 | 2.0 | 4.0 | 2.5 | 0.5 | 4.0 | **13.0** |
| `T-07` | `2.3` / `REQ-03` | Bộ sinh bài toán SymPy ⚠️ *(ĐC `L01`: tách 3h sang GĐ2)* | GĐ1–2 | 0.5 | 7.5 *(4.5+3.0)* | 3.0 | 0.5 | 0.5 | **12.0** |
| `T-09` | `3.1` / `REQ-07` | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ *(ĐC `L05`)* | GĐ1 | 0.5 | 0.5 | 4.0 | 0.5 | 4.5 | **10.0** |
| `T-10` | `3.2` / `REQ-08` | Bộ kiểm chứng tương đương (*Symbolic Verifier*) ⚠️ | GĐ1 | 0.5 | 0.5 | 6.0 | 0.5 | 3.0 | **10.5** |
| `T-11` | `3.3` / `REQ-09` | Giao diện gọi công cụ SymPy (*Tool-use*) | GĐ1 | 0.5 | 0.5 | 4.5 | 2.5 | 0.5 | **8.5** |
| `T-12` | `3.4` / `REQ-10` | Cô lập Sandbox & giới hạn tài nguyên ⚠️ *(ĐC `L05`)* | GĐ1 | 0.5 | 0.5 | 3.5 | 0.5 | 4.0 | **9.0** |
| `T-13` | `4.1` / `REQ-12` | Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | GĐ1 | 0.5 | 0.5 | 0.5 | 7.5 | 3.0 | **12.0** |
| `T-14` | `4.2` / `REQ-13` | Cold-start SFT (LoRA/QLoRA) ⚠️ *(ĐC `L06`: sớm 3.5h GĐ1)* | GĐ1–2 | 0.5 | 1.0 | 1.0 | 13.0 *(6.5+6.5)* | 1.0 | **16.5** |
| `T-15` | `4.3` / `REQ-14` | Hàm phần thưởng đa thành phần *(ĐC `L07`)* | GĐ1–2 | 0.5 | 0.5 | 6.0 *(1.0+5.0)* | 8.0 *(2.5+5.5)* | 1.0 | **16.0** |
| `T-16` | `4.4` / `REQ-15` | Huấn luyện RLVR (GRPO/PPO) ⚠️ *(ĐC `L08`)* | GĐ2 | 2.5 | 0.5 | 3.0 | 12.5 | 1.0 | **19.5** |
| `T-18` | `5.1` / `REQ-19` | Pipeline đánh giá tự động (`Pass@1`, `Tool Error`) | GĐ2 | 0.5 | 1.0 | 1.5 | 1.5 | 10.5 | **15.0** |
| `T-19` | `5.2` / `REQ-20` | Ablation Study (5 cấu hình) ⚠️ *(ĐC `L09`: sớm 3h GĐ2)* | GĐ2–3 | 1.0 | 1.0 | 1.5 | 7.0 | 14.5 *(6.5+8.0)* | **25.0** |
| `T-20` | `5.3` / `REQ-21` | Phân tích định tính lỗi & Case Study *(ĐC `L10`, `L11`)* | GĐ3 | 1.0 | 4.5 | 4.0 | 3.5 | 7.0 | **20.0** |
| `T-21` | `6.1` / `REQ-22` | Tái lập & theo dõi thực nghiệm (`Config, Seed, Log`) *(ĐC `L08`)* | GĐ1–3 | 6.0 *(2+2+2)* | 2.5 | 2.5 | 2.5 | 2.5 | **16.0** |
| `T-23` | `7.1` / `REQ-26` | Tài liệu kỹ thuật & `README.md` *(ĐC `L10`, `L11`)* | GĐ3 | 5.0 | 4.5 | 4.0 | 3.5 | 2.5 | **19.5** |
| `T-24` | `7.2` / `REQ-27` | Báo cáo khoa học tổng kết & Slide bảo vệ *(ĐC `L12`)* | GĐ2–3 | 16.5 *(3.5+13)* | 5.5 | 5.0 | 5.5 | 5.0 | **37.5** |
| **Công việc ẩn** | — | `An-1` Họp tuần & Gate Review (3 GĐ) | GĐ1–3 | 8.0 | 6.5 | 6.5 | 6.5 | 6.5 | **34.0** |
| **Công việc ẩn** | — | `An-2` Tích hợp `Verifier ↔ Reward ↔ Sandbox` & fix GPU *(ĐC `L07`)* | GĐ2 | 1.0 | 2.0 | 7.5 | 3.0 | 2.0 | **15.5** |
| **Công việc ẩn** | — | `An-3` Review chéo PR, tài liệu & cập nhật GitHub Projects | GĐ1–3 | 7.5 | 1.5 | 1.5 | 1.5 | 1.5 | **13.5** |
| **Công việc ẩn** | — | `An-4` Tổng duyệt thuyết trình bảo vệ Tuần 12 | GĐ3 | 2.0 | 2.0 | 2.0 | 2.0 | 2.0 | **10.0** |
| **SPOF Backup** | — | `SPOF-K4/K5` Pair Work `K4` (Vân, Hằng GĐ1) & Tự học `K5` (Du GĐ2) *(ĐC `L04`)* | GĐ1–2 | 0.0 | 2.0 | 4.0 | 1.5 | 2.0 | **9.5** |
| **TỔNG CƠ SỞ** | — | **21 gói `[LÕI]` + 4 nhóm Công việc ẩn + Giờ SPOF Backup** | **12 tuần** | **67.5** | **63.5** | **78.5** | **88.5** | **87.0** | **385.0** |

### 3.4. Khối lượng dự phòng có điều kiện (3 gói `[DỰ PHÒNG]` — Tách riêng khỏi đường cơ sở)

Theo quy tắc `C01` và `C10`, 3 gói `[DỰ PHÒNG]` chỉ được xem xét kích hoạt tại **Mốc 2 (Cuối Tuần 8)** khi RLVR lõi (`4.4`) đã hội tụ ổn định. Quỹ giờ dư tự nhiên toàn nhóm ở GĐ3 (Tuần 9–12) sau cân bằng là `150.0 - 123.0 = 27.0 h` *(Ý `7.0 h`, Vân `3.0 h`, Du `4.0 h`, Diệu `5.0 h`, Hằng `8.0 h`)*:

| Mã NV / WBS | Tên gói dự phòng | Nhân sự `A` / `R` | Ước lượng `E` dự kiến | Điều kiện kích hoạt tại Mốc 2 (qua CR Mức 2) |
| :--- | :--- | :--- | :---: | :--- |
| **`T-17` (`4.6` / `REQ-17`)** | RL đa lượt tương tác công cụ (*Multi-turn Tool RL*) | `A`: Diệu · `R`: Diệu, Du | **~10.0 h** *(Diệu 5h, Du 4h, Hằng 1h)* | **Ưu tiên số 1** nếu RLVR đơn lượt còn lỗi cú pháp lượt đầu làm `Pass@1` chưa đạt ngưỡng `+10–15%`. |
| **`T-08` (`2.4` / `REQ-04`)** | Tập kiểm thử song ngữ Anh–Việt ($\ge 200$ bài) | `A`: Vân · `R`: Vân, Hằng | **~8.0 h** *(Vân 3h, Hằng 4h, Ý 1h)* | Kích hoạt nếu `4.4` đạt KPI sớm và còn quỹ giờ của Vân (`3.0 h` dư GĐ3) + Hằng (`8.0 h` dư GĐ3). |
| **`T-22` (`6.2` / `REQ-23`)** | Giao diện Web Demo tương tác (Gradio / Streamlit) | `A`: Hằng · `R`: Hằng | **~9.0 h** *(Hằng 6h, Ý 2h, Du 1h)* | Chỉ làm bản nhẹ nội bộ nếu không kích hoạt đồng thời cả `T-17` và `T-08`. |

> **Giới hạn kiểm soát:** Tổng cả 3 gói là `~27.0 h` bằng đúng toàn bộ quỹ dư GĐ3; vì vậy tại Mốc 2 nhóm **chỉ kích hoạt tối đa 01–02 gói** (ưu tiên `T-17` nếu cần tăng `Pass@1`, hoặc `T-08` + `T-22` khi không dùng hết quỹ dự phòng 15%) thông qua phiếu **Change Request Mức 2**.

---

## Phần 4. Đánh Giá Skill Gap, SPOF và Rủi Ro Các Gói Bất Định Cao

### 4.1. Phương án khắc phục Skill Gap & Single Point of Failure (`C11`)

Đối chiếu với Ma trận kỹ năng (`K1`–`K7`) trong [01_co_cau_va_nang_luc_nguon_luc.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md), dự án có **2 điểm nghẽn nhân sự (SPOF)** cần xử lý bắt buộc:

| Kỹ năng | Yêu cầu gói việc | Người đạt chuẩn hiện tại | Mức rủi ro | Phương án khắc phục cụ thể (đã cộng giờ vào Bảng 3.3) |
| :--- | :---: | :--- | :---: | :--- |
| **`K4` — Tính toán ký hiệu (`SymPy`, `latex2sympy2`) & Sandbox cô lập** | `>= 4` | Chỉ **Lê Việt Du** (`4`); Vân (`3`), Hằng (`3`), Ý (`2`), Diệu (`2`) | **SPOF** | 1. **Pair Work bắt buộc trước Mốc 1:** Du làm cặp cùng **Hằng** và **Vân** (đều ở mức `3`) ở các gói `3.2` (*Symbolic Verifier*) và `3.4` (*Sandbox*) để nâng năng lực người *backup* lên mức `4`.<br>2. **Tài liệu hóa sớm:** Viết docstring và hướng dẫn cấu trúc `Verifier/Sandbox` ngay trong Tuần 4 để tích hợp vào `7.1` (`README.md`). |
| **`K5` — Fine-tune LLM (`LoRA/QLoRA`), Reward Function & RLVR (`GRPO/PPO`)** | `>= 4` | Chỉ **Nguyễn Thị Diệu** (`4`); 4 thành viên còn lại ở mức `2` | **Skill Gap + SPOF** | 1. **Chỉ định Backup có nền Python tốt nhất:** Chọn **Lê Việt Du** (`K2=4`) làm người *backup* chính cho `K5`, cấp **4.0 h tự học có hướng dẫn** (chạy thử notebook `TRL/GRPO` + đọc config của Diệu trước khi vào `4.4`).<br>2. **Đồng thực thi đúng RACI:** Du tham gia giữ `R` trực tiếp ở `4.3` (*Reward Function*) và `An-2` (*Tích hợp*).<br>3. **Chính sách bàn giao checkpoint/config:** Mọi lần chạy SFT/RLVR phải lưu config YAML, seed và checkpoint lên Drive/HF Hub để *backup* có thể chạy tiếp ngay nếu Diệu bận lịch thi. |

### 4.2. Biện pháp giảm thiểu cho 7 gói công việc có độ bất định cao (`C06`)

Theo tiêu chí cảnh báo trong `04_checklist_kiem_tra_uoc_luong.md` (`σ ≥ 2.0 h` hoặc `(P − O)/E ≥ 0.8`), nhóm thiết lập kế hoạch kiểm soát cho **7 gói rủi ro cao (⚠️)**:

| Mã WBS | Gói công việc | Nguồn bất định chính | Biện pháp giảm thiểu & Kế hoạch dự phòng |
| :-: | :--- | :--- | :--- |
| **`4.4`** | Huấn luyện RLVR (`GRPO/PPO`) | Reward hội tụ chậm/dao động, *reward hacking*, OOM VRAM | - Dùng LoRA/QLoRA + *gradient checkpointing*, test trước trên batch nhỏ (100 mẫu) để đo tốc độ bước/giây.<br>- Tách log *Reward* thành phần (`Outcome` vs `Format`) trên W&B/TB để phát hiện *reward hacking* sớm; luôn lưu checkpoint định kỳ. |
| **`4.2`** | Cold-start SFT | Chất lượng dữ liệu định dạng `<sympy>` / tool-call không đồng nhất | - Viết script validator kiểm tra 100% mẫu SFT qua parser `3.3` trước khi train; kéo sớm khâu chuẩn bị dữ liệu sang cuối Tuần 4 (`ĐC L06`). |
| **`5.2`** | Ablation Study (5 cấu hình) | Phụ thuộc thời gian hoàn thành `4.4` và hạn mức giờ GPU | - Khóa danh sách 5 cấu hình từ Tuần 7; chạy trước cấu hình Baseline & SFT ngay Tuần 8 (`ĐC L09`); ưu tiên đánh giá trên tập test cố định trước khi mở rộng. |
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
