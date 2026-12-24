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

## Phần 2. Bảng Tổng Hợp Kết Quả Rà Soát (`S01`–`S12`)

| Mã | Tiêu chí kiểm tra (rút gọn) | Nhóm | Trạng thái | Tệp / Phần minh chứng chính | Người phụ trách / Rà soát |
| :-: | :--- | :-: | :-: | :--- | :--- |
| `S01` | Bao phủ 100% 21 gói `[LÕI]`, tách 3 `[DỰ PHÒNG]`, loại 7 `[NGOÀI PV]` | A | ✅ Đạt | File 01 Phần 2; File 02 Phần 1.1; File 03 Phần 2.1 & 2.3 | Ngô Thị Thanh Vân / Ý |
| `S02` | Quy đổi `Effort (h) → Duration (ngày)` đúng công suất `FF = 0.75` & thời gian chờ GPU | A | ✅ Đạt | File 01 Phần 1 & 2 (`82` ngày lịch) ↔ Task 03 (`630.0 h` / `500.0 h`) | Ngô Thị Thanh Vân / Ý |
| `S03` | Đủ 33 liên kết phụ thuộc PDM (`FS`, `SS`, `FF` kèm Lead/Lag), phân loại Hard/Soft/Gate | A | ✅ Đạt | File 01 Phần 3; File 02 Phần 2.1 ↔ `02_bang_anh_xa_wbs_issues.md` | Vân & Du / Ý |
| `S04` | Sơ đồ mạng PDM (Activity-on-Node) đủ 21 gói `[LÕI]`, phân biệt Găng / Không găng | B | ✅ Đạt | File 02 Phần 2.2 (Sơ đồ Mermaid PDM + Mốc 0 & Bảo vệ) | Lê Việt Du / Ý |
| `S05` | Tính đúng `ES, EF, LS, LF, TF, FF`; `T_dự án = 82 ngày ≤ 84 ngày`, giữ vững `Code Freeze` | B | ✅ Đạt | File 02 Phần 1.2, 3.1 & 3.2 (đã kiểm chứng lại 21/21 gói) | Lê Việt Du / Ý |
| `S06` | Xác định đúng Đường găng (`TF = 0`) & đối chiếu 6/7 gói rủi ro PERT `⚠️` trên Đường găng | B | ✅ Đạt | File 02 Phần 4.1 & 4.2 (`2.1, 3.2, 3.4, 4.2, 4.4, 5.2` găng; `2.3` `TF=1`) | Lê Việt Du / Ý |
| `S07` | Phân tích xác suất hoàn thành tiến độ theo phân phối chuẩn (**`Z-score`**) | B | ⏳ Chưa xong | File 02 Phần 5 *(hiện mới có ghi chú bàn giao chờ bổ sung)* | **Nguyễn Thị Diệu** |
| `S08` | Biểu đồ Gantt 12 tuần trực quan đủ 21 gói `[LÕI]`, 3 `[DỰ PHÒNG]` & 5 mốc kiểm soát | C | ✅ Đạt | File 03 Phần 1 (`2026-12-01` → `2027-02-20`) | Nguyễn Thị Hằng / Ý |
| `S09` | Schedule Baseline v1.0, Milestone Gates, ngưỡng trễ đường găng & tránh xung đột `1–2 GPU` | C | ✅ Đạt | File 03 Phần 2 (`2.1`–`2.4`) & File 01 Phần 4.2 (`4.2 → 4.4 → 5.2`) | Nguyễn Thị Hằng / Ý |
| `S10` | Phân tích tối ưu nén tiến độ (**Fast Tracking & Crashing**) và chi phí/rủi ro kèm theo | C | ⏳ Chưa xong | File 03 Phần 3 *(hiện mới có 3 đầu mục `[ ]` chờ hoàn thiện)* | **Nguyễn Thị Diệu** |
| `S11` | Khớp 100% ngày/`Estimate` với `02_bang_anh_xa` và ảnh chụp `Roadmap` mới trên GitHub Projects | D | ⚠️ Một phần | Bảng Markdown khớp `24/24`; **chờ cập nhật ảnh `Roadmap` web mới** | **Nguyễn Thị Như Ý (PM)** |
| `S12` | 100% thành viên có commit `[task04]` trên nhánh `nhom10-66httt2`; tuân thủ kỷ luật Git | D | ⚠️ 4/5 TV | Vân, Du, Hằng, Ý đã commit; **chờ commit của Diệu**; `main` sạch | **Cả 5 TV** / Ý |

