# 01. Quy Đổi Effort Sang Duration và Xác Định Quan Hệ Phụ Thuộc

- **Thuộc nhiệm vụ:** `TASK 04 — Lập lịch biểu, sơ đồ mạng và xác định đường găng (Schedule & Critical Path)`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên — Lớp `66HTTT2`)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Người phụ trách chính (File 01):** Ngô Thị Thanh Vân (`Data / BA`)
- **Khung thời gian dự án:** **12 tuần** (`2026-12-01` → `2027-02-20` = **82 ngày lịch**)
- **Tài liệu đầu vào tham chiếu (đồng bộ 100%):**
  - [03_wbs_phan_ra_cong_viec.md](../../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md) (Cây WBS 3 cấp — 21 `[LÕI]`, 3 `[DỰ PHÒNG]`, 7 `[NGOÀI PV]`)
  - [02_bang_anh_xa_wbs_issues.md](../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md) (24 GitHub Issues `#1`–`#24`, `Start Date`, `Target Date`, `Depends on`)
  - [01_co_cau_va_nang_luc_nguon_luc.md](../../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md) (`Focus Factor = 0.75`, Quỹ khả dụng `630.0 h` / 12 tuần)
  - [02_bang_uoc_luong_pert_wbs.md](../../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) (Ước lượng PERT `E`: `390.00 h` Core + `35.00 h` Reserve)
  - [03_danh_gia_va_can_bang_nguon_luc.md](../../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md) (Phân bổ `R` phối hợp đa thành viên & 14 hành động cân bằng tải `L01`–`L14`)

---

## Phần 1. Cơ Sở & Công Thức Quy Đổi `Effort` (Giờ Công) Sang `Duration` (Ngày Lịch)

### 1.1. Phân biệt `Effort` và `Duration` trong dự án NCKH sinh viên

Trong quản trị dự án CNTT, **Effort** (`person-hours`) là tổng lượng công sức lao động của các thành viên để hoàn thành gói công việc, còn **Duration** (`days`) là khoảng thời gian lịch thực tế từ ngày bắt đầu (`Start Date`) đến ngày hoàn thành (`Target Date`, tính gộp cả hai đầu: $\text{Duration} = (\text{Target Date} - \text{Start Date}) + 1$).

Hai đại lượng này **không trùng nhau** vì 3 đặc thù của dự án `nhom10-66httt2`:
1. **Quỹ giờ khả dụng bán thời gian:** Nhóm gồm 5 sinh viên còn lịch học chính khóa và thi cử; theo [01_co_cau_va_nang_luc_nguon_luc.md](../../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md) (`Focus Factor = 0.75`), mỗi thành viên chỉ đóng góp trung bình **`1.18 – 1.71 giờ hiệu dụng/ngày lịch`** (tức `8.25 – 12.0 h/tuần`).
2. **Làm việc song song (`R` đa thành viên) và hệ số giao tiếp:** Một gói có thể có `2–5` thành viên cùng giữ `R` (theo Bảng 3.3 của Task 03), nhưng hiệu suất chia sẻ không tuyến tính hoàn toàn do cần thời gian đồng bộ, review chéo PR và tích hợp.
3. **Thời gian chạy máy / chờ GPU & Tác vụ xuyên suốt:** Các gói `4.2`, `4.4`, `5.2` phụ thuộc chu kỳ chạy trên cụm **1–2 GPU (VRAM 24GB–80GB)** và theo dõi hội tụ *reward*; gói `6.1` (*Tái lập & theo dõi thực nghiệm*) là tác vụ xuyên suốt (**Level of Effort / Hammock**), còn `7.2` khởi tạo khung sớm ở GĐ2 rồi hoàn tất ở Tuần 12.

### 1.2. Bảng quy đổi năng lực làm việc trung bình theo giai đoạn

