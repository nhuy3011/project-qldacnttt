# 02. Mạng Công Việc (PDM), Đường Găng (CPM) và Đánh Giá Xác Suất Hoàn Thành

- **Thuộc nhiệm vụ:** `TASK 04 — Lập lịch biểu và Quản lý đường găng dự án NCKH`
- **Nhóm thực hiện:** `nhom10-66httt2` — Lớp `66HTTT2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Phân công thực hiện tệp `02`:**
  - **Phần CPM & Mạng PDM (Phần 1–4):** **Lê Việt Du** (`SymPy / QA`) — Tính `ES, EF, LS, LF, TF, FF`, xác định Đường găng và vẽ sơ đồ mạng PDM.
  - **Phần Z-score (Phần 5):** **Nguyễn Thị Diệu** (`ML / RL`) — Phân tích xác suất hoàn thành tiến độ theo phân phối chuẩn.
- **Tài liệu đầu vào & đối chiếu đồng bộ:**
  - `../../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` (WBS 3 cấp — 21 gói `[LÕI]`, 3 gói `[DỰ PHÒNG]`, 7 gói `[NGOÀI PV]`)
  - `../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md` (24 Issues `#1`–`#24`, `Start Date`, `Target Date`, `Depends on`, `Estimate`)
  - `../../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md` & `../../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md`
  - `01_quan_he_phu_thuoc_va_thoi_luong.md` *(đồng bộ quy đổi Effort → Duration và loại quan hệ PDM)*

---

## Phần 1. Quy Ước Thời Gian, Công Thức CPM và Phạm Vi Mạng Công Việc

### 1.1. Trục thời gian lịch & Quy ước mốc tính (`Day Index`)

Toàn bộ mạng công việc được xây dựng cho **21 gói công việc `[LÕI]`** (`WBS 1.1`–`7.2`, khớp `Start Date` và `Target Date` trên bảng ánh xạ `02_bang_anh_xa_wbs_issues.md`):

- **Đơn vị tính CPM:** **Ngày lịch (`days`)** theo quy ước nửa mở chuẩn `[Start_day, Finish_day]`, trong đó:
  - **`Ngày 0`** = đầu ngày **`2026-12-01`** (khởi động `Mốc 0`).
  - **`Duration` (`D_i`):** Số ngày lịch thực hiện bao gồm cả ngày bắt đầu và ngày kết thúc (`(Target Date − Start Date) + 1`).
  - **`Ngày 82`** = hết ngày **`2027-02-20`** (hoàn thành bảo vệ Tuần 12 — nằm gọn trong khung 12 tuần = 84 ngày).
- **Quy đổi ngày từ chỉ số `t`:**
  - Ngày bắt đầu (`ES` / `LS`): `2026-12-01 + ES` ngày.
  - Ngày kết thúc (`EF` / `LF`): `2026-12-01 + (EF − 1)` ngày.
- **Tách phạm vi có điều kiện:**
  - **3 gói `[DỰ PHÒNG]`** (`2.4 / #8`, `4.6 / #17`, `6.2 / #22`) nằm ở trạng thái `Backlog` chờ xét kích hoạt sau Mốc 2 nên **không** đưa vào đường găng cơ sở.
  - **7 gói `[NGOÀI PV]`** (`2.5`, `2.6`, `3.5`, `4.5`, `4.7`, `6.3`, `6.4`) bị loại trừ tuyệt đối.

### 1.2. Công thức tính toán CPM trên mạng PDM (Precedence Diagram Method)

Mạng PDM cho phép 3 loại quan hệ chính kèm độ trễ dương (`+Lag`) hoặc gối đầu âm (`−Lead`): **`FS(k)`** (*Finish-to-Start*), **`SS(k)`** (*Start-to-Start*), và **`FF(k)`** (*Finish-to-Finish*). Với các công việc liên tục (không ngắt quãng giữa chừng):

1. **Lượt đi (*Forward Pass*) — Tìm `ES`, `EF`:**
   - Với công việc khởi đầu: $ES_i = 0$.
   - Với mỗi tiền nhiệm $u \xrightarrow{\text{type}(k)} v$:
     - Quan hệ `FS(k)`: $ES_v \ge EF_u + k$
     - Quan hệ `SS(k)`: $ES_v \ge ES_u + k$
     - Quan hệ `FF(k)`: $EF_v \ge EF_u + k \iff ES_v \ge EF_u + k - D_v$
   - $ES_v = \max(\text{các ràng buộc vào } v)$, và $EF_v = ES_v + D_v$.
   - Tổng thời gian dự án: $T_{\text{dự án}} = \max_i(EF_i)$.
