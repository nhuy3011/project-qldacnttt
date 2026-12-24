# 01. Quy Đổi Effort Sang Duration và Xác Định Quan Hệ Phụ Thuộc

- **Thuộc nhiệm vụ:** `TASK 04 — Lập lịch biểu, sơ đồ mạng và xác định đường găng (Schedule & Critical Path)`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên — Lớp `66HTTT2`)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Người phụ trách chính (File 01):** Ngô Thị Thanh Vân (`Data / BA`)
- **Khung thời gian dự án:** **12 tuần** (`2026-12-01` → `2027-02-20` = **82 ngày lịch**)
- **Tài liệu đầu vào tham chiếu (đồng bộ 100%):**
  - [03_wbs_phan_ra_cong_viec.md](../../../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md) (Cây WBS 3 cấp — 21 `[LÕI]`, 3 `[DỰ PHÒNG]`, 7 `[NGOÀI PV]`)
  - [02_bang_anh_xa_wbs_issues.md](../../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md) (24 GitHub Issues `#1`–`#24`, `Start Date`, `Target Date`, `Depends on`)
  - [01_co_cau_va_nang_luc_nguon_luc.md](../../../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md) (`Focus Factor = 0.75`, Quỹ khả dụng `630.0 h` / 12 tuần)
  - [02_bang_uoc_luong_pert_wbs.md](../../../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) (Ước lượng PERT `E`: `390.00 h` Core + `35.00 h` Reserve)
  - [03_danh_gia_va_can_bang_nguon_luc.md](../../../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md) (Phân bổ `R` phối hợp đa thành viên & 14 hành động cân bằng tải `L01`–`L14`)

---

## Phần 1. Cơ Sở & Công Thức Quy Đổi `Effort` (Giờ Công) Sang `Duration` (Ngày Lịch)

### 1.1. Phân biệt `Effort` và `Duration` trong dự án NCKH sinh viên

Trong quản trị dự án CNTT, **Effort** (`person-hours`) là tổng lượng công sức lao động của các thành viên để hoàn thành gói công việc, còn **Duration** (`days`) là khoảng thời gian lịch thực tế từ ngày bắt đầu (`Start Date`) đến ngày hoàn thành (`Target Date`, tính gộp cả hai đầu: $\text{Duration} = (\text{Target Date} - \text{Start Date}) + 1$).

Hai đại lượng này **không trùng nhau** vì 3 đặc thù của dự án `nhom10-66httt2`:
1. **Quỹ giờ khả dụng bán thời gian:** Nhóm gồm 5 sinh viên còn lịch học chính khóa và thi cử; theo [01_co_cau_va_nang_luc_nguon_luc.md](../../../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md) (`Focus Factor = 0.75`), mỗi thành viên chỉ đóng góp trung bình **`1.18 – 1.71 giờ hiệu dụng/ngày lịch`** (tức `8.25 – 12.0 h/tuần`).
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
- **Nhóm B — Gói kỹ thuật thực thi song song (`2.1`–`5.3`, `7.1`):** Tính theo người giữ tải giờ cao nhất trong Bảng 3.3 của [03_danh_gia_va_can_bang_nguon_luc.md](../../../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md) chia cho năng suất hiệu dụng thực tế (`~1.2–1.6 h/ngày` trong nhịp học bình thường, có tính thêm thời gian chờ GPU/batch và giãn nhịp tránh quá tải cá nhân).
- **Nhóm C — Gói xuyên suốt / Kéo dài theo pha (`2.3`, `6.1`, `7.2`):** Duration phản ánh toàn bộ cửa sổ lịch từ lúc mở gói đến khi chốt bàn giao cuối cùng (`6.1`: 63 ngày; `7.2`: 37 ngày do soạn khung sớm ở GĐ2 theo `L13` và hoàn thiện sau Code Freeze).

---

## Phần 2. Bảng Quy Đổi `Effort` → `Duration` Cho 24 Gói Công Việc WBS Cấp 3

