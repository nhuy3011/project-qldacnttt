# 02. Bảng Ước Lượng Nguồn Lực Theo Phương Pháp PERT & WBS (Bottom-Up Estimation)

- **Thuộc nhiệm vụ:** `TASK 03 — Ước lượng nguồn lực và Đánh giá nguồn lực dự án NCKH`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Khung thời gian thực hiện:** 12 tuần (`Mốc 0` → `Mốc 1` → `Mốc 2` → `Mốc 3 / Code Freeze` → `Bảo vệ Tuần 12`)
- **Tài liệu đầu vào & đối chiếu đồng bộ:**
  - `../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md` (In-Scope / Out-of-Scope, Deliverables `D1`–`D6`, ràng buộc 1–2 GPU)
  - `../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` (WBS 3 cấp — 24 gói thực thi & 7 gói ngoài phạm vi)
  - `../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI)
  - `../02-anh-xa-github-projects/01_phan_tich_va_liet_ke_nhiem_vu.md` (24 nhiệm vụ `T-01`–`T-24` & Milestones)
  - `01_co_cau_va_nang_luc_nguon_luc.md` (RBS, Skill Matrix `K1`–`K7`, Quỹ giờ khả dụng `468.0 h`, đơn giá quy đổi & dự phòng 15%)
  - `03_danh_gia_va_can_bang_nguon_luc.md` (Đánh giá tải, cân bằng nguồn lực & xử lý SPOF)
  - `04_checklist_kiem_tra_uoc_luong.md` (Self-Audit 15 tiêu chí `C01`–`C15`)

---

## Phần 1. Phương Pháp Luận, Công Thức PERT & Quy Ước Kiểm Soát

### 1.1. Công thức ước lượng 3 điểm PERT & Phương sai dự án

Toàn bộ các gói công việc WBS Cấp 3 (`T-01`–`T-24`) và nhóm công việc ẩn được ước lượng bằng phương pháp **Bottom-Up + PERT 3 điểm** với đơn vị chuẩn **`person-hours` (giờ công)**, chưa cộng sẵn phần đệm rủi ro vào từng gói (`C08`):

- **3 điểm ước lượng (thỏa `O ≤ M ≤ P`):**
  - `O` *(Optimistic)*: Thời gian hoàn thành trong điều kiện thuận lợi nhất.
  - `M` *(Most Likely)*: Thời gian khả dĩ nhất trong điều kiện bình thường.
  - `P` *(Pessimistic)*: Thời gian trong điều kiện bất lợi (gặp lỗi kỹ thuật, dữ liệu bẩn, hội tụ chậm).
- **Giá trị kỳ vọng và độ lệch chuẩn từng gói:**
  $$E_i = \frac{O_i + 4M_i + P_i}{6}, \qquad \sigma_i = \frac{P_i - O_i}{6}$$
- **Tổng hợp toàn dự án (cộng phương sai theo phân phối PERT, không cộng trực tiếp `σ_i`):**
  $$E_{\text{cơ sở}} = \sum_{i} E_i, \qquad \sigma_{\text{cơ sở}} = \sqrt{\sum_{i} \sigma_i^2}$$

### 1.2. Ngưỡng cảnh báo độ bất định cao (`C06`) & Quy tắc phân tách phạm vi (`C01`, `C03`, `C08`)

1. **Ngưỡng cảnh báo rủi ro tiến độ (⚠️):** Đánh dấu cảnh báo khi gói công việc thỏa mãn **$\sigma \ge 2.00\text{ h}$** hoặc **$\frac{P - O}{E} \ge 0.80$**.
2. **Phân tách trạng thái phạm vi:**
   - **Khối 1 — 21 gói `[LÕI]` + 4 nhóm Công việc ẩn + Giờ `SPOF-K4/K5`:** Cấu thành đường cơ sở Demand (`E_cơ sở = 369.00 person-hours`).
   - **Khối 2 — 3 gói `[DỰ PHÒNG]` (`2.4`, `4.6`, `6.2`):** Ước lượng ở **bảng riêng có điều kiện**, *không* cộng vào đường cơ sở để tránh làm phình Utilization; chỉ kích hoạt tại **Mốc 2 (Tuần 8)** qua Change Request Mức 2 nếu còn dư quỹ giờ.
   - **Khối 3 — 7 gói `[NGOÀI PV]` (`WBS 2.5, 2.6, 3.5, 4.5, 4.7, 6.3, 6.4`):** Loại trừ tuyệt đối theo `02_tuyen_bo_pham_vi.md` mục 2.2 và `04_raci_va_kiem_soat_pham_vi.md` mục 3.3 (**Demand = `0 h`**, không đưa vào bảng tính giờ công/chi phí).
3. **Hệ số hiệu suất & Quỹ dự phòng (`C08`):**
   - Quỹ giờ khả dụng của nhóm đã áp dụng `Focus Factor = 0.75` (`624.0 h Gross → 468.0 h Available`).
   - Quỹ dự phòng rủi ro **`Contingency Reserve = 15%`** trên `E_cơ sở` được **tách thành dòng riêng** ở Phần 4.

---

## Phần 2. Bảng Ước Lượng PERT Chi Tiết Theo WBS Cấp 3 (21 Gói `[LÕI]` — `D1` đến `D6`)

*(Người giữ quyền `A` chịu trách nhiệm đưa ra bộ số `O/M/P` cho mảng mình phụ trách, có tham vấn người giữ `C` và đối chiếu kỹ năng `K1`–`K7`. Cột `T-xx` ánh xạ 1–1 sang 24 nhiệm vụ/Issues trong `01_phan_tich_va_liet_ke_nhiem_vu.md`.)*

| Mã NV / Issue | Mã WBS | Mã REQ | Tên gói công việc | Phụ trách GitHub (`R` / `A`) | `O` (h) | `M` (h) | `P` (h) | `E` (h) | `σ` (h) | `σ²` | `(P−O)/E` | Cảnh báo | Cơ sở ước lượng (*Basis of Estimates*) |
| :---: | :---: | :---: | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| **`T-01`** (`#1`) | `1.1` | — | Lập Tổng quan, Mục tiêu SMART & Stakeholders | `Thanhvan1109206` *(A: Ý)* | 6 | 8 | 10 | **8.00** | 0.67 | 0.44 | 0.50 | — | **Chuyên gia nội bộ + Tương tự:** Tổng hợp từ đề cương NCKH sẵn có, lập bảng SMART & Power/Interest Grid (2 người R phối hợp). |
| **`T-02`** (`#2`) | `1.2` | — | Xây dựng Tuyên bố phạm vi (In/Out-of-Scope) | `levietdu2006-bit` *(A: Ý)* | 6 | 7 | 11 | **7.50** | 0.83 | 0.69 | 0.67 | — | **Chuyên gia nội bộ:** Rà soát ranh giới Giải tích, `D1`–`D6`, giả định/ràng buộc 1–2 GPU; `P` tăng nếu cần chỉnh sửa theo góp ý GVHD. |
| **`T-03`** (`#3`) | `1.3` | — | Phân rã WBS 3 cấp & Từ điển WBS | `dieung100206` *(A: Ý)* | 6 | 8 | 10 | **8.00** | 0.67 | 0.44 | 0.50 | — | **Tương tự:** Phân rã 31 gói cấp 3, viết Từ điển WBS và sơ đồ phụ thuộc; dựa trên mẫu đồ án QLDA tương tự. |
| **`T-04`** (`#4`) | `1.4` | — | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | `nguyennhang416` *(A: Ý)* | 6 | 8 | 10 | **8.00** | 0.67 | 0.44 | 0.50 | — | **Chuyên gia nội bộ:** Ánh xạ R/A/C/I cho `REQ-01`–`REQ-27` và thiết kế luồng Change Control 6 bước, CCB 3 mức. |
| **`T-05`** (`#5`) | `2.1` | `REQ-01` | Thu thập & lọc dữ liệu Giải tích một biến (`train`/`val`/`test`) | `Thanhvan1109206` *(Vân)* | 8 | 13 | 24 | **14.00** | 2.67 | 7.11 | 1.14 | **⚠️** | **Tham số + Khả thi dữ liệu (`C12`):** Lọc 2.000–5.000+ mẫu từ nguồn mở (`MATH` thiếu mục Calculus riêng, `DeepMind Math` thiên về đạo hàm) + kiểm tra chống *data leakage* (đồng bộ thêm nhân sự hỗ trợ). |
| **`T-06`** (`#6`) | `2.2` | `REQ-02` | Chuẩn hóa bài toán & đáp án LaTeX (`\boxed{...}`) | `Thanhvan1109206` *(Vân)* | 11 | 16 | 21 | **16.00** | 1.67 | 2.78 | 0.62 | — | **Tham số:** Viết script regex/AST chuẩn hóa 2.000–5.000+ mẫu + kiểm tra tay tập `test` đạt parse 100% (Vân, Du, Hằng cùng phối hợp rà soát). |
| **`T-07`** (`#7`) | `2.3` | `REQ-03` | Xây dựng bộ sinh bài toán Giải tích bằng SymPy | `Thanhvan1109206` *(Vân)* | 9 | 15 | 27 | **16.00** | 3.00 | 9.00 | 1.12 | **⚠️** | **Chuyên gia + Tham số:** Thiết kế template sinh ≥ 3.000 mẫu (Giới hạn, Đạo hàm, Tích phân, Chuỗi/PTVP cấp 1) + lọc trùng tuyệt đối với `test` và mở rộng biến thể phục vụ RLVR. |
| **`T-09`** (`#9`) | `3.1` | `REQ-07` | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ | `levietdu2006-bit` *(Du)* | 9 | 12 | 18 | **12.50** | 1.50 | 2.25 | 0.72 | — | **Tương tự:** Tích hợp `latex2sympy2` / `math-verify`, xử lý biến thể phân số/căn/lượng giác/hằng số `+C` và viết bộ unit test đầy đủ. |
| **`T-10`** (`#10`) | `3.2` | `REQ-08` | Bộ kiểm chứng tương đương ký hiệu (*Symbolic Verifier*) | `levietdu2006-bit` *(Du)* | 8 | 13 | 27 | **14.50** | 3.17 | 10.03 | 1.31 | **⚠️** | **Chuyên gia nội bộ:** Kết hợp rút gọn `sympy.simplify` + kiểm tra số học đa điểm + mở rộng bộ test hồi quy hạn chế *false negative*. |
| **`T-11`** (`#11`) | `3.3` | `REQ-09` | Giao diện gọi công cụ SymPy cho LLM (*Tool-use*) | `levietdu2006-bit` *(Du)* | 9 | 12 | 15 | **12.00** | 1.00 | 1.00 | 0.50 | — | **Tương tự:** Đặc tả chuẩn thẻ `<sympy>` / JSON tool call, viết parser trích xuất lời gọi và tích hợp vòng lặp phản hồi với ngữ cảnh LLM. |
| **`T-12`** (`#12`) | `3.4` | `REQ-10` | Cô lập Sandbox & giới hạn tài nguyên | `levietdu2006-bit` *(Du)* | 8 | 13 | 24 | **14.00** | 2.67 | 7.11 | 1.14 | **⚠️** | **Chuyên gia nội bộ:** Cô lập `subprocess`/`multiprocessing`, khóa `timeout 2–5s`, chặn `os`/`sys`/mạng và viết test an toàn đa môi trường Windows/Linux. |
| **`T-13`** (`#13`) | `4.1` | `REQ-12` | Thiết lập Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | `dieung100206` *(Diệu)* | 6 | 9 | 12 | **9.00** | 1.00 | 1.00 | 0.67 | — | **Tham số:** Cấu hình inference `Qwen2.5-Math`/`Llama-3` trên 1–2 GPU (VRAM 24–80GB) + chạy đánh giá Zero-shot/CoT trên tập `test` (kèm Hằng hỗ trợ chấm điểm). |
| **`T-14`** (`#14`) | `4.2` | `REQ-13` | Huấn luyện Cold-start SFT (`LoRA/QLoRA`) gọi tool | `dieung100206` *(Diệu)* | 8 | 12 | 22 | **13.00** | 2.33 | 5.44 | 1.08 | **⚠️** | **Tham số + Chuyên gia:** Tạo mẫu SFT chuẩn `<sympy>`, kiểm tra validator + train QLoRA trên GPU; `P` lớn nếu tỷ lệ tuân thủ gọi tool chưa đạt `> 90%`. |
| **`T-15`** (`#15`) | `4.3` | `REQ-14` | Thiết kế hàm phần thưởng đa thành phần (*Outcome + Format/Tool*) | `dieung100206` *(Diệu)* | 8 | 11 | 14 | **11.00** | 1.00 | 1.00 | 0.55 | — | **Chuyên gia nội bộ (Diệu + Du):** Thiết kế trọng số reward kết hợp Verifier + Format/Tool, kiểm thử chống *reward hacking* và tối ưu chạy theo batch. |
| **`T-16`** (`#16`) | `4.4` | `REQ-15` | Huấn luyện RLVR (`GRPO/PPO`) với SymPy Verifier | `dieung100206` *(Diệu)* | 9 | 14 | 25 | **15.00** | 2.67 | 7.11 | 1.07 | **⚠️** | **Tham số + Rủi ro GPU:** Triển khai `TRL`/`veRL` + LoRA + *gradient checkpointing*; `P` cao do phụ thuộc tốc độ sinh mẫu rollout và hội tụ reward. |
| **`T-18`** (`#18`) | `5.1` | `REQ-19` | Pipeline đánh giá tự động đa chỉ số (`Pass@1`, `Tool Error`) | `nguyennhang416` *(Hằng)* | 8 | 12 | 16 | **12.00** | 1.33 | 1.78 | 0.67 | — | **Tương tự:** Xây script đánh giá một lệnh xuất JSON/CSV cho Baseline/SFT/RLVR, thống kê `Pass@1`, lỗi cú pháp tool và tỷ lệ timeout Sandbox. |
| **`T-19`** (`#19`) | `5.2` | `REQ-20` | Thực nghiệm Ablation Study (5 cấu hình đối chứng) | `nguyennhang416` *(Hằng)* | 12 | 19 | 32 | **20.00** | 3.33 | 11.11 | 1.00 | **⚠️** | **Tham số (5 cấu hình × eval + tổng hợp):** Chạy và đối chiếu 5 cấu hình trên tập test theo từng chủ đề Giải tích; kéo sớm khâu chuẩn bị script sang Tuần 8. |
| **`T-20`** (`#20`) | `5.3` | `REQ-21` | Phân tích định tính lỗi & nghiên cứu tình huống | `nguyennhang416` *(Hằng)* | 12 | 16 | 20 | **16.00** | 1.33 | 1.78 | 0.50 | — | **Tham số (5 thành viên phối hợp):** Phân loại 4 nhóm lỗi điển hình trên tập mẫu sai và tuyển chọn bộ *case study* đối chiếu trước/sau RL + SymPy. |
| **`T-21`** (`#21`) | `6.1` | `REQ-22` | Tái lập & theo dõi thực nghiệm (`Config, Seed, Log`) | `nhuy3011` *(Ý)* | 10 | 14 | 18 | **14.00** | 1.33 | 1.78 | 0.57 | — | **Tương tự (xuyên suốt 11 tuần):** Chuẩn hóa cấu hình YAML/JSON, ghim `requirements.txt`, cố định seed và duy trì logging W&B/TensorBoard cho toàn nhóm. |
| **`T-23`** (`#23`) | `7.1` | `REQ-26` | Tài liệu kỹ thuật & hướng dẫn tái lập (`README.md`) | `nhuy3011` *(Ý)* | 12 | 16 | 20 | **16.00** | 1.33 | 1.78 | 0.50 | — | **Tương tự + Kiểm chứng tái lập:** Viết tài liệu cài đặt, sơ đồ kiến trúc, hướng dẫn chạy dữ liệu/train/eval và chạy thử quy trình tái lập từ đầu trên môi trường sạch. |
| **`T-24`** (`#24`) | `7.2` | `REQ-27` | Báo cáo khoa học tổng kết & Slide bảo vệ đồ án | `nhuy3011` *(Ý + 4 TV)* | 26 | 30 | 34 | **30.00** | 1.33 | 1.78 | 0.27 | — | **Chuyên gia nội bộ (cả 5 thành viên):** Biên soạn báo cáo tổng kết, vẽ biểu đồ thực nghiệm, đối chiếu đồng nhất 100% số liệu `D4`–`D6`, thiết kế Slide bảo vệ. |
| **CỘNG (21 LÕI)** | `1.1`–`7.2` | — | **Tổng giờ công các gói WBS lõi (`[LÕI]`)** | **Cả 5 TV** | **197** | **278** | **410** | **286.50** | **8.71** | **75.85** | — | **7 gói ⚠️** | **$\sigma_{\text{LÕI}} = \sqrt{75.85} = 8.71\text{ h}$** *(cộng phương sai; không cộng thẳng $\sigma_i$)*. |