2. **Lượt về (*Backward Pass*) — Tìm `LF`, `LS`:**
   - Với công việc cuối dự án: $LF_i = T_{\text{dự án}}$.
   - Với mỗi hậu nhiệm $u \xrightarrow{\text{type}(k)} v$:
     - Quan hệ `FS(k)`: $LF_u \le LS_v - k$
     - Quan hệ `SS(k)`: $LS_u \le LS_v - k \iff LF_u \le LS_v - k + D_u$
     - Quan hệ `FF(k)`: $LF_u \le LF_v - k$
   - $LF_u = \min(\text{các ràng buộc ra từ } u)$, và $LS_u = LF_u - D_u$.
3. **Thời gian dự trữ (*Float*) & Đường găng (*Critical Path*):**
   - **Tổng dự trữ (*Total Float*):** $TF_i = LS_i - ES_i = LF_i - EF_i$.
   - **Dự trữ tự do (*Free Float*):**
     $$FF_u = \min_{(u \to v)} \begin{cases} ES_v - k - EF_u & (\text{FS}(k)) \\ ES_v - k - ES_u & (\text{SS}(k)) \\ EF_v - k - EF_u & (\text{FF}(k)) \end{cases}$$
   - **Công việc găng (*Critical Activity*):** Công việc có $TF_i = 0$.

---

## Phần 2. Quan Hệ Phụ Thuộc & Sơ Đồ Mạng Công Việc PDM (21 Gói `[LÕI]`)

### 2.1. Bảng quan hệ phụ thuộc PDM (33 liên kết từ `02_bang_anh_xa_wbs_issues.md`)