### 2.1. Khối 21 gói `[LÕI]` (In-Scope — `390.00 person-hours`)

*(Mọi giá trị `E`, `Start Date`, `Target Date` khớp 100% với [02_bang_uoc_luong_pert_wbs.md](../../../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) và [02_bang_anh_xa_wbs_issues.md](../../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md).)*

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
> - Nhóm công việc ẩn (`An-1`–`An-4` & `SPOF-K4/K5`, tổng `110.0 h`) là tải nền phân bổ đều vào năng lực ngày của từng thành viên (đã khấu trừ trong công suất khả dụng thực tế).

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

### 3.2. Bảng ma trận quan hệ phụ thuộc đầy đủ (24 gói WBS thực thi)

| Mã WBS | Issue | Công việc tiền nhiệm (*Predecessors*) | Công việc kế nhiệm (*Successors*) | Loại liên kết & Lead/Lag | Bản chất phụ thuộc | Giải thích kỹ thuật & Đối chiếu lịch thực tế (`02_bang_anh_xa`) |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| **`1.1`** | `#1` | — *(Khởi động dự án)* | `1.2`, `6.1` | `SS + 0d` (`1.2`), `FS` (`6.1`) | Bắt buộc / Tùy chọn | `1.1` mở đầu ngày `2026-12-01`; `1.2` khởi động song song ngay cùng ngày sau khi chốt đề tài. |
| **`1.2`** | `#2` | `1.1` (`#1`) | `1.3`, `2.1`, `3.1`, `4.1` | `FS + 0d` (`1.3`), `FS` (`2.1`, `3.1`, `4.1`) | Bắt buộc | Chốt ranh giới In-Scope/Out-of-Scope là tiền đề bắt buộc trước khi phân rã WBS `1.3` và mở Nhóm A, B, C. |
| **`1.3`** | `#3` | `1.2` (`#2`) | `1.4` | `FS + 0d` (`1.3` → `1.4` sau chờ nhịp) | Bắt buộc | Phải có cây WBS 3 cấp mới lập được ma trận RACI `1.4` (`1.4` thực hiện `12-12`–`12-13` để chốt **Mốc 0**). |
| **`1.4`** | `#4` | `1.3` (`#3`) | *(Chốt Mốc 0)* | `FS + 0d` | Bắt buộc | Hoàn tất Scope Baseline v1.0 (`CR-000`) ngày `2026-12-13`. |
| **`2.1`** | `#5` | `1.2` (`#2`) | `2.2`, `2.3` | `FS` (`1.2` → `2.1`, sau Mốc 0) | Bắt buộc + Gate | Thu thập, lọc trùng dữ liệu mở bắt đầu `2026-12-14` ngay sau Mốc 0; kết thúc `2026-12-21`. |
| **`2.2`** | `#6` | `2.1` (`#5`), `3.1` (`#9`) | `4.2`, `5.1`, `2.4` *(dp)* | `SS + 2d` *(với `2.1`, `3.1`)* | Tùy chọn (*Fast-tracking*) | Khi `2.1` có lô dữ liệu đầu và `3.1` có parser sơ bộ sau 2 ngày (`12-16`), `2.2` chuẩn hóa LaTeX cuốn chiếu đến `12-26`. |
| **`2.3`** | `#7` | `2.1` (`#5`), `3.1` (`#9`) | `4.4` *(mở rộng)* | `SS + 4d` *(với `2.1`, `3.1`)* | Tùy chọn (*Fast-tracking*) | Bắt đầu viết template sinh SymPy từ `12-18`; hoàn tất tập lõi tại Mốc 1 (`12-27`) và mở rộng thêm đến `01-03` (`L01`). |
| **`3.1`** | `#9` | `1.2` (`#2`) | `2.2`, `2.3`, `3.2`, `3.3` | `FS` (`1.2` → `3.1`, sau Mốc 0) | Bắt buộc + Gate | Parser $\text{LaTeX} \rightarrow \text{SymPy}$ chạy từ `2026-12-14` đến `2026-12-20`; là đầu vào kỹ thuật cho Verifier & chuẩn hóa dữ liệu. |
| **`3.2`** | `#10` | `3.1` (`#9`) | `4.3`, `5.1` | `SS + 4d` *(với `3.1`)* | Tùy chọn (*Fast-tracking*) | Verifier bắt đầu `12-18` khi các hàm parse cơ bản của `3.1` hoàn thành; kết thúc đúng **Mốc 1 (`12-27`)**. |
| **`3.3`** | `#11` | `3.1` (`#9`) | `3.4`, `4.2` | `SS + 5d` *(với `3.1`)* | Tùy chọn (*Fast-tracking*) | Giao diện `<sympy>` tool-call khởi động `12-19` khi `3.1` sắp hoàn tất; kết thúc `12-25`. |
| **`3.4`** | `#12` | `3.3` (`#11`) | `4.3` | `SS + 2d` *(với `3.3`)* | Tùy chọn (*Fast-tracking*) | Sandbox cô lập bắt đầu `12-21` ngay sau khi chốt đặc tả gọi tool của `3.3`; vượt unit test đúng **Mốc 1 (`12-27`)**. |
| **`4.1`** | `#13` | `1.2` (`#2`) *(cần test `2.1`)* | `5.1` | `FS` (`1.2` → `4.1`; `SS + 6d` với `2.1`) | Bắt buộc + Tài nguyên | Thiết lập & đo Baseline LLM 3B–7B (`12-20` → `12-27`) khi `2.1` sắp xong tập test sơ bộ; hoàn tất đúng **Mốc 1**. |
| **`4.2`** | `#14` | `2.2` (`#6`), `3.3` (`#11`) | `4.4` | `FF` / Gối `2d` cuối `2.2` & `1d` cuối `3.3` | Tùy chọn (`L07`) | Kéo sớm chuẩn bị dữ liệu & config Cold-start SFT từ `12-25` (cuối Tuần 4), hoàn tất train trên GPU ngày `2027-01-04`. |
| **`4.3`** | `#15` | `3.2` (`#10`), `3.4` (`#12`) | `4.4` | **`FS + 0d`** *(sau Mốc 1 `12-27`)* | **Bắt buộc (Hard Logic)** | Chỉ thiết kế & test hàm phần thưởng từ `12-28` khi Verifier (`3.2`) và Sandbox (`3.4`) đã đạt chuẩn tại Mốc 1 (`12-27`). |
| **`4.4`** | `#16` | `4.2` (`#14`), `4.3` (`#15`) | `5.2`, `4.6` *(dp)*, `6.2` *(dp)* | `FS + 0d` (`4.2`), gối `2d` cuối `4.3` | **Bắt buộc + GPU** | Chuẩn bị rollout RLVR ngày `01-05` ngay sau `4.2` xong (`01-04`), tích hợp Reward `4.3` (`01-06`), hội tụ đúng **Mốc 2 (`01-24`)**. |
| **`5.1`** | `#18` | `2.2` (`#6`), `3.2` (`#10`), `4.1` (`#13`) | `5.2`, `7.1` | `FS + 11d` *(từ `12-27` → `01-08`)* | Bắt buộc | Chờ ổn định định dạng đầu ra Mốc 1 và chia tải GĐ2; viết pipeline đánh giá tự động `01-08` → `01-24` (kịp **Mốc 2**). |
| **`5.2`** | `#19` | `4.4` (`#16`), `5.1` (`#18`) | `5.3`, `7.2` | `SS + 14d` với `4.4` / `SS + 11d` với `5.1` | Tùy chọn (`L10`) + GPU | Kéo sớm script & chạy Baseline/SFT từ `01-19`; chạy cấu hình RLVR ngay sau `01-24` và chốt 5 cấu hình Ablation ngày `02-07`. |
| **`5.3`** | `#20` | `5.2` (`#19`) | `7.2` | `SS + 16d` *(Lead `4d` trước cuối `5.2`)* | Tùy chọn (*Fast-tracking*) | Phân tích lỗi các cấu hình đã có điểm từ `02-04`, kết thúc cùng **Mốc 3 / Code Freeze (`02-14`)**. |
| **`6.1`** | `#21` | `1.1` (`#1`) | `7.1` | `FS` sau Mốc 0 (`12-14`), `FF` với `7.1` | Bắt buộc (*Xuyên suốt*) | Duy trì config YAML/seed/W&B xuyên suốt 63 ngày từ `12-14` đến khi khóa cấu hình tại **Code Freeze (`02-14`)**. |
| **`7.1`** | `#23` | `5.1` (`#18`), `6.1` (`#21`) | `7.2` | `FS` (`5.1`, trễ `8d`), `FF + 0d` (`6.1`) | Bắt buộc | Sau khi có script eval `5.1` (`01-24`), hoàn thiện `README.md` & kiểm chứng tái lập `02-02` → `02-14` (**Mốc 3**). |
| **`7.2`** | `#24` | `5.2` (`#19`), `5.3` (`#20`), `7.1` (`#23`) | *(Bảo vệ Tuần 12)* | `SS` sớm khung GĐ2 (`L13`) + **`FS + 6d` sau `5.3`, `7.1`** | Bắt buộc + Gate | Khởi tạo khung báo cáo từ `01-15`; nhận kết quả cuối từ `5.3`, `7.1` ngày `02-14` để đồng nhất số liệu `D4`–`D6` & bảo vệ `02-20`. |
| **`2.4`** *(DP)* | `#8` | `2.2` (`#6`) + **Mốc 2 (`4.4`)** | *(Bổ sung `D1`)* | **`FS` sau Mốc 2 (`01-24` → `01-25`)** | Tùy chọn + Gate | Chỉ kích hoạt từ `2027-01-25` nếu RLVR lõi đạt Mốc 2 và còn dư quỹ giờ Vân/Hằng. |
| **`4.6`** *(DP)* | `#17` | `4.4` (`#16`) + **Mốc 2** | *(Bổ sung `D3`)* | **`FS + 0d` (`01-24` → `01-25`)** | Bắt buộc (nếu bật) + Gate | Mở rộng RL đa lượt chỉ chạy sau khi `4.4` RLVR đơn lượt hoàn tất tại Mốc 2 (`01-24`). |
| **`6.2`** *(DP)* | `#22` | `4.4` (`#16`) + **Mốc 2** | *(Demo nội bộ)* | **`FS + 0d` (`01-24` → `01-25`)** | Tùy chọn + Gate | Dựng giao diện Gradio/Streamlit gắn với checkpoint RLVR sau Mốc 2 (`01-25` → `02-05`). |