---

## Phần 3. Ước Lượng Công Việc Ẩn (`C02`) & Giờ Khắc Phục Điểm Nghẽn (`C11`)

Theo tiêu chí `C02` và `C11` trong `04_checklist_kiem_tra_uoc_luong.md`, các công việc thường bị bỏ quên và quỹ giờ xử lý **Single Point of Failure (SPOF)** ở kỹ năng `K4` (`SymPy/Sandbox`) và `K5` (`LoRA/RLVR`) được ước lượng thành dòng riêng bằng PERT 3 điểm:

| Mã hạng mục | Tên công việc ẩn / Khắc phục SPOF | Nhân sự tham gia chính | `O` (h) | `M` (h) | `P` (h) | `E` (h) | `σ` (h) | `σ²` | `(P−O)/E` | Cảnh báo | Cơ sở ước lượng (*Basis of Estimates*) |
| :---: | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| **`An-1`** | Họp nhóm định kỳ hàng tuần & Milestone Gate Review (Mốc 0, 1, 2, 3) | Cả 5 thành viên (Ý chủ trì) | 30 | 34 | 38 | **34.00** | 1.33 | 1.78 | 0.24 | — | **Tham số:** 12 buổi họp tuần (~30–35 phút/buổi × 5 người) + 3 phiên Gate Review (Mốc 1, 2, 3) và đồng bộ tiến độ. |
| **`An-2`** | Tích hợp hệ thống (`Verifier ↔ Reward ↔ Trainer ↔ Sandbox`) & xử lý lỗi GPU/môi trường | Du (`5.5 h`), Vân (`3.5 h`), Diệu (`2.5 h`), Ý (`2.0 h`), Hằng (`2.0 h`) | 11 | 15 | 22 | **15.50** | 1.83 | 3.36 | 0.71 | — | **Chuyên gia nội bộ:** Ghép nối luồng dữ liệu giữa các module, xử lý xung đột thư viện (`trl`/`vllm`/`sympy`) và ngắt session Cloud/GPU. |
| **`An-3`** | Review chéo Pull Request, tài liệu & cập nhật GitHub Projects | Ý (`7.5 h`) + 4 TV (`1.5 h/người`) | 10 | 13 | 19 | **13.50** | 1.50 | 2.25 | 0.67 | — | **Tham số:** Rà soát 24+ PR/commit, cập nhật thẻ Task/Milestone trên GitHub Projects trong 12 tuần và chạy Self-Audit Task 01–03. |
| **`An-4`** | Tổng duyệt thuyết trình bảo vệ Tuần 12 & chỉnh sửa cuối | Cả 5 thành viên (`2.0 h/người`) | 7 | 10 | 13 | **10.00** | 1.00 | 1.00 | 0.60 | — | **Tương tự:** 2 lượt chạy thử thuyết trình trước bảo vệ + hỏi đáp phản biện nội bộ + hoàn thiện slide cuối cùng (`2 h × 5 người`). |
| **`SPOF-K4/K5`** | Pair Work `K4` (Vân, Hằng cùng Du GĐ1) & Tự học có hướng dẫn `K5` (Du cùng Diệu GĐ2) | Du (`4.0 h`), Vân (`2.0 h`), Hằng (`2.0 h`), Diệu (`1.5 h`) | 7 | 9 | 14 | **9.50** | 1.17 | 1.36 | 0.74 | — | **Điều chỉnh theo Skill Matrix (`C11`):** Bù khoảng trống kỹ năng `K4` (từ mức 3 → 4 cho backup) và `K5` (nâng backup Du từ mức 2 lên mức tự chạy pipeline `TRL/GRPO`). |
| **CỘNG (ẨN + SPOF)** | **Tổng giờ công việc ẩn & xử lý SPOF** | **Cả 5 TV** | **65** | **81** | **106** | **82.50** | **3.12** | **9.75** | — | — | **$\sigma_{\text{ẩn}} = \sqrt{9.75} = 3.12\text{ h}$**. |