| Tiền nhiệm (`u`) | Hậu nhiệm (`v`) | Loại & Lag/Lead | Ý nghĩa kỹ thuật & Đồng bộ lịch trình |
| :---: | :---: | :---: | :--- |
| `1.1` (`#1`) | `1.2` (`#2`) | `SS + 0` | Tổng quan & Tuyên bố phạm vi khởi động song song ngày đầu (`2026-12-01`). |
| `1.2` (`#2`) | `1.3` (`#3`) | `FS + 0` | Phân rã WBS ngay sau khi chốt Tuyên bố phạm vi (`2026-12-03`). |
| `1.3` (`#3`) | `1.4` (`#4`) | `FS + 7` | Khoảng chờ tổng hợp nhóm trước phiên rà soát Mốc 0 (cuối Tuần 2, `12–13/12`). |
| `1.4` (`#4`) | `2.1` (`#5`), `3.1` (`#9`), `4.1` (`#13`), `6.1` (`#21`) | `FS + 0` | Cổng **Mốc 0** thông qua (`2026-12-13`), mở đồng loạt 4 luồng công việc đầu Tuần 3 (`2026-12-14`). |
| `2.1` (`#5`), `3.1` (`#9`) | `2.2` (`#6`) | `SS + 2` | Chuẩn hóa LaTeX bắt đầu sau 2 ngày khi đã có lô mẫu đầu & khung parser. |
| `2.1` (`#5`), `3.1` (`#9`) | `2.3` (`#7`) | `SS + 4` | Bộ sinh SymPy khởi chạy sau khi có mẫu tham chiếu và module parser cơ bản. |
| `3.1` (`#9`) | `3.2` (`#10`) | `SS + 4` | Xây dựng Symbolic Verifier song song sau 4 ngày phát triển `LaTeX → SymPy`. |
| `3.1` (`#9`) | `3.3` (`#11`) | `SS + 5` | Thiết kế giao diện Tool-use khi chuẩn chuyển đổi biểu thức đã định hình. |
| `3.3` (`#11`) | `3.4` (`#12`) | `SS + 2` | Triển khai Sandbox cô lập sau 2 ngày có đặc tả giao diện gọi công cụ. |
| `2.2` (`#6`) | `4.2` (`#14`) | `FS − 2` | Kéo sớm Cold-start SFT 2 ngày cuối Tuần 4 (`2026-12-25`) theo phương án cân bằng tải `L07`. |
| `3.3` (`#11`) | `4.2` (`#14`) | `FS − 1` | Kéo sớm chuẩn bị prompt tool-call 1 ngày trước khi hoàn tất đóng gói parser gọi hàm. |
| `3.2` (`#10`), `3.4` (`#12`) | `4.3` (`#15`) | `FS + 0` | Hàm phần thưởng đa thành phần bắt đầu ngay sau khi Verifier & Sandbox đạt **Mốc 1** (`2026-12-27`). |
| `4.2` (`#14`) | `4.4` (`#16`) | `FS + 0` | Huấn luyện RLVR bắt đầu ngay sau khi checkpoint Cold-start SFT hoàn tất (`2027-01-05`). |
| `2.3` (`#7`) | `4.4` (`#16`) | `FS + 0` | Bộ sinh SymPy (gồm lô mở rộng đầu Tuần 5) cấp dữ liệu sạch cho quá trình RLVR. |
| `4.3` (`#15`) | `4.4` (`#16`) | `FS − 2` | Khởi tạo trainer/rollout config trước 2 ngày trong lúc hoàn tất test batch của Reward Function. |
| `2.2` (`#6`), `3.2` (`#10`), `4.1` (`#13`) | `5.1` (`#18`) | `FS + 0` | Đủ dữ liệu chuẩn hóa, Verifier và Baseline để viết pipeline đánh giá tự động. |
| `4.4` (`#16`) | `5.2` (`#19`) | `FS − 6` | Kéo sớm Ablation Study 6 ngày (`2027-01-19`) để viết script và chạy trước Baseline/SFT (`L10`). |
| `5.1` (`#18`) | `5.2` (`#19`) | `FS − 6` | Hoàn thiện phần chạy cấu hình Baseline/SFT song song 6 ngày cuối của `5.1`. |
| `5.2` (`#19`) | `5.3` (`#20`) | `FS − 4` | Phân tích định tính lỗi các cấu hình đầu trước 4 ngày khi Ablation hoàn tất. |
| `5.1` (`#18`) | `7.1` (`#23`) | `FS + 0` | Có kết quả & kịch bản đánh giá chuẩn làm đầu vào cho tài liệu tái lập `README.md`. |
| `6.1` (`#21`) | `7.1` (`#23`) | `FF + 0` | Theo dõi thực nghiệm & tài liệu kỹ thuật cùng đóng gói tại **Mốc 3 — Code Freeze** (`2027-02-14`). |
| `4.4` (`#16`) | `7.2` (`#24`) | `SS + 10` | Soạn trước khung báo cáo và chương phương pháp ở GĐ2 (`2027-01-15`, hành động `L13`). |
| `5.2` (`#19`) | `7.2` (`#24`) | `FF + 13` | Số liệu Ablation hoàn thành trước khi chốt bản cuối báo cáo & slide 13 ngày. |
| `5.3` (`#20`), `7.1` (`#23`) | `7.2` (`#24`) | `FF + 6` | Rà soát đồng nhất 100% số liệu `D4`–`D6`, tổng duyệt và bảo vệ sau Code Freeze 6 ngày (`2027-02-20`). |

### 2.2. Sơ đồ mạng công việc PDM (Activity-on-Node)

*(Đường viền đỏ đậm thể hiện các công việc găng có `TF = 0`; đường viền xanh đứt nét thể hiện công việc có dự trữ `TF > 0`.)*