**Kết luận hiện tại:** **`8/12` tiêu chí đạt hoàn toàn**, **`2/12` đạt một phần** (`S11`, `S12`), **`2/12` chờ Nguyễn Thị Diệu hoàn thiện** (`S07` Z-score & `S10` Nén tiến độ) trước khi chốt nộp Task 04.

---

## Phần 3. Checklist Chi Tiết Kèm Minh Chứng & Kết Quả Đối Chiếu Số Liệu

### Nhóm A — Kiểm tra phạm vi, quy đổi Duration và quan hệ phụ thuộc (`File 01`)

- [x] **S01.** Lịch biểu bao phủ 100% **21 gói `[LÕI]`** (`390.0 h`), tách riêng **3 gói `[DỰ PHÒNG]`** (`35.0 h`) và loại trừ tuyệt đối **7 gói `[NGOÀI PV]`** (`0 ngày`).
  - **Minh chứng:**
    - Bảng `2.1` của [01_quan_he_phu_thuoc_va_thoi_luong.md](01_quan_he_phu_thuoc_va_thoi_luong.md) liệt kê đủ `1.1`–`7.2` (`21` dòng, tổng `390.0 h`).
    - Bảng `2.2` tách riêng `2.4 (#8: 10d)`, `4.6 (#17: 13d)`, `6.2 (#22: 12d)` ở trạng thái điều kiện sau **Mốc 2 (`2027-01-24`)**.
    - Các gói `2.5`, `2.6`, `3.5`, `4.5`, `4.7`, `6.3`, `6.4` ghi rõ `Effort = 0 h`, `Duration = 0 ngày`, không đưa vào mạng CPM.

- [x] **S02.** Phép quy đổi `Effort (person-hours)` sang `Duration (days)` phản ánh đúng năng lực thực tế (`Focus Factor = 0.75`), làm việc song song và thời gian chờ GPU.
  - **Minh chứng:**
    - Bảng `1.2` của File 01 kế thừa chính xác quỹ khả dụng `630.0 h` từ [01_co_cau_va_nang_luc_nguon_luc.md](../../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md): `GĐ1 = 234.0 h` (`1.73 h/ngày/người`), `GĐ2 = 198.0 h` (`1.41 h/ngày/người`), `GĐ3 = 198.0 h` (`1.47 h/ngày/người`).
    - Phân tách đúng 3 nhóm: gói ngắn hạn `1.1`–`1.4` (`1–2 ngày`), gói kỹ thuật + chờ `120 GPU-hours` (`4.1`: `8d`, `4.2`: `11d`, `4.4`: `20d`, `5.2`: `20d`), và gói xuyên suốt `6.1` (`63d`) / `7.2` (`37d`).
  - **Kiểm chứng số học `(Target − Start) + 1 = Duration`:** Đã kiểm tra toàn bộ **21/21 gói `[LÕI]`** và **3/3 gói `[DỰ PHÒNG]`** → **khớp 100%** ngày bắt đầu/kết thúc.