---

## Phần 4. Tổng Hợp Bottom-Up, Khoảng Tin Cậy, Z-Score, Dự Phòng (15%) & Chi Phí Quy Đổi

### 4.1. Bảng tổng hợp Bottom-Up theo Nhóm WBS / Milestone (`C06`, `P06`)

| Nhóm WBS | Tên Milestone / Giai đoạn | Số gói | Tổng `O` | Tổng `M` | Tổng `P` | Tổng `E` (h) | Tổng phương sai $\sum V_i$ | $\sigma_{\text{nhóm}} = \sqrt{\sum V_i}$ | Nhận xét rủi ro |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `1.x` (`1.1`–`1.4`) | `Mốc 0 — Khởi tạo` | 4 | 24 | 31 | 41 | **31.50** | 2.01 | 1.42 | Thấp — tài liệu quản trị chuẩn hóa (`#1`–`#4`) |
| `2.x` (`2.1`–`2.3`) | `Mốc 1 — Tuần 4` | 3 | 28 | 44 | 72 | **46.00** | 18.89 | 4.35 | **Cao** — 2 gói `⚠️` (`2.1`, `2.3`) lọc/sinh mẫu |
| `3.x` (`3.1`–`3.4`) | `Mốc 1 — Tuần 4` | 4 | 34 | 50 | 84 | **53.00** | 20.39 | 4.52 | **Cao** — 2 gói `⚠️` (`3.2`, `3.4`) biến thể LaTeX & OS |
| `4.x` (`4.1`–`4.4`) | `Mốc 1` (`4.1`) & `Mốc 2 — Tuần 8` (`4.2`–`4.4`) | 4 | 31 | 46 | 73 | **48.00** | 14.55 | 3.81 | **Rất cao** — đường găng GPU (`4.2`, `4.4`) |
| `5.x` (`5.1`–`5.3`) | `Mốc 2` (`5.1`) & `Mốc 3 — Tuần 11` (`5.2`–`5.3`) | 3 | 32 | 47 | 68 | **48.00** | 14.67 | 3.83 | **Cao** — gói `5.2` (5 cấu hình Ablation) |
| `6.1` & `7.x` | `Mốc 3 — Tuần 11` (`6.1`, `7.1`) & `Bảo vệ Tuần 12` (`7.2`) | 3 | 48 | 60 | 72 | **60.00** | 5.34 | 2.31 | Trung bình — khối lượng lớn nhưng ổn định |
| **Cộng 21 gói `[LÕI]`** | **Tổng hợp toàn bộ 21 gói WBS Cấp 3** | **21** | **197** | **278** | **410** | **286.50** | **75.85** | **8.71** | **7 gói `⚠️`** *(làm tròn phương sai chính xác)* |
| **Ẩn + SPOF** | **4 nhóm công việc ẩn + `SPOF-K4/K5`** | **5** | **65** | **81** | **106** | **82.50** | **9.75** | **3.12** | Ổn định, phân bổ đều 12 tuần |
| **TỔNG CƠ SỞ** | **Baseline Effort (`100% In-Scope`)** | **26** | **262** | **359** | **516** | **369.00** | **85.60** | **9.25** | $\sigma_{\text{cơ sở}} = \sqrt{85.60} = 9.25\text{ h}$ |
| **Dự phòng (`15%`)** | **Contingency Reserve (`0.15 × 369.00`)** | — | — | — | — | **55.35** | — | — | Tách riêng để ứng phó 7 gói `⚠️` & GPU |
| **TỔNG KẾ HOẠCH** | **Baseline + Dự phòng `15%`** | **26** | — | — | — | **424.35** | — | — | Dư **+43.65 h** so với Capacity `468.00 h` |