```mermaid
flowchart LR
    classDef crit fill:#fff1f0,stroke:#d93f0b,stroke-width:2.5px,color:#1f2328
    classDef noncrit fill:#f0f7ff,stroke:#0969da,stroke-width:1.5px,stroke-dasharray:5 3,color:#1f2328
    classDef milestone fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#1f2328

    START(["START<br/>Ngày 0 (01/12)"]) --> W11["1.1 (#1) D=1<br/>ES=0 EF=1 | TF=0"]
    W11 -- "SS+0" --> W12["1.2 (#2) D=2<br/>ES=0 EF=2 | TF=0"]
    W12 -- "FS+0" --> W13["1.3 (#3) D=2<br/>ES=2 EF=4 | TF=0"]
    W13 -- "FS+7" --> W14["1.4 (#4) D=2<br/>ES=11 EF=13 | TF=0"]
    W14 --> M0{"MỐC 0<br/>Ngày 13"}

    M0 -- "FS+0" --> W21["2.1 (#5) D=8<br/>ES=13 EF=21 | TF=0"]
    M0 -- "FS+0" --> W31["3.1 (#9) D=7<br/>ES=13 EF=20 | TF=0"]
    M0 -- "FS+0" --> W41["4.1 (#13) D=8<br/>ES=13 EF=21 | TF=17"]
    M0 -- "FS+0" --> W61["6.1 (#21) D=63<br/>ES=13 EF=76 | TF=0"]

    W21 -- "SS+2" --> W22["2.2 (#6) D=11<br/>ES=15 EF=26 | TF=0"]
    W31 -- "SS+2" --> W22
    W21 -- "SS+4" --> W23["2.3 (#7) D=17<br/>ES=17 EF=34 | TF=1"]
    W31 -- "SS+4" --> W23

    W31 -- "SS+4" --> W32["3.2 (#10) D=10<br/>ES=17 EF=27 | TF=0"]
    W31 -- "SS+5" --> W33["3.3 (#11) D=7<br/>ES=18 EF=25 | TF=0"]
    W33 -- "SS+2" --> W34["3.4 (#12) D=7<br/>ES=20 EF=27 | TF=0"]

    W22 -- "FS-2" --> W42["4.2 (#14) D=11<br/>ES=24 EF=35 | TF=0"]
    W33 -- "FS-1" --> W42
    W32 -- "FS+0" --> W43["4.3 (#15) D=10<br/>ES=27 EF=37 | TF=0"]
    W34 -- "FS+0" --> W43

    W42 -- "FS+0" --> W44["4.4 (#16) D=20<br/>ES=35 EF=55 | TF=0"]
    W23 -- "FS+0" --> W44
    W43 -- "FS-2" --> W44

    W22 -- "FS+0" --> W51["5.1 (#18) D=17<br/>ES=27 EF=44 | TF=11"]
    W32 -- "FS+0" --> W51
    W41 -- "FS+0" --> W51

    W44 -- "FS-6" --> W52["5.2 (#19) D=20<br/>ES=49 EF=69 | TF=0"]
    W51 -- "FS-6" --> W52
    W52 -- "FS-4" --> W53["5.3 (#20) D=11<br/>ES=65 EF=76 | TF=0"]

    W51 -- "FS+0" --> W71["7.1 (#23) D=13<br/>ES=63 EF=76 | TF=0"]
    W61 -- "FF+0" --> W71

    W44 -- "SS+10" --> W72["7.2 (#24) D=37<br/>ES=45 EF=82 | TF=0"]
    W52 -- "FF+13" --> W72
    W53 -- "FF+6" --> W72
    W71 -- "FF+6" --> W72
    W72 --> FINISH(["END / BẢO VỆ<br/>Ngày 82 (20/02)"])

    class W11,W12,W13,W14,W21,W22,W31,W32,W33,W34,W42,W43,W44,W52,W53,W61,W71,W72 crit
    class W23,W41,W51 noncrit
    class M0 milestone
```

---

## Phần 3. Bảng Tính Toán CPM (`ES, EF, LS, LF, TF, FF`) Cho 21 Gói `[LÕI]`

### 3.1. Bảng kết quả tính toán chi tiết (`T_dự án = 82 ngày`)

