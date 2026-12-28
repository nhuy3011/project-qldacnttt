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

- **Đơn vị tính CPM:** **Ngày lịch (`days`)** theo quy ước nửa mở chuẩn `[Start_day, Finish_day)`, trong đó:
  - **`Ngày 0`** = đầu ngày **`2026-12-01`** (khởi động `Mốc 0`).
  - **`Duration` (`D_i`):** Số ngày lịch thực hiện bao gồm cả ngày bắt đầu và ngày kết thúc (`(Target Date − Start Date) + 1`).
  - **`Ngày 82`** = hết ngày **`2027-02-20`** (hoàn thành bảo vệ Tuần 12 — hạn NCKH 82 ngày; 84 ngày chỉ là trần 12 tuần, không phải hạn đã duyệt).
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

## Phần 2. Quan hệ phụ thuộc và sơ đồ PDM (21 gói lõi)

### 2.1. Danh sách 38 liên kết kỹ thuật/cổng

Đối chiếu File 01 và Issue Task 02: 33 liên kết trước đây + 4 liên kết trực tiếp đã có trong Issue (#2→#5/#9/#13, #1→#21) + #5→#13 SS+6. Những liên kết trực tiếp có thể dư về toán học nhưng giữ để truy vết. Các cổng bổ sung là logic lịch, không giả định mọi quan hệ đều đã được cấu hình native trên Projects.

| Tiền nhiệm | Hậu nhiệm | Quan hệ (ngày) |
|---|---|---|
| 1.1 (#1) | 1.2 (#2) | SS+0 |
| 1.2 (#2) | 1.3 (#3) | FS+0 |
| 1.3 (#3) | 1.4 (#4) | FS+7 |
| 1.4 (#4) | 2.1 (#5) | FS+0 |
| 1.4 (#4) | 3.1 (#9) | FS+0 |
| 1.4 (#4) | 4.1 (#13) | FS+0 |
| 1.4 (#4) | 6.1 (#21) | FS+0 |
| 1.2 (#2) | 2.1 (#5) | FS+0 |
| 1.2 (#2) | 3.1 (#9) | FS+0 |
| 1.2 (#2) | 4.1 (#13) | FS+0 |
| 1.1 (#1) | 6.1 (#21) | FS+0 |
| 2.1 (#5) | 2.2 (#6) | SS+2 |
| 3.1 (#9) | 2.2 (#6) | SS+2 |
| 2.1 (#5) | 2.3 (#7) | SS+4 |
| 3.1 (#9) | 2.3 (#7) | SS+4 |
| 3.1 (#9) | 3.2 (#10) | SS+4 |
| 3.1 (#9) | 3.3 (#11) | SS+5 |
| 3.3 (#11) | 3.4 (#12) | SS+2 |
| 2.1 (#5) | 4.1 (#13) | SS+6 |
| 2.2 (#6) | 4.2 (#14) | FS-2 |
| 3.3 (#11) | 4.2 (#14) | FS-1 |
| 3.2 (#10) | 4.3 (#15) | FS+0 |
| 3.4 (#12) | 4.3 (#15) | FS+0 |
| 4.2 (#14) | 4.4 (#16) | FS+0 |
| 2.3 (#7) | 4.4 (#16) | FS+0 |
| 4.3 (#15) | 4.4 (#16) | FS-2 |
| 2.2 (#6) | 5.1 (#18) | FS+0 |
| 3.2 (#10) | 5.1 (#18) | FS+0 |
| 4.1 (#13) | 5.1 (#18) | FS+0 |
| 4.4 (#16) | 5.2 (#19) | FS-6 |
| 5.1 (#18) | 5.2 (#19) | FS-6 |
| 5.2 (#19) | 5.3 (#20) | FS-4 |
| 5.1 (#18) | 7.1 (#23) | FS+0 |
| 6.1 (#21) | 7.1 (#23) | FF+0 |
| 4.4 (#16) | 7.2 (#24) | SS+10 |
| 5.2 (#19) | 7.2 (#24) | FF+13 |
| 5.3 (#20) | 7.2 (#24) | FF+6 |
| 7.1 (#23) | 7.2 (#24) | FF+6 |

### 2.2. Mạng Activity-on-Node

```mermaid
flowchart TD
    T1["1.1 (#1) D=1<br/>ES=0 EF=1 TF=0"]:::crit
    T2["1.2 (#2) D=2<br/>ES=0 EF=2 TF=0"]:::crit
    T3["1.3 (#3) D=2<br/>ES=2 EF=4 TF=0"]:::crit
    T4["1.4 (#4) D=2<br/>ES=11 EF=13 TF=0"]:::crit
    T5["2.1 (#5) D=8<br/>ES=13 EF=21 TF=0"]:::crit
    T6["2.2 (#6) D=11<br/>ES=15 EF=26 TF=0"]:::crit
    T7["2.3 (#7) D=17<br/>ES=17 EF=34 TF=1"]
    T9["3.1 (#9) D=7<br/>ES=13 EF=20 TF=0"]:::crit
    T10["3.2 (#10) D=10<br/>ES=17 EF=27 TF=0"]:::crit
    T11["3.3 (#11) D=7<br/>ES=18 EF=25 TF=0"]:::crit
    T12["3.4 (#12) D=7<br/>ES=20 EF=27 TF=0"]:::crit
    T13["4.1 (#13) D=8<br/>ES=19 EF=27 TF=11"]
    T14["4.2 (#14) D=11<br/>ES=24 EF=35 TF=0"]:::crit
    T15["4.3 (#15) D=10<br/>ES=27 EF=37 TF=0"]:::crit
    T16["4.4 (#16) D=20<br/>ES=35 EF=55 TF=0"]:::crit
    T18["5.1 (#18) D=17<br/>ES=27 EF=44 TF=11"]
    T19["5.2 (#19) D=20<br/>ES=49 EF=69 TF=0"]:::crit
    T20["5.3 (#20) D=11<br/>ES=65 EF=76 TF=0"]:::crit
    T21["6.1 (#21) D=63<br/>ES=13 EF=76 TF=0"]:::crit
    T23["7.1 (#23) D=13<br/>ES=63 EF=76 TF=0"]:::crit
    T24["7.2 (#24) D=37<br/>ES=45 EF=82 TF=0"]:::crit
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
    classDef crit fill:#ffd5d5,stroke:#b91c1c,color:#222,stroke-width:2px
```

Màu đỏ: TF = 0 theo mạng kỹ thuật (không bao gồm 3 gói dự phòng). Các quan hệ và giải thích Hard/Soft/Gate có tại File 01. Với FF, thời điểm kết thúc bị ràng buộc, không buộc toàn bộ hoạt động sau phải đợi hoạt động trước kết thúc mới bắt đầu.

## Phần 3. Bảng kết quả CPM (đơn vị ngày lịch, Day 0 = 01/12/2026)

| WBS | Issue | D | ES | EF | LS | LF | TF | FF | Kế hoạch S–F (nửa mở) | Phân loại |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1.1 | #1 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0–1 | Găng |
| 1.2 | #2 | 2 | 0 | 2 | 0 | 2 | 0 | 0 | 0–2 | Găng |
| 1.3 | #3 | 2 | 2 | 4 | 2 | 4 | 0 | 0 | 2–4 | Găng |
| 1.4 | #4 | 2 | 11 | 13 | 11 | 13 | 0 | 0 | 11–13 | Găng |
| 2.1 | #5 | 8 | 13 | 21 | 13 | 21 | 0 | 0 | 13–21 | Găng |
| 2.2 | #6 | 11 | 15 | 26 | 15 | 26 | 0 | 0 | 15–26 | Găng |
| 2.3 | #7 | 17 | 17 | 34 | 18 | 35 | 1 | 1 | 17–34 | Cận găng |
| 3.1 | #9 | 7 | 13 | 20 | 13 | 20 | 0 | 0 | 13–20 | Găng |
| 3.2 | #10 | 10 | 17 | 27 | 17 | 27 | 0 | 0 | 17–27 | Găng |
| 3.3 | #11 | 7 | 18 | 25 | 18 | 25 | 0 | 0 | 18–25 | Găng |
| 3.4 | #12 | 7 | 20 | 27 | 20 | 27 | 0 | 0 | 20–27 | Găng |
| 4.1 | #13 | 8 | 19 | 27 | 30 | 38 | 11 | 0 | 19–27 | Cổng mốc |
| 4.2 | #14 | 11 | 24 | 35 | 24 | 35 | 0 | 0 | 24–35 | Găng |
| 4.3 | #15 | 10 | 27 | 37 | 27 | 37 | 0 | 0 | 27–37 | Găng |
| 4.4 | #16 | 20 | 35 | 55 | 35 | 55 | 0 | 0 | 35–55 | Găng |
| 5.1 | #18 | 17 | 27 | 44 | 38 | 55 | 11 | 11 | 38–55 | Cổng mốc |
| 5.2 | #19 | 20 | 49 | 69 | 49 | 69 | 0 | 0 | 49–69 | Găng |
| 5.3 | #20 | 11 | 65 | 76 | 65 | 76 | 0 | 0 | 65–76 | Găng |
| 6.1 | #21 | 63 | 13 | 76 | 13 | 76 | 0 | 0 | 13–76 | Găng |
| 7.1 | #23 | 13 | 63 | 76 | 63 | 76 | 0 | 0 | 63–76 | Găng |
| 7.2 | #24 | 37 | 45 | 82 | 45 | 82 | 0 | 0 | 45–82 | Găng |

- Forward/backward pass: với trọng số w(FS)=D(u)+k, w(SS)=k, w(FF)=D(u)-D(v)+k, ES(v)=max(ES(u)+w); LS(u)=min(LS(v)-w, 82-D(u)); FF(u)=min(82-EF(u), ES(v)-ES(u)-w). Khởi tạo ES=0, LS=82-D. Tất cả 38 liên kết thỏa ES và 21/21 gói kế hoạch thỏa ràng buộc; không có chu trình hay float âm.
- #13 (4.1): ES=19, EF=27, LS=30, LF=38, TF=11, FF=0 (đúng quan hệ SS+6 từ #5; không phải TF=17). #18 (5.1): ES=27, EF=44, LS=38, LF=55, TF=11, FF=11; kế hoạch từ ngày 38 đến 55 đã dùng hết 11 ngày float. #7: TF=FF=1 ngày. 18/21 gói TF=0.
- CPM kỹ thuật khác lịch sau cân bằng nguồn lực: release #18 ngày 38 và #23 ngày 63; deadline #13 ngày 27 (M1), #18 và #16 ngày 55 (M2); M3 ngày 76; bảo vệ NCKH ngày 82. Khi thêm các release/deadline này, #13/#18 không còn dư địa theo mốc (TF lịch có ràng buộc = 0); tổng 20 gói TF=0 và #7 còn 1 ngày. #7 yêu cầu bộ sinh nền tại M1, phần mở rộng đến 03/01; không được hiểu là M1 đã nghiệm thu toàn bộ #7. #21 là LOE/Hammock; độ dài 63 ngày là cửa sổ hỗ trợ, không phải chuỗi kỹ thuật 63 ngày nối tiếp.
- Mốc NCKH: M0 13/12/2026, M1 27/12/2026, M2 24/01/2027, M3 14/02/2027, bảo vệ 20/02/2027. Không đổi mốc vì BTL CSE392 bảo vệ 15/01/2027 (M_FINAL 14/01).

## Phần 4. Đường găng (Critical Path)

Chuỗi kỹ thuật chính (các cạnh chặt, tổng thời lượng 82 ngày, tính theo PDM chứ không cộng Duration):

**1.1 —SS+0→ 1.2 —FS+0→ 1.3 —FS+7→ 1.4 —FS+0→ 2.1 —SS+2→ 2.2 —FS−2→ 4.2 —FS+0→ 4.4 —FS−6→ 5.2 —FS−4→ 5.3 —FF+6→ 7.2.**

- Nhánh song song: 1.4→3.1→3.3→4.2→4.4; 1.4→3.1→3.2→4.3→4.4; 1.4→3.1→3.3→3.4→4.3→4.4. #9→#6 cũng chặt. Từ #16 có SS+10→#24 và #19 có FF+13→#24; #20 FF+6→#24. Cần giám sát tất cả nhánh chặt, không chỉ chuỗi chính.
- Nhánh kiểm soát mốc: 1.4→6.1→7.1→7.2 (FF+0, FF+6), gắn LOE và tài liệu tái lập tại M3; sẽ duy trì ngày kết thúc nếu chỉ nén nhánh kỹ thuật.
- 6/7 gói PERT rủi ro cao trên TF=0: #5, #10, #12, #14, #16, #19; #7 cận găng. #13/#18 cần theo dõi deadline cổng riêng. Không suy ra mọi sự tăng Duration ở hoạt động SS đều lập tức làm trượt dự án; phải chạy lại mạng khi thay đổi, đo GPU và giữ tiêu chí nghiệm thu.

## Phần 5. Z-score thời lượng — phân tích kịch bản (rà soát FINAL-01, đợt 05)

### 5.1. Mô hình và giả định

PERT Task 03 là person-hours, chưa có O/M/P theo ngày; không dùng tổng công suất cả nhóm 7,68 h/ngày để chia trực tiếp sigma của chuỗi găng. Giả định minh họa công suất hiệu dụng của từng gói cố định, duration tỷ lệ effort: E_D=D, sigma_D=(P−O)/6 × D/E. Đơn vị sigma_D là ngày, variance ngày²; giả định các biến độc lập, lag cố định, xấp xỉ chuẩn và một nhánh cố định. Chưa có dữ liệu đo độ biến động GPU/chờ/LOE; không phải xác suất chính xác toàn mạng.

Trong PDM, SS không cộng D tiền nhiệm vào chiều dài đường đi; FF trừ D hậu nhiệm khi tính start rồi cộng lại khi tính finish. Chuỗi chính trên cho T = D2+D3+D4+D6+D14+D16+D19+D20 + (7+2−2−6−4+6) = 79+3 = 82 ngày. #1, #5, #24 không đóng góp trực tiếp vào biểu thức của nhánh cố định này (vẫn cần quản lý vì các nhánh khác có thể chi phối).

### 5.2. Bảng phương sai của 8 thành phần duration trong nhánh

| WBS/Issue | D (ngày) | O (h) | M (h) | P (h) | E (h) | sigma_D (ngày) | variance (ngày²) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.2 (#2) | 2 | 6 | 7 | 11 | 7.50 | 0.2222 | 0.0494 |
| 1.3 (#3) | 2 | 6 | 8 | 10 | 8.00 | 0.1667 | 0.0278 |
| 1.4 (#4) | 2 | 6 | 8 | 10 | 8.00 | 0.1667 | 0.0278 |
| 2.2 (#6) | 11 | 17 | 22 | 27 | 22.00 | 0.8333 | 0.6944 |
| 4.2 (#14) | 11 | 11 | 17 | 29 | 18.00 | 1.8333 | 3.3611 |
| 4.4 (#16) | 20 | 14 | 21 | 34 | 22.00 | 3.0303 | 9.1827 |
| 5.2 (#19) | 20 | 18 | 29 | 46 | 30.00 | 3.1111 | 9.6790 |
| 5.3 (#20) | 11 | 19 | 24 | 29 | 24.00 | 0.7639 | 0.5835 |
| **Tổng** | **79 + 3 lag/lead** | — | — | — | — | **4.8586** | **23.6058** |

### 5.3. Kết quả Z-score (Z = (hạn − 82)/4.8586)

| Hạn (ngày index) | Ngày kết thúc | Z | Phi(Z), xác suất nhánh |
|---:|---|---:|---:|
| 82 | 20/02/2027 (hạn NCKH) | 0.0000 | 50.00% |
| 83 | 21/02/2027 | 0.2058 | 58.15% |
| 84 | 22/02/2027 (trần 12 tuần) | 0.4116 | 65.97% |
| 85 | 23/02/2027 (nhạy cảm) | 0.6175 | 73.15% |

Kết luận: hạn NCKH không có buffer lịch; 50% là minh họa cho nhánh cố định, không được công bố là xác suất hoàn thành toàn mạng. Mạng có nhiều nhánh đồng găng, release và deadline; nhánh găng có thể chuyển, xác suất toàn mạng không vượt xác suất của riêng nhánh nếu cùng giả định. Để có xác suất toàn mạng đáng tin cậy cần O/M/P duration thực, lịch GPU, tương quan và chạy mô phỏng PDM. Ưu tiên bảo vệ M1/M2, kiểm thử đầu vào, theo dõi #14/#16/#19, xử lý CR khi vượt mốc; không tự đổi mốc. Số Z effort ở Task 03 là đại lượng khác.