| Giai đoạn | Khung thời gian | Tổng giờ khả dụng toàn nhóm (`Available`) | Số ngày lịch | Giờ hiệu dụng TB / ngày *(toàn nhóm)* | Giờ hiệu dụng TB / ngày / người |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Giai đoạn 1 (`GĐ1`)** | Tuần 1–4 (`2026-12-01` → `2026-12-27`) | `234.0 h` | 27 ngày *(4 tuần)* | `8.67 h/ngày` | **`1.73 h/ngày/người`** *(~1.4–1.7 h/ngày)* |
| **Giai đoạn 2 (`GĐ2`)** | Tuần 5–8 (`2026-12-28` → `2027-01-24`) | `198.0 h` | 28 ngày *(4 tuần)* | `7.07 h/ngày` | **`1.41 h/ngày/người`** *(trùng thi giữa kỳ)* |
| **Giai đoạn 3 (`GĐ3`)** | Tuần 9–12 (`2027-01-25` → `2027-02-20`) | `198.0 h` | 27 ngày *(4 tuần)* | `7.33 h/ngày` | **`1.47 h/ngày/người`** *(ôn thi & Code Freeze)* |
| **TOÀN DỰ ÁN** | **12 tuần** (`2026-12-01` → `2027-02-20`) | **`630.0 h`** | **82 ngày** | **`7.68 h/ngày`** | **`1.54 h/ngày/người`** |

### 1.3. Công thức quy đổi chuẩn áp dụng

$$\text{Duration (ngày)} = \left\lceil \frac{E_{\text{cá nhân chính}}}{\text{Giờ hiệu dụng/ngày}} \right\rceil + T_{\text{chờ GPU / đồng bộ / giãn nhịp}}$$

Trong đó áp dụng 3 nhóm quy tắc thực tế:
- **Nhóm A — Gói tập trung ngắn hạn (Sprint 1–2 ngày, `1.1`–`1.4`):** Thực hiện tập trung cuối tuần / phiên họp chốt phạm vi với cường độ cao (`~4.0–8.0 h/ngày` toàn nhóm) → Duration **`1–2 ngày`** (đã hoàn thành `Done`).
- **Nhóm B — Gói kỹ thuật thực thi song song (`2.1`–`5.3`, `7.1`):** Tính theo người giữ tải giờ cao nhất trong Bảng 3.3 của [03_danh_gia_va_can_bang_nguon_luc.md](../../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md) chia cho năng suất hiệu dụng thực tế (`~1.2–1.6 h/ngày` trong nhịp học bình thường, có tính thêm thời gian chờ GPU/batch và giãn nhịp tránh quá tải cá nhân).
- **Nhóm C — Gói xuyên suốt / Kéo dài theo pha (`2.3`, `6.1`, `7.2`):** Duration phản ánh toàn bộ cửa sổ lịch từ lúc mở gói đến khi chốt bàn giao cuối cùng (`6.1`: 63 ngày; `7.2`: 37 ngày do soạn khung sớm ở GĐ2 theo `L13` và hoàn thiện sau Code Freeze).

---

## Phần 2. Bảng Quy Đổi `Effort` → `Duration` Cho 24 Gói Công Việc WBS Cấp 3

### 2.1. Khối 21 gói `[LÕI]` (In-Scope — `390.00 person-hours`)

*(Mọi giá trị `E`, `Start Date`, `Target Date` khớp 100% với [02_bang_uoc_luong_pert_wbs.md](../../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) và [02_bang_anh_xa_wbs_issues.md](../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md).)*