| Mã WBS | Issue | Tên gói công việc | `D` (ngày) | `ES` | `EF` | `LS` | `LF` | `TF` | `FF` | Khung `ES → EF` | Lịch kế hoạch (`02_bang_anh_xa`) | Trạng thái găng |
| :---: | :---: | :--- | :---: | :-: | :-: | :-: | :-: | :-: | :-: | :---: | :---: | :---: |
| **`1.1`** | `#1` | Lập Tổng quan, Mục tiêu SMART & Stakeholders | 1 | 0 | 1 | 0 | 1 | **0** | **0** | `01/12 → 01/12` | `01/12 → 01/12` | **✅ Găng** |
| **`1.2`** | `#2` | Xây dựng Tuyên bố phạm vi (`In/Out-of-Scope`) | 2 | 0 | 2 | 0 | 2 | **0** | **0** | `01/12 → 02/12` | `01/12 → 02/12` | **✅ Găng** |
| **`1.3`** | `#3` | Phân rã WBS 3 cấp & Từ điển WBS | 2 | 2 | 4 | 2 | 4 | **0** | **0** | `03/12 → 04/12` | `03/12 → 04/12` | **✅ Găng** |
| **`1.4`** | `#4` | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | 2 | 11 | 13 | 11 | 13 | **0** | **0** | `12/12 → 13/12` | `12/12 → 13/12` | **✅ Găng** |
| **`2.1`** | `#5` | Thu thập & lọc dữ liệu Giải tích một biến | 8 | 13 | 21 | 13 | 21 | **0** | **0** | `14/12 → 21/12` | `14/12 → 21/12` | **✅ Găng (`⚠️`)** |
| **`2.2`** | `#6` | Chuẩn hóa bài toán & đáp án LaTeX (`\boxed{...}`) | 11 | 15 | 26 | 15 | 26 | **0** | **0** | `16/12 → 26/12` | `16/12 → 26/12` | **✅ Găng** |
| **`2.3`** | `#7` | Xây dựng bộ sinh bài toán Giải tích bằng SymPy | 17 | 17 | 34 | 18 | 35 | **1** | **1** | `18/12 → 03/01` | `18/12 → 03/01` | Không (`⚠️`) |
| **`3.1`** | `#9` | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ | 7 | 13 | 20 | 13 | 20 | **0** | **0** | `14/12 → 20/12` | `14/12 → 20/12` | **✅ Găng** |
| **`3.2`** | `#10` | Bộ kiểm chứng tương đương ký hiệu (*Symbolic Verifier*) | 10 | 17 | 27 | 17 | 27 | **0** | **0** | `18/12 → 27/12` | `18/12 → 27/12` | **✅ Găng (`⚠️`)** |
| **`3.3`** | `#11` | Giao diện gọi công cụ SymPy cho LLM (*Tool-use*) | 7 | 18 | 25 | 18 | 25 | **0** | **0** | `19/12 → 25/12` | `19/12 → 25/12` | **✅ Găng** |
| **`3.4`** | `#12` | Cô lập Sandbox & giới hạn tài nguyên | 7 | 20 | 27 | 20 | 27 | **0** | **0** | `21/12 → 27/12` | `21/12 → 27/12` | **✅ Găng (`⚠️`)** |
| **`4.1`** | `#13` | Thiết lập Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | 8 | 13 | 21 | 30 | 38 | **17** | **6** | `14/12 → 21/12` | `20/12 → 27/12` | Không |
| **`4.2`** | `#14` | Huấn luyện Cold-start SFT (`LoRA/QLoRA`) gọi tool | 11 | 24 | 35 | 24 | 35 | **0** | **0** | `25/12 → 04/01` | `25/12 → 04/01` | **✅ Găng (`⚠️`)** |
| **`4.3`** | `#15` | Thiết kế hàm phần thưởng đa thành phần | 10 | 27 | 37 | 27 | 37 | **0** | **0** | `28/12 → 06/01` | `28/12 → 06/01` | **✅ Găng** |
| **`4.4`** | `#16` | Triển khai huấn luyện RLVR (`GRPO/PPO`) với Verifier | 20 | 35 | 55 | 35 | 55 | **0** | **0** | `05/01 → 24/01` | `05/01 → 24/01` | **✅ Găng (`⚠️`)** |
| **`5.1`** | `#18` | Pipeline đánh giá tự động (`Pass@1`, `Tool Error`) | 17 | 27 | 44 | 38 | 55 | **11** | **11** | `28/12 → 13/01` | `08/01 → 24/01` | Không |
| **`5.2`** | `#19` | Thực nghiệm Ablation Study (5 cấu hình đối chứng) | 20 | 49 | 69 | 49 | 69 | **0** | **0** | `19/01 → 07/02` | `19/01 → 07/02` | **✅ Găng (`⚠️`)** |
| **`5.3`** | `#20` | Phân tích định tính lỗi & nghiên cứu tình huống | 11 | 65 | 76 | 65 | 76 | **0** | **0** | `04/02 → 14/02` | `04/02 → 14/02` | **✅ Găng** |
| **`6.1`** | `#21` | Tái lập & theo dõi thực nghiệm (`Config, Seed, Log`) | 63 | 13 | 76 | 13 | 76 | **0** | **0** | `14/12 → 14/02` | `14/12 → 14/02` | **✅ Găng** *(xuyên suốt)* |
| **`7.1`** | `#23` | Tài liệu kỹ thuật & hướng dẫn tái lập (`README.md`) | 13 | 63 | 76 | 63 | 76 | **0** | **0** | `02/02 → 14/02` | `02/02 → 14/02` | **✅ Găng** |
| **`7.2`** | `#24` | Báo cáo khoa học tổng kết & Slide bảo vệ | 37 | 45 | 82 | 45 | 82 | **0** | **0** | `15/01 → 20/02` | `15/01 → 20/02` | **✅ Găng** |