---

## Phần 4. Sơ Đồ Mạng Phụ Thuộc Tổng Quan & Đầu Vào Cho File 02 (CPM)

### 4.1. Sơ đồ luồng phụ thuộc tổng thể (Precedence Diagram)

```mermaid
flowchart LR
    subgraph M0["Mốc 0: Khởi tạo (12-01 → 12-13)"]
        T1["1.1 Tổng quan<br/>(1d)"] --> T2["1.2 Phạm vi<br/>(2d)"]
        T2 --> T3["1.3 WBS<br/>(2d)"]
        T3 --> T4["1.4 RACI<br/>(2d)"]
    end

    subgraph M1["Mốc 1: Dữ liệu D1, SymPy D2 & Baseline (12-14 → 12-27)"]
        T2 --> T21["2.1 Thu thập DL<br/>(8d)"]
        T2 --> T31["3.1 LaTeX→SymPy<br/>(7d)"]
        T21 -. "SS+2d" .-> T22["2.2 Chuẩn hóa<br/>(11d)"]
        T31 -. "SS+2d" .-> T22
        T21 -. "SS+4d" .-> T23["2.3 Bộ sinh SymPy<br/>(17d, đến 01-03)"]
        T31 -. "SS+4d" .-> T23
        T31 -. "SS+4d" .-> T32["3.2 Verifier<br/>(10d)"]
        T31 -. "SS+5d" .-> T33["3.3 Tool-use<br/>(7d)"]
        T33 -. "SS+2d" .-> T34["3.4 Sandbox<br/>(7d)"]
        T2 --> T41["4.1 Baseline<br/>(8d)"]
    end

    subgraph M2["Mốc 2: RLVR D3 & Eval Script (12-25 → 01-24)"]
        T22 -. "Gối 2d" .-> T42["4.2 Cold-start SFT<br/>(11d)"]
        T33 -. "Gối 1d" .-> T42
        T32 --> T43["4.3 Reward Func<br/>(10d)"]
        T34 --> T43
        T42 --> T44["4.4 RLVR GRPO/PPO<br/>(20d)"]
        T43 -. "Gối 2d" .-> T44
        T22 --> T51["5.1 Eval Script<br/>(17d)"]
        T32 --> T51
        T41 --> T51
    end

    subgraph M3["Mốc 3 & Bảo vệ: Ablation, Tài liệu & Báo cáo (01-15 → 02-20)"]
        T1 --> T61["6.1 Tái lập & Log<br/>(63d xuyên suốt)"]
        T44 -. "SS+14d" .-> T52["5.2 Ablation Study<br/>(20d)"]
        T51 -. "SS+11d" .-> T52
        T52 -. "SS+16d" .-> T53["5.3 Phân tích lỗi<br/>(11d)"]
        T51 --> T71["7.1 README & Tái lập<br/>(13d)"]
        T61 -. "FF" .-> T71
        T52 --> T72["7.2 Báo cáo & Slide<br/>(37d, đến 02-20)"]
        T53 --> T72
        T71 --> T72
    end

    subgraph DP["Khối Dự Phòng sau Mốc 2 (01-25 → 02-06)"]
        T44 -. "Mốc 2 (nếu bật)" .-> T24["2.4 Test Việt (10d)"]
        T44 -. "Mốc 2 (nếu bật)" .-> T46["4.6 Multi-turn RL (13d)"]
        T44 -. "Mốc 2 (nếu bật)" .-> T62["6.2 Web Demo (12d)"]
    end
```