| Mã WBS | Issue | Tên gói công việc | Effort `E` (h) | Nhân sự `R` & Giờ chính *(Bảng 3.3 Task 03)* | Công suất áp dụng & Lý do quy đổi | **Duration (ngày)** | `Start Date` | `Target Date` | Milestone |
| :---: | :---: | :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **`1.1`** | `#1` | Lập Tổng quan, Mục tiêu SMART & Stakeholders | `8.0` | 5 TV (Ý `4.0 h`, Hằng `2.5 h`) | Tập trung 1 ngày khởi động (`8.0 h/ngày` toàn nhóm) — *Đã `Done`* | **1** | `2026-12-01` | `2026-12-01` | `Mốc 0` |
| **`1.2`** | `#2` | Xây dựng Tuyên bố phạm vi (`In/Out-of-Scope`) | `7.5` | 5 TV (Vân `4.0 h`, Ý `2.0 h`) | Chạy song song & hoàn tất trong 2 ngày (`~3.75 h/ngày`) — *Đã `Done`* | **2** | `2026-12-01` | `2026-12-02` | `Mốc 0` |
| **`1.3`** | `#3` | Phân rã WBS 3 cấp & Từ điển WBS | `8.0` | 5 TV (Du `2.5 h`, Diệu `2.5 h`, Ý `2.0 h`) | Rà soát & phân rã 31 gói trong 2 ngày (`~4.0 h/ngày`) — *Đã `Done`* | **2** | `2026-12-03` | `2026-12-04` | `Mốc 0` |
| **`1.4`** | `#4` | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | `8.0` | 5 TV (Hằng `4.5 h`, Ý `2.0 h`) | Hoàn thiện ma trận & quy trình CR trong 2 ngày (`~4.0 h/ngày`) — *Đã `Done`* | **2** | `2026-12-12` | `2026-12-13` | `Mốc 0` |
| **`2.1`** | `#5` | Thu thập & lọc dữ liệu Giải tích một biến (`train`/`val`/`test`) | `20.0` | 5 TV (Vân `13.0 h` chính + 4 TV `7.0 h`) | Vân `13.0 h / 1.63 h/ngày = 8 ngày` (kèm kiểm tra trùng tập) | **8** | `2026-12-14` | `2026-12-21` | `Mốc 1` |
| **`2.2`** | `#6` | Chuẩn hóa bài toán & đáp án LaTeX (`\boxed{...}`) | `22.0` | 5 TV (Vân `7.5 h`, Hằng `5.0 h`, Ý `4.0 h`, Du `3.5 h`) | Làm song song 4 người (`~2.0 h/ngày` tổng + kiểm parse `> 95%`) | **11** | `2026-12-16` | `2026-12-26` | `Mốc 1` |
| **`2.3`** | `#7` | Xây dựng bộ sinh bài toán Giải tích bằng SymPy | `23.0` | 5 TV (Vân `13.5 h` [GĐ1 `5.0` + GĐ2 `8.5`], Du `5.0 h`) | Gồm 2 nhịp theo `L01`: chốt tối thiểu Mốc 1 + `8.5 h` mở rộng sang `2027-01-03` | **17** | `2026-12-18` | `2027-01-03` | `Mốc 1` *(+GĐ2)* |
| **`3.1`** | `#9` | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ | `17.5` | 5 TV (Du `7.0 h`, Hằng `4.5 h`, Vân `2.5 h`) | Song song Du + Hằng (~`2.5 h/ngày` nhóm) viết parser & unit test | **7** | `2026-12-14` | `2026-12-20` | `Mốc 1` |
| **`3.2`** | `#10` | Bộ kiểm chứng tương đương ký hiệu (*Symbolic Verifier*) | `20.0` | 5 TV (Du `8.0 h`, Hằng `5.0 h`, Vân `3.0 h`) | Pair Work `K4` + test hồi quy biến thể LaTeX (~`2.0 h/ngày` nhóm) | **10** | `2026-12-18` | `2026-12-27` | `Mốc 1` |
| **`3.3`** | `#11` | Giao diện gọi công cụ SymPy cho LLM (*Tool-use*) | `16.0` | 5 TV (Diệu `6.5 h`, Du `6.0 h` + 3 TV `3.5 h`) | Phối hợp chặt Du + Diệu (`~2.29 h/ngày` nhóm) chốt chuẩn `<sympy>` | **7** | `2026-12-19` | `2026-12-25` | `Mốc 1` |
| **`3.4`** | `#12` | Cô lập Sandbox & giới hạn tài nguyên | `19.0` | 5 TV (Du `7.5 h`, Hằng `5.0 h`, Diệu `3.0 h`) | Triển khai & stress-test timeout `2–5s` đa môi trường (`~2.71 h/ngày`) | **7** | `2026-12-21` | `2026-12-27` | `Mốc 1` |
| **`4.1`** | `#13` | Thiết lập Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | `12.5` | 5 TV (Diệu `7.0 h`, Hằng `2.0 h`) | Diệu `7.0 h / 1.4 h/ngày = 5 ngày` + `3 ngày` chạy inference `12 GPU-h` | **8** | `2026-12-20` | `2026-12-27` | `Mốc 1` |
| **`4.2`** | `#14` | Huấn luyện Cold-start SFT (`LoRA/QLoRA`) định dạng gọi tool | `18.0` | Diệu `13.0 h` + 4 TV `5.0 h` | Diệu `13.0 h / 1.5 h/ngày = 9 ngày` + `2 ngày` chạy train `24 GPU-h` (kéo sớm `L07`) | **11** | `2026-12-25` | `2027-01-04` | `Mốc 2` |
| **`4.3`** | `#15` | Thiết kế hàm phần thưởng đa thành phần (*Outcome + Format/Tool*) | `15.5` | Diệu `8.0 h`, Du `5.0 h` + 3 TV `2.5 h` | Diệu + Du triển khai & test chống *reward hacking* (`~1.55 h/ngày`) | **10** | `2026-12-28` | `2027-01-06` | `Mốc 2` |
| **`4.4`** | `#16` | Huấn luyện RLVR (`GRPO/PPO`) với SymPy Verifier | `22.0` | Diệu `13.5 h`, Ý `3.5 h`, Du `3.0 h` | Diệu `13.5 h / 1.4 h/ngày ≈ 10 ngày` + `10 ngày` chạy/giám sát `48 GPU-h` | **20** | `2027-01-05` | `2027-01-24` | `Mốc 2` |
| **`5.1`** | `#18` | Pipeline đánh giá tự động đa chỉ số (`Pass@1`, `Tool Error`) | `17.0` | Hằng `10.5 h`, Du `2.5 h` + 3 TV `4.0 h` | Hằng `10.5 h / 1.3 h/ngày ≈ 8 ngày` + ghép test tích hợp cùng RLVR đến Mốc 2 | **17** | `2027-01-08` | `2027-01-24` | `Mốc 2` |
| **`5.2`** | `#19` | Thực nghiệm Ablation Study (5 cấu hình đối chứng) | `30.0` | Hằng `17.5 h`, Diệu `6.5 h` + 3 TV `6.0 h` | Kéo sớm script (`L10`) + chạy `36 GPU-h` cho 5 cấu hình trong 20 ngày | **20** | `2027-01-19` | `2027-02-07` | `Mốc 3` |
| **`5.3`** | `#20` | Phân tích định tính lỗi & nghiên cứu tình huống | `24.0` | 5 TV (Hằng `8.5 h`, Vân `5.0 h`, Du `4.5 h`, Diệu `3.5 h`) | Chia 4 nhóm lỗi theo chuyên môn (`~2.18 h/ngày` nhóm) về đích Code Freeze | **11** | `2027-02-04` | `2027-02-14` | `Mốc 3` |
| **`6.1`** | `#21` | Đảm bảo tái lập & theo dõi thực nghiệm (`Config, Seed, Log`) | `19.0` | 5 TV (Ý `7.0 h` + 4 TV `3.0 h/người`) | **Gói xuyên suốt (`Hammock / LOE`)** từ sau Mốc 0 đến Code Freeze (`0.30 h/ngày`) | **63** | `2026-12-14` | `2027-02-14` | `Mốc 3` |
| **`7.1`** | `#23` | Soạn tài liệu kỹ thuật & hướng dẫn sử dụng mã nguồn (`README.md`) | `22.0` | 5 TV (Ý `7.0 h`, Vân `5.0 h`, Du `4.0 h`, Diệu `3.5 h`, Hằng `2.5 h`) | Viết song song 5 thành viên & chạy kiểm chứng tái lập (`~1.69 h/ngày` nhóm) | **13** | `2027-02-02` | `2027-02-14` | `Mốc 3` |
| **`7.2`** | `#24` | Hoàn thiện báo cáo khoa học tổng kết & Slide bảo vệ | `41.0` | 5 TV (Ý `18.5 h` [GĐ2 `4.5` + GĐ3 `14.0`], 4 TV `22.5 h`) | Soạn khung từ `01-15` (`L13`), đổ số liệu `D4` và chốt Slide tuần 12 (`~1.11 h/ngày`) | **37** | `2027-01-15` | `2027-02-20` | `Bảo vệ` |
| **CỘNG** | **21 gói** | **Tổng hợp Khối `[LÕI]`** | **`390.0`** | **5 thành viên** | **Khớp 100% đường cơ sở PERT `02` và `02_bang_anh_xa`** | **82 ngày lịch** | `2026-12-01` | `2027-02-20` | **5 mốc** |