### 3.2. Kiểm chứng sự khớp nối giữa CPM và lịch kế hoạch sau cân bằng tải

1. **Tất cả 21 gói `[LÕI]` đều nằm trong vùng khả thi `[ES, LF]`:**
   - **Gói `4.1` (`#13` — Baseline LLM):** Có `ES = 13`, `EF = 21`, nhưng `TF = 17` ngày (`LF = 38`). Nhờ quỹ dự trữ này (và ràng buộc phải xong tại `Mốc 1` = ngày 27), nhóm xếp lịch thực tế `2026-12-20 → 2026-12-27` (`[19, 27]`) để tránh trùng thời điểm Diệu khởi tạo môi trường đầu Tuần 3 mà vẫn kịp **Mốc 1**.
   - **Gói `5.1` (`#18` — Pipeline đánh giá tự động):** Có `ES = 27`, `EF = 44`, `LS = 38`, `LF = 55` (`TF = 11`, `FF = 11`). Lịch kế hoạch `2027-01-08 → 2027-01-24` (`[38, 55]`) sử dụng đúng `11` ngày Free Float để Hằng tập trung làm xong đúng hạn **Mốc 2** mà không đẩy lùi ngày bắt đầu của `5.2`.
   - **Gói `2.3` (`#7` — Bộ sinh SymPy):** Có `TF = 1`, `FF = 1` (`EF = 34`, `LF = 35`), nghĩa là phần mở rộng sinh biến thể đầu Tuần 5 (`2027-01-03`) tối đa chỉ được phép trễ **1 ngày** trước khi chạm ngày bắt đầu `4.4` (`2027-01-05`).
2. **Tổng thời lượng dự án:** $T_{\text{dự án}} = 82\text{ ngày}$ (`2026-12-01` → `2027-02-20`), bảo đảm hoàn tất **Code Freeze (Mốc 3)** vào cuối Tuần 11 (`Ngày 76` = `2027-02-14`) và **Bảo vệ Tuần 12** (`Ngày 82` = `2027-02-20`), dư **2 ngày** so với trần 12 tuần (`84` ngày).

---

## Phần 4. Xác Định Đường Găng (Critical Path) & Khuyến Nghị Kiểm Soát

### 4.1. Các chuỗi đường găng (`TF = 0`) của dự án

Vì dự án triển khai song song 2 khối nền tảng (`D1` dữ liệu & `D2` SymPy) tại Giai đoạn 1 và đồng bộ đóng băng mã nguồn tại Mốc 3, mạng PDM tồn tại **01 Đường găng kỹ thuật chính** cùng các nhánh găng song song hội tụ tại `4.4` và `7.2`:

1. **Đường găng kỹ thuật chính (Luồng Dữ liệu → SFT → RLVR → Ablation → Báo cáo — 82 ngày):**
   $$\mathbf{1.1 / 1.2 \rightarrow 1.3 \rightarrow 1.4\;(\text{Mốc 0}) \rightarrow 2.1 \xrightarrow{\text{SS+2}} 2.2 \xrightarrow{\text{FS-2}} 4.2 \rightarrow 4.4\;(\text{Mốc 2}) \xrightarrow{\text{FS-6}} 5.2 \xrightarrow{\text{FS-4}} 5.3\;(\text{Mốc 3}) \xrightarrow{\text{FF+6}} 7.2\;(\text{Bảo vệ})}$$
2. **Nhánh găng song song khối SymPy & Reward (hội tụ vào `4.4`):**
   - `1.4 → 3.1 → 3.3 → 4.2 → 4.4` *(qua chuẩn Tool-use `#11`)*
   - `1.4 → 3.1 → 3.2 / 3.4 → 4.3 → 4.4` *(qua Verifier `#10` & Sandbox `#12` tại Mốc 1)*