- [x] **S03.** Xác định đầy đủ quan hệ phụ thuộc (`FS`, `SS`, `FF` kèm Lead/Lag) và phân loại rõ ràng theo bản chất kỹ thuật / tùy chọn / cổng mốc.
  - **Minh chứng:**
    - Bảng `3.2` của File 01 và Bảng `2.1` của File 02 mô tả nhất quán **33 liên kết phụ thuộc PDM** cho 24 gói thực thi.
    - Khớp logic với cột `Depends on` của [02_bang_anh_xa_wbs_issues.md](../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md) và bảng phụ thuộc của [03_wbs_phan_ra_cong_viec.md](../../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md):
      - Phụ thuộc cứng (`FS + 0`): `3.2` & `3.4` → `4.3` (*sau Mốc 1 `12-27`*); `4.2` → `4.4`; `4.4` → `4.6` *(dp)*.
      - Gối đầu (`SS` / `FS − Lead`): `2.1/3.1 → 2.2` (`SS + 2`), `3.1 → 3.2` (`SS + 4`), `2.2 → 4.2` (`FS − 2`, hành động `L07`), `4.4 → 5.2` (`FS − 6`, hành động `L10`), `4.4 → 7.2` (`SS + 10`, hành động `L13`).

---

### Nhóm B — Kiểm tra mạng công việc PDM, tính toán CPM, Đường găng và Z-Score (`File 02`)

- [x] **S04.** Sơ đồ mạng công việc PDM (Activity-on-Node) đầy đủ 21 gói `[LÕI]`, phân biệt trực quan công việc găng và không găng.
  - **Minh chứng:** Mục `2.2` của [02_mang_cong_viec_va_duong_gang_cpm.md](02_mang_cong_viec_va_duong_gang_cpm.md) vẽ đầy đủ mạng `Mermaid` cho `1.1`–`7.2`, gắn ký hiệu `START (Ngày 0 = 01/12)`, `MỐC 0 (Ngày 13)`, `END / BẢO VỆ (Ngày 82 = 20/02)`, tô viền đỏ đậm cho 18 gói găng (`TF = 0`) và viền xanh nét đứt cho 3 gói có dự trữ (`2.3`, `4.1`, `5.1`).

- [x] **S05.** Tính toán chính xác `ES, EF, LS, LF, TF, FF` theo phép duyệt tiến (`Forward Pass`) và duyệt lùi (`Backward Pass`); tổng thời lượng nằm trong khung **12 tuần (`84 ngày`)**.
  - **Minh chứng & Kết quả kiểm chứng chéo toàn bộ 21 gói `[LÕI]`:**
    - Công thức: $EF_i = ES_i + D_i$, $LS_i = LF_i - D_i$, $TF_i = LS_i - ES_i = LF_i - EF_i$.
    - Tổng thời lượng mạng CPM: **$T_{\text{dự án}} = 82\text{ ngày}$** (`2026-12-01` → `2027-02-20`), sớm hơn trần 12 tuần (`84 ngày`) **2 ngày**.
    - Các cổng mốc đạt chính xác: `Mốc 0 = Ngày 13 (13/12)`, `Mốc 1 = Ngày 27 (27/12)`, `Mốc 2 = Ngày 55 (24/01)`, **`Mốc 3 / Code Freeze = Ngày 76 (14/02)`**, `Bảo vệ = Ngày 82 (20/02)`.
    - Các gói không găng tận dụng đúng quỹ dự trữ mà không làm trễ mốc: `2.3` (`TF=1, FF=1`, xong `03/01` trước `4.4` ngày `05/01`), `4.1` (`TF=17, FF=6`, xếp `20/12 → 27/12` kịp Mốc 1), `5.1` (`TF=11, FF=11`, xếp `08/01 → 24/01` kịp Mốc 2).

- [x] **S06.** Xác định rõ Đường găng (`TF = 0`) và đối chiếu rủi ro với các gói bất định cao (`⚠️`) từ Task 03.
  - **Minh chứng:** Phần `4.1` và `4.2` của File 02 xác định đúng chuỗi đường găng chính `1.1/1.2 → 1.3 → 1.4 → 2.1 → 2.2 → 4.2 → 4.4 → 5.2 → 5.3 → 7.2` (cùng các nhánh găng song song `3.1 → 3.2/3.3/3.4 → 4.3 → 4.4` và `6.1 → 7.1 → 7.2`), đồng thời chỉ rõ **`6/7` gói `⚠️`** (`2.1`, `3.2`, `3.4`, `4.2`, `4.4`, `5.2`) nằm trực tiếp trên Đường găng (`TF = 0`) và gói `2.3` (`⚠️`) chỉ có `TF = 1 ngày`.