> **Ghi chú về 7 gói `[NGOÀI PV]` (`2.5`, `2.6`, `3.5`, `4.5`, `4.7`, `6.3`, `6.4`) và công việc ẩn (`110.0 h`):**
> - Các gói `[NGOÀI PV]` có `Effort = 0 h` và `Duration = 0 ngày`, không đưa vào mạng công việc CPM.
> - Nhóm công việc ẩn (`An-1`–`An-4` & `SPOF-K4/K5`, tổng `110.0 h`) là tải nền phân bổ đều vào năng lực ngày của từng thành viên (đã tính trong Demand 500 h, không trừ lần nữa khỏi Capacity 630 h).

### 2.2. Khối 3 gói `[DỰ PHÒNG]` (`35.00 person-hours` — Chỉ kích hoạt sau Mốc 2)

| Mã WBS | Issue | Tên gói dự phòng | Effort `E` (h) | Nhân sự `R` dự kiến | Cơ sở quy đổi Duration | **Duration (ngày)** | `Start Date` | `Target Date` | Điều kiện kích hoạt |
| :---: | :---: | :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **`2.4`** | `#8` | Biên soạn & hiệu đính tập test song ngữ Anh–Việt | `10.0` | Vân `4.0 h`, Hằng `4.5 h`, Ý `1.5 h` | Dịch & hiệu đính `≥ 200` bài (`~1.0 h/ngày` nhóm sau lịch thi) | **10** | `2027-01-25` | `2027-02-03` | Đạt Mốc 2 & còn dư giờ Vân/Hằng |
| **`4.6`** | `#17` | Học tăng cường đa lượt tương tác công cụ (*Multi-turn Tool RL*) | `13.0` | Diệu `7.0 h`, Du `4.5 h`, Hằng `1.5 h` | Diệu `7.0 h / 1.4 h/ngày = 5 ngày` + `8 ngày` chạy/đánh giá GPU | **13** | `2027-01-25` | `2027-02-06` | Ưu tiên số 1 nếu RLVR đơn lượt chưa đủ `Pass@1` |
| **`6.2`** | `#22` | Giao diện Web Demo tương tác (Gradio / Streamlit) | `12.0` | Hằng `7.5 h`, Ý `3.0 h`, Du `1.5 h` | Hằng `7.5 h / 1.4 h/ngày ≈ 6 ngày` + ghép & test UI (`6 ngày`) | **12** | `2027-01-25` | `2027-02-05` | Chỉ làm nếu không kích hoạt đồng thời `2.4` + `4.6` |