3. **Nhánh găng theo dõi xuyên suốt & tài liệu tái lập (hội tụ vào Code Freeze `Ngày 76`):**
   - `1.4 → 6.1 (xuyên suốt 63 ngày) → 7.1 (FF+0 tại Ngày 76) → 7.2 (FF+6 tại Ngày 82)`.

### 4.2. Nhận diện rủi ro trên Đường găng & Điểm giao tiếp sang phần tiếp theo

- **6/7 gói rủi ro PERT cao (`⚠️`) nằm trực tiếp trên Đường găng (`TF = 0`):** **`2.1` (`#5`), `3.2` (`#10`), `3.4` (`#12`), `4.2` (`#14`), `4.4` (`#16`) và `5.2` (`#19`)**. Điều này đồng nghĩa bất kỳ sự cố nào (nguồn dữ liệu lỗi, *false negative* của Verifier, treo Sandbox, tràn VRAM hoặc RLVR hội tụ chậm) vượt quá giới hạn ngày kết thúc sẽ làm **trượt trực tiếp `Mốc 2`, `Code Freeze` hoặc `Tuần 12`**.
- **Gói `2.3` (`#7`, `⚠️`) chỉ còn `TF = 1 ngày`:** Cần kiểm soát chặt lịch kết thúc lô mở rộng ở đầu Tuần 5 (`03/01/2027`) để không ảnh hưởng ngày khởi chạy `4.4` (`05/01/2027`).
- **Đầu vào cho phần Z-score & Nén tiến độ (của Nguyễn Thị Diệu):**
  - Thời lượng đường găng cơ sở hiện tại là **`82 ngày`** so với trần học kỳ **`84 ngày`** (12 tuần).
  - Các gói trọng tâm cần đánh giá xác suất (`Z-score`) và phân tích phương án *Fast Tracking* / *Crashing* nếu phát sinh trễ là: **`4.4` (`20 ngày`)**, **`5.2` (`20 ngày`)**, **`4.2` (`11 ngày`)** và **`5.3` (`11 ngày`)**.

---

## Phần 5. Phân Tích Xác Suất Hoàn Thành Tiến Độ (Z-Score) *(Phần phụ trách của Nguyễn Thị Diệu)*

> **Ghi chú bàn giao nội bộ:** Phần 1–4 (CPM, tính `ES, EF, LS, LF, TF, FF`, vẽ mạng PDM và xác định Đường găng) đã được **Lê Việt Du** hoàn thành đồng bộ theo phân công Task 04. **Nguyễn Thị Diệu** tiếp tục bổ sung phần tính **`Z-score`** (xác suất hoàn thành dự án trong mốc 84 ngày / 12 tuần dựa trên độ lệch chuẩn các công việc găng) tại mục này.
### 5.1. Cách tính đơn giản

Mục tiêu của phần này là kiểm tra xem **nhóm có chắc chắn làm xong kịp hạn 12 tuần hay không**:

- **Thời gian dự kiến hiện tại:** **82 ngày** (từ `2026-12-01` đến `2027-02-20`, ngày bảo vệ).
- **Hạn chót mục tiêu (12 tuần):** **84 ngày** (dư **2 ngày** đệm an toàn).
- **Độ dao động (rủi ro trễ) trên đường găng:** Lấy phương sai ($\sigma^2$) của các việc trên đường găng cộng lại rồi lấy căn bậc 2 để ra độ lệch chuẩn ($\sigma$) theo **giờ**. Sau đó chia cho năng suất làm việc trung bình của cả nhóm là **7.68 giờ/ngày** (theo File 01) để đổi sang **ngày**.
- **Chỉ số Z-score:** Lấy **(Hạn chót − Thời gian dự kiến)** chia cho **độ lệch chuẩn theo ngày**. Số dư càng lớn so với mức dao động thì khả năng kịp hạn càng cao.

### 5.2. Bảng rủi ro các công việc trên đường găng

*(Số liệu lấy từ File 02 của Task 03 và File 01 của Task 04.)*