- [ ] **S07.** Hoàn thành phân tích xác suất hoàn thành tiến độ (**`Z-score`**) theo phân phối chuẩn trên Đường găng trong mốc **84 ngày (12 tuần)**.
  - **Thực trạng kiểm tra:** Trong [02_mang_cong_viec_va_duong_gang_cpm.md](02_mang_cong_viec_va_duong_gang_cpm.md) **Phần 5** hiện mới có ghi chú bàn giao nội bộ, **chưa có** phần tính $\sigma_{\text{đường găng}}$, $Z = \frac{T_{\text{mục tiêu}} - T_{\text{dự kiến}}}{\sigma_{\text{đường găng}}}$ và xác suất $P(T \le 84\text{ ngày})$ / $P(T \le 82\text{ ngày})$.
  - **Hành động yêu cầu:** **Nguyễn Thị Diệu** bổ sung hoàn chỉnh Phần 5 của File 02 (xem Phần 4).

---

### Nhóm C — Kiểm tra Biểu đồ Gantt, Schedule Baseline và Tối ưu nén tiến độ (`File 03`)

- [x] **S08.** Biểu đồ Gantt 12 tuần hiển thị đầy đủ các giai đoạn, gói công việc, cột mốc kiểm soát và phân biệt Đường găng / Dự phòng.
  - **Minh chứng:** Phần 1 của [03_bieu_do_gantt_va_toi_uu_tien_do.md](03_bieu_do_gantt_va_toi_uu_tien_do.md) sử dụng `mermaid gantt` chia 5 `section` theo Milestones (`Mốc 0`, `Mốc 1`, `Mốc 2`, `Mốc 3`, `Tuần 12`) + 1 `section` riêng cho `3` gói `[DỰ PHÒNG]`, đánh dấu `done` (`1.1`–`1.4`), `crit` (các gói găng trọng yếu), `active` (`6.1`) và `milestone` (`m0`–`m4`). Ngày hiển thị `+1 ngày` đúng quy ước cận trên độc quyền của Mermaid Gantt.

- [x] **S09.** Thiết lập được **Schedule Baseline v1.0**, **Milestone Baseline**, cơ chế kiểm soát sai lệch và tránh xung đột tài nguyên GPU (`1–2 GPU`).
  - **Minh chứng:**
    - Bảng `2.1` (21 gói `[LÕI]`), Bảng `2.2` (5 mốc `Due Date`: `12-13`, `12-27`, `01-24`, `02-14`, `02-20`) và Bảng `2.3` (3 gói `[DỰ PHÒNG]` đặt `Backlog`) khớp **100%** với `02_bang_anh_xa_wbs_issues.md`.
    - Mục `2.4` quy định ngưỡng cảnh báo sớm nếu gói găng trễ `≥ 2 ngày`, khóa mã nguồn tại **Code Freeze (`2027-02-14`)** và quy trình Change Request nếu đổi mốc.
    - Ba gói sử dụng GPU nặng được tách nhịp hợp lý trên cụm `1–2 GPU`: `4.2` (`24 GPU-h`: `12-25 → 01-04`) → `4.4` (`48 GPU-h`: `01-05 → 01-24`) → `5.2` (`36 GPU-h`: chạy RLVR sau `01-24`, phần `01-19 → 01-24` chỉ viết script & chạy Baseline/SFT).