### 4.2. Bảng tổng hợp PERT, Khoảng tin cậy (68% / 95% / 99.7%) & Chỉ số Z-Score

| Thành phần ước lượng | Số hạng mục | Giá trị kỳ vọng `E` (h) | Phương sai `Σ σ²` | Độ lệch chuẩn `σ` (h) | Khoảng tin cậy `E ± 1σ` (68.26%) | Khoảng tin cậy `E ± 2σ` (95.44%) | Khoảng tin cậy `E ± 3σ` (99.73%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Tổng các gói WBS lõi (`[LÕI]`)** | 21 | **286.50** | 75.85 | 8.71 | `[277.79, 295.21]` | `[269.08, 303.92]` | `[260.37, 312.63]` |
| **2. Tổng Công việc ẩn & Giờ khắc phục SPOF** | 5 | **82.50** | 9.75 | 3.12 | `[79.38, 85.62]` | `[76.26, 88.74]` | `[73.13, 91.87]` |
| **TỔNG ĐƯỜNG CƠ SỞ (`E_cơ sở = 1 + 2`)** | **26** | **369.00** | **85.60** | **9.25** | **`[359.75, 378.25]`** | **`[350.50, 387.50]`** | **`[341.24, 396.76]`** |
| **3. Quỹ dự phòng rủi ro (`Contingency Reserve = 15%`)** | — | **55.35** | — | — | — | — | — |
| **TỔNG GIỜ CÔNG KẾ HOẠCH (`E_cơ sở × 1.15`)** | — | **424.35** | — | — | **Available Hours:** `468.00 h` | **Dư đệm an toàn:** `+43.65 h` | **Utilization:** `90.67%` |

- **Phân tích xác suất hoàn thành trong quỹ giờ khả dụng ($Z$-score):**
  $$Z = \frac{T_{\text{khả dụng}} - E_{\text{cơ sở}}}{\sigma_{\text{cơ sở}}} = \frac{468.00 - 369.00}{9.25} = +10.70 \implies P(X \le 468.00\text{ h}) > 99.99\%$$
- **Kết luận toán học về tính khả thi:** Ngay cả ở cận trên `+3σ` (`396.76 h` với độ tin cậy `99.73%`) hay khi cộng đủ **15% quỹ dự phòng rủi ro** (`424.35 h`), tổng nhu cầu giờ công vẫn **nhỏ hơn quỹ giờ khả dụng thực tế `468.00 person-hours`** (`dư 43.65 h`).

### 4.3. Tổng hợp phân bổ giờ công & chi phí nhân công quy đổi giả định theo thành viên

Áp dụng phân bổ sau cân bằng từ `03_danh_gia_va_can_bang_nguon_luc.md` (Bảng 3.3) và đơn giá nhân công giả định từ `01_co_cau_va_nang_luc_nguon_luc.md` (mục 4.3) — phục vụ đối chiếu với `05_du_toan_chi_phi_va_ha_tang.md`:

| Thành viên (Vai trò) | Giờ công cơ sở `E` (h) | Quỹ khả dụng `Available` (h) | `Utilization` (%) | Đơn giá quy đổi (VNĐ/h) | Thành tiền cơ sở (VNĐ) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Nguyễn Thị Như Ý** (`PM`) | **68.50** | 90.00 | 76.11% | 80.000 | 5.480.000 |
| **Ngô Thị Thanh Vân** (`Data`) | **69.00** | 84.00 | 82.14% | 70.000 | 4.830.000 |
| **Lê Việt Du** (`SymPy`) | **73.50** | 90.00 | 81.67% | 80.000 | 5.880.000 |
| **Nguyễn Thị Diệu** (`ML/RL`) | **81.00** | 102.00 | 79.41% | 80.000 | 6.480.000 |
| **Nguyễn Thị Hằng** (`QA/Scope`) | **77.00** | 102.00 | 75.49% | 70.000 | 5.390.000 |
| **TỔNG CƠ SỞ** | **369.00** | **468.00** | **78.85%** | — | **28.060.000** |
| **Quỹ dự phòng rủi ro (`15%`)** *(dòng riêng)* | **55.35** | — | `+11.83%` | — | **4.209.000** |
| **TỔNG CỘNG (KỂ CẢ DỰ PHÒNG 15%)** | **424.35** | **468.00** | **90.67%** | — | **32.269.000** |

*(Ghi chú nguồn lực phi nhân sự: chi tiết giờ GPU `GPU-hours`, dung lượng lưu trữ `GB` và chi phí thuê GPU dự phòng/in ấn được hạch toán tại `05_du_toan_chi_phi_va_ha_tang.md` theo quy tắc `C04`.)*

---

## Phần 5. Khối Ước Lượng Có Điều Kiện (3 Gói `[DỰ PHÒNG]`) & Xác Nhận Loại Trừ (`[NGOÀI PV]`)

### 5.1. Ước lượng PERT cho 3 gói `[DỰ PHÒNG]` (Không cộng vào đường cơ sở `369.00 h`)

Theo quy tắc `C01` và `C10`, 3 nhiệm vụ sau chỉ được kích hoạt sau **Mốc 2 (Tuần 8)** khi RLVR lõi (`T-16`) đã hội tụ và còn dư công suất ở Giai đoạn 3 (tối đa kích hoạt **1–2 gói** qua phiếu Change Request Mức 2):

| Mã NV / Issue | Mã WBS | Mã REQ | Tên gói dự phòng | Phụ trách GitHub (`R` / `A`) | `O` (h) | `M` (h) | `P` (h) | `E` (h) | `σ` (h) | `σ²` | `(P−O)/E` | Cảnh báo | Cơ sở ước lượng & Điều kiện kích hoạt |
| :---: | :---: | :---: | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| **`T-08`** (`#8`) | `2.4` | `REQ-04` | Tập kiểm thử song ngữ Anh–Việt ($\ge 200$ bài) | `Thanhvan1109206` *(Vân)* | 5 | 8 | 11 | **8.00** | 1.00 | 1.00 | 0.75 | — | **Tham số:** Dịch & hiệu đính ~25–30 bài/giờ (Vân + Hằng) giữ nguyên chuẩn `\boxed{...}`; kích hoạt nếu `T-16` đạt KPI sớm. |
| **`T-17`** (`#17`) | `4.6` | `REQ-17` | RL đa lượt tương tác công cụ (*Multi-turn Tool RL*) | `dieung100206` *(Diệu)* | 6 | 9 | 18 | **10.00** | 2.00 | 4.00 | 1.20 | **⚠️** | **Chuyên gia nội bộ:** Mở rộng loop sinh-sửa tối đa $N$ lượt trên pipeline `4.4` có sẵn; ưu tiên số 1 nếu RLVR đơn lượt còn lỗi cú pháp lượt đầu. |
| **`T-22`** (`#22`) | `6.2` | `REQ-23` | Giao diện Web Demo tương tác (Gradio / Streamlit) | `nguyennhang416` *(Hằng)* | 6 | 9 | 12 | **9.00** | 1.00 | 1.00 | 0.67 | — | **Tương tự:** Dựng giao diện đơn giản nhập đề bài, render LaTeX/KaTeX và log `<sympy>`; chỉ làm nếu không kích hoạt đồng thời `T-08` và `T-17`. |
| **CỘNG DỰ PHÒNG** | `2.4`, `4.6`, `6.2` | — | **Tổng khối dự phòng có điều kiện** *(tách riêng)* | — | **17** | **26** | **41** | **27.00** | **2.45** | **6.00** | — | **1 gói ⚠️** | **$\sigma_{\text{dự phòng}} = \sqrt{6.00} = 2.45\text{ h}$** *(không cộng vào `369.00 h`)*. |

### 5.2. Xác nhận loại trừ hạng mục Ngoài phạm vi (`C03`)

Tuân thủ tiêu chí `C03` của `04_checklist_kiem_tra_uoc_luong.md`, **7 gói `[NGOÀI PV]`** trong cây WBS (`WBS 2.5, 2.6, 3.5, 4.5, 4.7, 6.3, 6.4` — chi tiết tại mục 2.2 của `02_tuyen_bo_pham_vi.md` và mục 3.3 của `04_raci_va_kiem_soat_pham_vi.md`) **không được đưa vào bảng ước lượng PERT và không phân bổ bất kỳ giờ công hay chi phí nào (`Demand = 0 h`)**.

---

## Phần 6. Danh Sách Gói Rủi Ro Cao (`⚠️`), Biện Pháp Giảm Thiểu & Đồng Bộ (`C13`)

### 6.1. Chi tiết 7 gói `[LÕI]` + 1 gói `[DỰ PHÒNG]` vượt ngưỡng (`σ ≥ 2.00 h` hoặc `(P − O)/E ≥ 0.80`)

| Mã WBS | Issue | `P − O` (h) | `σ` (h) | Nguyên nhân bất định chính | Biện pháp kiểm soát / Giảm thiểu (đồng bộ tệp `03`) |
| :---: | :---: | ---: | ---: | :--- | :--- |
| `5.2` | `#19` | 20 | **3.33** | Phụ thuộc thời gian chạy GPU 5 cấu hình Ablation & kết quả `4.4` | Viết sẵn script tổng hợp từ Tuần 8; chạy trước cấu hình Baseline/SFT (`L10`). |
| `3.2` | `#10` | 19 | **3.17** | Các biến thể biểu thức LaTeX phức tạp gây *false negative* | Kết hợp `sympy.simplify` + kiểm tra số học đa điểm; bổ sung unit test (`L06`). |
| `2.3` | `#07` | 18 | **3.00** | Cần tinh chỉnh độ khó template sinh & lọc trùng tuyệt đối với `test` | Chốt đủ mẫu tối thiểu ở Mốc 1; dời 5.0 h biến thể nâng cao sang Tuần 5 (`L01`). |
| `2.1` | `#05` | 16 | **2.67** | Nguồn mở thiếu mục Calculus riêng; nguy cơ *data leakage* giữa tập | Ý hỗ trợ viết script kiểm tra trùng lặp/leakage ngay GĐ1 (`L02`). |
| `3.4` | `#12` | 16 | **2.67** | Khác biệt hành vi tiến trình `subprocess` trên Windows / Linux | Khóa `timeout 2–5s`, chặn `os`/`sys`/mạng; Diệu & Hằng hỗ trợ test (`L05`). |
| `4.4` | `#16` | 16 | **2.67** | Tốc độ sinh rollout RLVR chậm, hội tụ reward và nguy cơ OOM VRAM | Dùng QLoRA + *gradient checkpointing*; Ý hỗ trợ thiết lập YAML & log W&B (`L09`). |
| `4.2` | `#14` | 14 | **2.33** | Tỷ lệ tuân thủ gọi tool `<sympy>` chưa đạt `> 90%` phải lặp dữ liệu | Kéo sớm 3.5 h chuẩn bị prompt tool-call sang cuối Tuần 4 (`L07`); kiểm tra validator. |
| `4.6` *(DP)* | `#17` | 12 | **2.00** | Mở rộng vòng lặp multi-turn tool RL có thể tăng thời gian rollout | Chỉ kích hoạt sau Mốc 2 qua Change Request Mức 2 khi `4.4` đã ổn định. |

### 6.2. Quy tắc cập nhật GitHub Projects (`C13`)

- Trường `Estimate` của 24 thẻ `T-01`–`T-24` trên GitHub Projects nhập đúng bằng giá trị **`E`** tương ứng trong Phần 2 (`T-01`–`T-24` trừ 3 gói dự phòng) và Phần 5.1 (3 gói dự phòng gắn nhãn `Dự phòng` với ngày bắt đầu từ Tuần 9); không cộng tách lặp phần `An-1`–`An-4` vào thẻ nhiệm vụ kỹ thuật.