| Mã WBS | Issue | Tên công việc | Số ngày | `O` (h) | `M` (h) | `P` (h) | `E` (h) | Độ lệch `σ` (h) | Phương sai `σ²` | Mức rủi ro |
| :---: | :---: | :--- | :---: | :-: | :-: | :-: | :-: | :-: | :-: | :---: |
| `1.1` | `#1` | Tổng quan, Mục tiêu SMART & Stakeholders | 1 | 6 | 8 | 10 | 8.00 | 0.67 | 0.44 | Thấp |
| `1.2` | `#2` | Tuyên bố phạm vi (`In/Out-of-Scope`) | 2 | 6 | 7 | 11 | 7.50 | 0.83 | 0.69 | Thấp |
| `1.3` | `#3` | Phân rã WBS 3 cấp & Từ điển WBS | 2 | 6 | 8 | 10 | 8.00 | 0.67 | 0.44 | Thấp |
| `1.4` | `#4` | Ma trận RACI & Kiểm soát phạm vi | 2 | 6 | 8 | 10 | 8.00 | 0.67 | 0.44 | Thấp |
| `2.1` | `#5` | Thu thập & lọc dữ liệu Giải tích một biến | 8 | 12 | 19 | 32 | 20.00 | 3.33 | 11.11 | **Cao ⚠️** |
| `2.2` | `#6` | Chuẩn hóa bài toán & đáp án LaTeX | 11 | 17 | 22 | 27 | 22.00 | 1.67 | 2.78 | TB |
| **`4.2`** | `#14` | **Huấn luyện Cold-start SFT (`LoRA/QLoRA`)** | **11** | 11 | 17 | 29 | 18.00 | **3.00** | **9.00** | **Rất cao ⚠️** |
| **`4.4`** | `#16` | **Huấn luyện RLVR (`GRPO/PPO`) với SymPy** | **20** | 14 | 21 | 34 | 22.00 | **3.33** | **11.11** | **Rất cao ⚠️** |
| **`5.2`** | `#19` | **Thực nghiệm Ablation Study (5 cấu hình)** | **20** | 18 | 29 | 46 | 30.00 | **4.67** | **21.78** | **Rất cao ⚠️** |
| **`5.3`** | `#20` | **Phân tích định tính lỗi & tình huống** | **11** | 19 | 24 | 29 | 24.00 | 1.67 | 2.78 | TB |
| `7.2` | `#24` | Báo cáo khoa học tổng kết & Slide bảo vệ | 37 | 36 | 41 | 46 | 41.00 | 1.67 | 2.78 | TB |
| **TỔNG** | **11 gói** | **Chuỗi đường găng (`1.1 → 7.2`)** | **82 ngày** | — | — | — | **208.50** | **7.96** | **63.35** | **4 gói chính** |

- **Độ lệch chuẩn đường găng (theo giờ):** $\sqrt{63.35} \approx \mathbf{7.96\text{ giờ}}$.
- **Đổi sang ngày lịch:** $7.96 / 7.68 \approx \mathbf{1.04\text{ ngày}}$.
- *Điểm cần chú ý:* Riêng 4 gói **`4.2`, `4.4`, `5.2`, `5.3`** chiếm tới **70.5%** tổng rủi ro (`44.67 / 63.35`), chủ yếu vì phụ thuộc thời gian chạy GPU và quá trình huấn luyện mô hình.

### 5.3. Bảng kết quả khả năng kịp hạn

| Mốc thời gian cần hoàn thành | Số ngày dư | Z-score | Khả năng kịp hạn | Đánh giá |
| :--- | :---: | :---: | :---: | :--- |
| **82 ngày** (`2027-02-20` — Ngày bảo vệ) | `0 ngày` | **0.00** | **50.00%** | Không có ngày dư, dễ bị động nếu trễ nhẹ |
| **83 ngày** (`2027-02-21` — Trễ 1 ngày) | `+1 ngày` | **+0.96** | **83.15%** | Khá an toàn |
| **84 ngày** (`2027-02-22` — Đúng 12 tuần) | `+2 ngày` | **+1.92** | **97.26%** | **Rất chắc chắn** |
| **85 ngày** (`2027-02-23` — Trễ 3 ngày) | `+3 ngày` | **+2.88** | **99.80%** | Gần như chắc chắn |

> **Kết luận:** Nhóm có **97.26%** khả năng hoàn thành dự án trong khung **12 tuần (84 ngày)**. Tuy nhiên, vì ngày bảo vệ rơi đúng vào **ngày 82** (khả năng kịp tự nhiên là **50%**), nhóm vẫn cần làm gối đầu (Fast Tracking) và chuẩn bị sẵn phương án thuê thêm GPU (Crashing) ở **File 03** để chắc chắn giữ đúng mốc **Code Freeze (`2027-02-14`)** và **Bảo vệ (`2027-02-20`)**.