---

## Phần 3. Xác Định và Phân Loại Quan Hệ Phụ Thuộc (Dependency Matrix)

### 3.1. Quy ước ký hiệu quan hệ phụ thuộc (Chuẩn PDM / CPM)

- **Loại liên kết logic:**
  - **`FS` (*Finish-to-Start*):** Công việc sau chỉ bắt đầu khi công việc trước hoàn thành *(mặc định khi có `Lag = 0d`; nếu có độ trễ ghi `FS + Nd`)*.
  - **`SS` (*Start-to-Start*):** Công việc sau bắt đầu sau khi công việc trước khởi chạy được một khoảng thời gian **`+Nd`** *(áp dụng kỹ thuật **Fast-tracking / Gối đầu** khi lô dữ liệu hoặc đặc tả nháp đầu tiên đã sẵn sàng)*.
  - **`FF` (*Finish-to-Finish*):** Công việc sau chỉ kết thúc khi công việc trước đã hoàn thành *(đặc biệt dùng cho tác vụ tổng hợp tài liệu/kiểm soát mốc)*.
- **Phân loại bản chất phụ thuộc:**
  - **Bắt buộc (*Mandatory / Hard Logic*):** Ràng buộc cứng về mặt kỹ thuật/khoa học (ví dụ: phải có Verifier `3.2` và Sandbox `3.4` vượt unit test mới được chạy hàm thưởng `4.3` và RLVR `4.4`).
  - **Tùy chọn / Gối đầu (*Discretionary / Soft Logic*):** Nhóm chủ động gối đầu (`SS`) hoặc kéo sớm (`L07`, `L10`, `L13`) để rút ngắn tổng thời lượng vừa khít khung **12 tuần (82 ngày)**.
  - **Bên ngoài / Tài nguyên (*External / Resource Dependency*):** Phụ thuộc cổng **Milestone Gate** hoặc giới hạn hàng đợi **1–2 GPU**.

### 3.2. Ma trận quan hệ phụ thuộc đầy đủ (24 gói WBS)

38 liên kết lõi (gồm quan hệ Issue, cổng và quan hệ kỹ thuật bổ sung) + 4 liên kết có điều kiện. Dấu âm là lead; dấu dương là lag theo ngày lịch. Tất cả 24 cặp ngày kế hoạch thỏa các ràng buộc tương ứng; 3 gói dự phòng không thuộc CPM cơ sở.