- [ ] **S10.** Hoàn thành phân tích tối ưu nén tiến độ (**Fast Tracking & Crashing**) khi cần rút ngắn hoặc ứng cứu trễ Đường găng.
  - **Thực trạng kiểm tra:** Trong [03_bieu_do_gantt_va_toi_uu_tien_do.md](03_bieu_do_gantt_va_toi_uu_tien_do.md) **Phần 3** hiện mới có 3 checklist trống `[ ]`, **chưa có** bảng phân tích cặp công việc *Fast Tracking* (và rủi ro *rework*), phương án *Crashing* (tăng giờ/thuê thêm Cloud GPU từ quỹ dự phòng `600.000 VNĐ` / điều chuyển tải), và bảng so sánh trước/sau nén tiến độ.
  - **Hành động yêu cầu:** **Nguyễn Thị Diệu** bổ sung hoàn chỉnh Phần 3 của File 03 (xem Phần 4).

---

### Nhóm D — Kiểm tra đồng bộ GitHub Projects (`Roadmap`), tham gia thành viên và kỷ luật Git

- [ ] **S11.** Đồng bộ 100% `Start Date`, `Target Date`, `Estimate`, `Milestone` và `Depends on` giữa tài liệu Task 04 với [02_bang_anh_xa_wbs_issues.md](../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md) và **ảnh chụp `Roadmap` trên GitHub Projects**.
  - **Phần đã đạt (`100%` trong tài liệu Markdown):**
    - Đã đối chiếu chéo toàn bộ **24/24 Issues (`#1`–`#24`)**: mọi trường `Effort/Estimate` (`390.0 h` lõi + `35.0 h` dự phòng), `Start Date`, `Target Date`, `Milestone`, `Depends on` trong `File 01`, `File 02`, `File 03` khớp **100%** với `02_bang_anh_xa_wbs_issues.md`.
  - **Phần cần hoàn tất (trên GitHub Projects web & thư mục `images/`):**
    - Ảnh [roadmap_view.png.png](../../02-anh-xa-github-projects/images/roadmap_view.png.png) và [table_view.png.png](../../02-anh-xa-github-projects/images/table_view.png.png) hiện vẫn là ảnh cũ từ Task 02 (chỉ mới hiện ngày cho `#1`–`#4`, các thẻ `#5`–`#24` chưa có thanh Roadmap & `Estimate` mới).
    - **Yêu cầu:** **Nguyễn Thị Như Ý (`PM`)** cập nhật đủ `Estimate`, `Start Date`, `Target Date` cho `#5`–`#24` trên GitHub Projects web và chụp ảnh `Roadmap View` mới lưu vào tài liệu/thư mục ảnh minh chứng.

- [ ] **S12.** 100% thành viên (`5/5`) có commit `[task04]` từ tài khoản GitHub cá nhân; tuân thủ kỷ luật nhánh `nhom10-66httt2`, không commit lên `main` và không đẩy tệp rác.
  - **Bảng theo dõi commit `[task04]` thực tế trên nhánh `nhom10-66httt2`:**

    | Thành viên | Mã SV | Phần việc Task 04 phụ trách | Trạng thái & Commit `[task04]` đã ghi nhận |
    | :--- | :---: | :--- | :--- |
    | **Nguyễn Thị Như Ý** (`PM`) | `2451160856` | Khung thư mục, kiểm tra số liệu, File 04 & ảnh Roadmap | ✅ `294348d` (`[task04] tao khung cong vien`) + commit File 04 |
    | **Ngô Thị Thanh Vân** (`BA/Data`) | `2451160849` | File 01 (*Effort → Duration & Phụ thuộc*) | ✅ `b530768` (`[task04] hoan thanh quan he phu thuoc va thoi luong`) |
    | **Lê Việt Du** (`QA/SymPy`) | `2451160759` | File 02 — Phần CPM (`ES..FF`) & Mạng PDM | ✅ `4682b4e` (`[task04] hoan thien phan CPM (ES, EF, LS, LF, TF, FF) va so do mang PDM`) |
    | **Nguyễn Thị Hằng** (`QA/Scope`) | `2451160772` | File 03 — Biểu đồ Gantt & Schedule Baseline | ✅ `e5af007` (`[task04] ve bieu do Gantt va lap Schedule Baseline`) |
    | **Nguyễn Thị Diệu** (`DEV/ML`) | `2451160756` | File 02 — Phần `Z-score` & File 03 — Phần Nén tiến độ | ⏳ **Chưa có commit `[task04]`** *(cần hoàn thiện & push lên nhánh nhóm)* |

  - **Kiểm tra kỷ luật Git (`git log` & `git status`):**
    - ✅ `git log main --grep="task04"` → **Rỗng** (không có commit Task 04 trên nhánh `main`).
    - ✅ Toàn bộ tệp Task 04 nằm đúng trong `nhom10-66httt2/projects/01-nckh/04-lich-bieu-va-duong-gang/`, không sửa tệp gốc root (`README.md`, `.gitignore`, `_template_nhom/`).