### 4.2. Chuỗi phụ thuộc găng gợi ý chuyển sang File 02 (`02_mang_cong_viec_va_duong_gang_cpm.md`)

Từ bảng Duration và ma trận phụ thuộc trên, File 02 sẽ tính toán chi tiết `ES, EF, LS, LF, Total Float, Free Float` theo chuỗi xương sống dài **82 ngày lịch** (`2026-12-01` → `2027-02-20`):
- **Chuỗi khởi tạo & nền tảng (`Mốc 0 → Mốc 1`):** `1.1` → `1.2` → `3.1` → `3.2` / `3.3` → `3.4` *(về đích Mốc 1 ngày `2026-12-27`)*.
- **Chuỗi lõi huấn luyện & đánh giá (`Mốc 1 → Mốc 2 → Mốc 3 → Bảo vệ`):** `3.2` / `3.4` → `4.3` *(bắt buộc `FS` từ `12-28`)* → `4.4` *(kết thúc `2027-01-24`)* → `5.2` *(gối đầu từ `01-19`, kết thúc `02-07`)* → `5.3` *(gối đầu từ `02-04`, kết thúc `02-14` Code Freeze)* → `7.2` *(chốt bảo vệ `2027-02-20`)*.
- **Lưu ý tài nguyên cho File 03 (`Gantt & Tối ưu tiến độ`):** Ba gói sử dụng GPU nặng (`4.2`: `24 GPU-h` đến `01-04`, `4.4`: `48 GPU-h` từ `01-05`–`01-24`, `5.2`: `36 GPU-h` từ `01-19`–`02-07`) đã được sắp xếp **nối tiếp hoặc chỉ giao thoa nhẹ giai đoạn chuẩn bị script**, tránh xung đột đồng thời trên cụm **1–2 GPU** của nhóm.