| Hậu nhiệm | Tiền nhiệm : PDM | Cơ sở và phân loại | Phạm vi |
|---|---|---|---|
| 1.1 (#1) | — | Khởi động ngày 0 | Lõi |
| 1.2 (#2) | 1.1 (#1): SS+0 | Khởi động phạm vi song song (Soft) | Lõi |
| 1.3 (#3) | 1.2 (#2): FS+0 | Phạm vi trước WBS (Hard) | Lõi |
| 1.4 (#4) | 1.3 (#3): FS+7 | Chờ 7 ngày, duyệt M0 (Gate) | Lõi |
| 2.1 (#5) | 1.4 (#4): FS+0; 1.2 (#2): FS+0 | Phạm vi + M0 (Gate) | Lõi |
| 2.2 (#6) | 2.1 (#5): SS+2; 3.1 (#9): SS+2 | Lô dữ liệu và parser đầu tiên (Soft) | Lõi |
| 2.3 (#7) | 2.1 (#5): SS+4; 3.1 (#9): SS+4 | Mẫu và parser nền (Soft) | Lõi |
| 2.4 (#8) | 2.2 (#6): FS+0; 4.4 (#16): FS+0 | Chỉ sau M2 và CR; dữ liệu đã chuẩn hóa (Gate) | Dự phòng |
| 3.1 (#9) | 1.4 (#4): FS+0; 1.2 (#2): FS+0 | Phạm vi + M0 (Gate) | Lõi |
| 3.2 (#10) | 3.1 (#9): SS+4 | Parser cơ bản (Soft) | Lõi |
| 3.3 (#11) | 3.1 (#9): SS+5 | Đặc tả parser ổn định (Soft) | Lõi |
| 3.4 (#12) | 3.3 (#11): SS+2 | Đặc tả tool-call (Soft) | Lõi |
| 4.1 (#13) | 1.4 (#4): FS+0; 1.2 (#2): FS+0; 2.1 (#5): SS+6 | Phạm vi + M0, có dữ liệu test mẫu sau 6 ngày (Gate/Soft) | Lõi |
| 4.2 (#14) | 2.2 (#6): FS-2; 3.3 (#11): FS-1 | Chuẩn bị SFT trên lô dữ liệu / tool-call đã review (Soft) | Lõi |
| 4.3 (#15) | 3.2 (#10): FS+0; 3.4 (#12): FS+0 | Verifier và Sandbox đã qua kiểm thử (Hard) | Lõi |
| 4.4 (#16) | 4.2 (#14): FS+0; 2.3 (#7): FS+0; 4.3 (#15): FS-2 | SFT và bộ sinh đã xong; reward gối 2 ngày nếu đã kiểm tra (Hard/Soft) | Lõi |
| 4.6 (#17) | 4.4 (#16): FS+0 | Sau M2 và CR (Gate) | Dự phòng |
| 5.1 (#18) | 2.2 (#6): FS+0; 3.2 (#10): FS+0; 4.1 (#13): FS+0 | Dữ liệu, Verifier, baseline model (Hard); release kế hoạch ngày 38 | Lõi |
| 5.2 (#19) | 4.4 (#16): FS-6; 5.1 (#18): FS-6 | Chuẩn bị ablation trước khi RLVR/eval hoàn tất; chốt kết quả sau bàn giao (Soft) | Lõi |
| 5.3 (#20) | 5.2 (#19): FS-4 | Phân tích lỗi trên kết quả từng lô (Soft) | Lõi |
| 6.1 (#21) | 1.4 (#4): FS+0; 1.1 (#1): FS+0 | M0 mở log/config; xuyên suốt đến M3 (Gate/LOE) | Lõi |
| 6.2 (#22) | 4.4 (#16): FS+0 | Sau M2 và CR (Gate) | Dự phòng |
| 7.1 (#23) | 5.1 (#18): FS+0; 6.1 (#21): FF+0 | Eval hoàn tất; README chốt cùng log tại M3 (Hard/Gate); release ngày 63 | Lõi |
| 7.2 (#24) | 4.4 (#16): SS+10; 5.2 (#19): FF+13; 5.3 (#20): FF+6; 7.1 (#23): FF+6 | Soạn khung sau 10 ngày RLVR; chốt sau Ablation, phân tích và README (Soft/Gate) | Lõi |

- Release kế hoạch #18 tại ngày 38 (08/01/2027), #23 tại ngày 63 (02/02/2027); không biến thời gian chờ nguồn lực thành phụ thuộc kỹ thuật giả. M0 13/12/2026; M1 27/12/2026 (baseline #13 phải xong); M2 24/01/2027 (#16, #18); M3 14/02/2027; bảo vệ NCKH 20/02/2027. Bảo vệ BTL CSE392 ngày 15/01/2027 là lịch khác.
- Các gói gối đầu chỉ bắt đầu trên đầu vào đã đủ điều kiện; không bỏ qua kiểm thử/acceptance criteria hoặc đổi phạm vi.
- #8, #17, #22 chỉ được kích hoạt sau M2 qua CR và kiểm tra 35 h nguồn lực; không tự cộng vào baseline lõi.

## Phần 4. Sơ đồ mạng phụ thuộc PDM

```mermaid
flowchart TD
    T1["1.1 (#1)"]
    T2["1.2 (#2)"]
    T3["1.3 (#3)"]
    T4["1.4 (#4)"]
    T5["2.1 (#5)"]
    T6["2.2 (#6)"]
    T7["2.3 (#7)"]
    T9["3.1 (#9)"]
    T10["3.2 (#10)"]
    T11["3.3 (#11)"]
    T12["3.4 (#12)"]
    T13["4.1 (#13)"]
    T14["4.2 (#14)"]
    T15["4.3 (#15)"]
    T16["4.4 (#16)"]
    T18["5.1 (#18)"]
    T19["5.2 (#19)"]
    T20["5.3 (#20)"]
    T21["6.1 (#21)"]
    T23["7.1 (#23)"]
    T24["7.2 (#24)"]
    T1 -->|"SS+0"| T2
    T2 -->|"FS+0"| T3
    T3 -->|"FS+7"| T4
    T4 -->|"FS+0"| T5
    T4 -->|"FS+0"| T9
    T4 -->|"FS+0"| T13
    T4 -->|"FS+0"| T21
    T2 -->|"FS+0"| T5
    T2 -->|"FS+0"| T9
    T2 -->|"FS+0"| T13
    T1 -->|"FS+0"| T21
    T5 -->|"SS+2"| T6
    T9 -->|"SS+2"| T6
    T5 -->|"SS+4"| T7
    T9 -->|"SS+4"| T7
    T9 -->|"SS+4"| T10
    T9 -->|"SS+5"| T11
    T11 -->|"SS+2"| T12
    T5 -->|"SS+6"| T13
    T6 -->|"FS-2"| T14
    T11 -->|"FS-1"| T14
    T10 -->|"FS+0"| T15
    T12 -->|"FS+0"| T15
    T14 -->|"FS+0"| T16
    T7 -->|"FS+0"| T16
    T15 -->|"FS-2"| T16
    T6 -->|"FS+0"| T18
    T10 -->|"FS+0"| T18
    T13 -->|"FS+0"| T18
    T16 -->|"FS-6"| T19
    T18 -->|"FS-6"| T19
    T19 -->|"FS-4"| T20
    T18 -->|"FS+0"| T23
    T21 -->|"FF+0"| T23
    T16 -->|"SS+10"| T24
    T19 -->|"FF+13"| T24
    T20 -->|"FF+6"| T24
    T23 -->|"FF+6"| T24
    T8["2.4 (#8) dự phòng"]
    T17["4.6 (#17) dự phòng"]
    T22["6.2 (#22) dự phòng"]
    T6 -. "FS+0; CR" .-> T8
    T16 -. "FS+0; CR" .-> T8
    T16 -. "FS+0; CR" .-> T17
    T16 -. "FS+0; CR" .-> T22
```

### 4.2. Đầu vào CPM và kiểm soát lịch biểu

Đợt 05 FINAL-01 (28/12/2026) thống nhất 38 liên kết lõi với File 02; tổng 21 gói lõi 390 h, 110 h ẩn/SPOF = 500 h baseline effort, 35 h dự phòng tách riêng. Duration là cửa sổ lịch, không cộng 21 Duration vì chúng chồng lấn. Hạn NCKH thực tế 82 ngày lịch; 84 ngày chỉ là trần 12 tuần, không phải hạn đã duyệt. #21 là LOE/Hammock; không diễn giải như chuỗi kỹ thuật 63 ngày nối tiếp. Không đổi Start/Target Date, Estimate hay milestone khi rà soát.