---

## Phần 4. Bảng Tổng Hợp Hành Động Khắc Phục Trước Khi Chốt Nộp Task 04

*(PM theo dõi và chỉ chuyển các mục `S07`, `S10`, `S11`, `S12` sang `[x]` sau khi đủ minh chứng thực tế.)*

| STT | Tiêu chí | Việc cần hoàn tất | Người phụ trách | Trạng thái |
| :-: | :-: | :--- | :--- | :---: |
| **1** | `S07` | Tính `σ` đường găng, chỉ số **`Z-score`** và xác suất hoàn thành trong 82–84 ngày vào **Phần 5** của `02_mang_cong_viec_va_duong_gang_cpm.md`. | **Nguyễn Thị Diệu** | ⏳ Chưa xong |
| **2** | `S10` | Viết phân tích **Fast Tracking** & **Crashing** (kèm tác động chi phí/rủi ro GPU & *rework*) vào **Phần 3** của `03_bieu_do_gantt_va_toi_uu_tien_do.md`. | **Nguyễn Thị Diệu** | ⏳ Chưa xong |
| **3** | `S12` | Hoàn thành 2 mục trên và đẩy ít nhất `01` commit mang thẻ `[task04]` từ tài khoản GitHub cá nhân (`dieung100206`) lên nhánh `nhom10-66httt2`. | **Nguyễn Thị Diệu** | ⏳ Chờ commit |
| **4** | `S11` | Cập nhật `Estimate`, `Start Date`, `Target Date` cho `#5`–`#24` trên **GitHub Projects web**, chụp ảnh **`Roadmap View`** mới và cập nhật vào hồ sơ minh chứng. | **Nguyễn Thị Như Ý (`PM`)** | ⏳ Chờ cập nhật web |

---

## Phần 5. Bảng Kiểm Chứng Nhanh Sau Rà Soát Của PM

- [x] Khớp 100% số gói `[LÕI]` (`21` gói = `390.0 h`), `[DỰ PHÒNG]` (`3` gói = `35.0 h`), `[NGOÀI PV]` (`7` gói = `0 h`) giữa Task 01, Task 02, Task 03 và Task 04.
- [x] Khớp 100% `(Target Date − Start Date) + 1 = Duration` và các chặn `ES ≤ Start`, `Finish ≤ LF` cho toàn bộ 21 gói `[LÕI]` (`T_dự án = 82 ngày` từ `2026-12-01` đến `2027-02-20`).
- [x] Lưu ý cấu trúc thư mục: hiện tại 4 tệp Task 04 nằm tại `04-lich-bieu-va-duong-gang/04-lich-bieu-va-duong-gang/` (2 tầng thư mục trùng tên); các liên kết trong File 04 đã hiệu chỉnh đúng theo độ sâu 2 tầng (`../../`), đồng thời ghi nhận trong `File 01` đang dùng `../../../` (nên giữ ổn định hoặc sửa đồng bộ sau khi cả nhóm chốt).
- [ ] Đủ chữ ký xác nhận hoàn tất 12/12 tiêu chí (`S01`–`S12`) sau khi Diệu hoàn thành `Z-score` + Nén tiến độ và PM đính kèm ảnh Roadmap mới.
