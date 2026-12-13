# 03. Phân Công, Cân Bằng Tải, Mô Phỏng Vòng Đời Issue và Xử Lý Change Request `[CR-01]`

- **Thuộc nhiệm vụ:** `TASK 02 — Ánh xạ phạm vi dự án NCKH vào GitHub Projects và Quản trị công việc nhóm`
- **Nhóm thực hiện:** `nhom10-66httt2` — Lớp `66HTTT2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Repository Fork:** [nhuy3011/project-qldacnttt](https://github.com/nhuy3011/project-qldacnttt) (Nhánh làm việc: `nhom10-66httt2`)
- **Thời điểm tổng hợp dữ liệu:** `2026-12-13` (đối chiếu trực tiếp từ GitHub Issues `#1`–`#24`, `git log` nhánh `nhom10-66httt2` và bộ hồ sơ Task 01–03)
- **Tài liệu đối chiếu:**
  - `01_cau_hinh_github_project.md` (Quy ước GitHub Projects, Workflow 4 trạng thái, Labels, Milestones)
  - `02_bang_anh_xa_wbs_issues.md` (Ma trận ánh xạ 24 gói WBS thực thi → GitHub Issues `#1`–`#24`)
  - `../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` & `../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md`
  - `../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md` & `../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md`

---

## Phần A. Thống Kê Tải Công Việc Theo Thành Viên & Đánh Giá Mức Độ Cân Bằng Tải

### A.1. Bảng thống kê số Issue phụ trách và tổng `Estimate` trên GitHub Issues (`#1`–`#24`)

Trên kho `nhuy3011/project-qldacnttt`, nhóm đã khởi tạo đủ **24 GitHub Issues** tương ứng với **21 gói `[LÕI]`** và **3 gói `[DỰ PHÒNG]`** (không tạo Issue thực thi cho 7 gói `[NGOÀI PV]`). Thống kê theo **Người phụ trách chính (Primary Assignee / `A`)** và **Đồng thực thi trên GitHub (`Co-Assignee` tại `#24`)**:

| STT | Thành viên (`GitHub Username`) | Vai trò | Danh sách Issue phụ trách chính (`[LÕI]`) | Issue `[DỰ PHÒNG]` | Số Issue `[LÕI]` / Tổng Issue | Tổng `Estimate` `[LÕI]` theo thẻ chính (h) | Tổng `Estimate` nếu tính cả `[DỰ PHÒNG]` (h) | Ghi chú gán trên GitHub thực tế |
| :-: | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Nguyễn Thị Như Ý**<br>(`nhuy3011`) | `PM` | [`#21`](https://github.com/nhuy3011/project-qldacnttt/issues/21) (`6.1`: `16.0`), [`#23`](https://github.com/nhuy3011/project-qldacnttt/issues/23) (`7.1`: `19.5`), [`#24`](https://github.com/nhuy3011/project-qldacnttt/issues/24) (`7.2`: `37.5`) | — | **3** / 3 | **73.0** | **73.0** | Giữ quyền duyệt `A` cho cả `#1`–`#4` (`8.0+7.5+8.0+8.0`); thẻ `#24` gán đủ 5 Assignees trên GitHub. |
| 2 | **Ngô Thị Thanh Vân**<br>(`Thanhvan1109206`) | `Data / BA` | [`#1`](https://github.com/nhuy3011/project-qldacnttt/issues/1) (`1.1`: `8.0`), [`#5`](https://github.com/nhuy3011/project-qldacnttt/issues/5) (`2.1`: `11.0`), [`#6`](https://github.com/nhuy3011/project-qldacnttt/issues/6) (`2.2`: `13.0`), [`#7`](https://github.com/nhuy3011/project-qldacnttt/issues/7) (`2.3`: `12.0`) | [`#8`](https://github.com/nhuy3011/project-qldacnttt/issues/8) (`2.4`: `8.0`) | **4** / 5 *(+1 đồng gán `#24`)* | **44.0** | **52.0** | `#1` đã đóng (*closed*); tham gia đồng gán tại `#24` trên GitHub. |
| 3 | **Lê Việt Du**<br>(`levietdu2006-bit`) | `SymPy / QA` | [`#2`](https://github.com/nhuy3011/project-qldacnttt/issues/2) (`1.2`: `7.5`), [`#9`](https://github.com/nhuy3011/project-qldacnttt/issues/9) (`3.1`: `10.0`), [`#10`](https://github.com/nhuy3011/project-qldacnttt/issues/10) (`3.2`: `10.5`), [`#11`](https://github.com/nhuy3011/project-qldacnttt/issues/11) (`3.3`: `8.5`), [`#12`](https://github.com/nhuy3011/project-qldacnttt/issues/12) (`3.4`: `9.0`) | — | **5** / 5 *(+1 đồng gán `#24`)* | **45.5** | **45.5** | `#2` đã đóng (*closed*); tham gia đồng gán tại `#24` trên GitHub. |
| 4 | **Nguyễn Thị Diệu**<br>(`dieung100206`) | `ML / RL` | [`#3`](https://github.com/nhuy3011/project-qldacnttt/issues/3) (`1.3`: `8.0`), [`#13`](https://github.com/nhuy3011/project-qldacnttt/issues/13) (`4.1`: `12.0`), [`#14`](https://github.com/nhuy3011/project-qldacnttt/issues/14) (`4.2`: `16.5`), [`#15`](https://github.com/nhuy3011/project-qldacnttt/issues/15) (`4.3`: `16.0`), [`#16`](https://github.com/nhuy3011/project-qldacnttt/issues/16) (`4.4`: `19.5`) | [`#17`](https://github.com/nhuy3011/project-qldacnttt/issues/17) (`4.6`: `10.0`) | **5** / 6 *(+1 đồng gán `#24`)* | **72.0** | **82.0** | `#3` đã đóng (*closed*); tham gia đồng gán tại `#24` trên GitHub. |
| 5 | **Nguyễn Thị Hằng**<br>(`nguyennhang416`) | `QA / Scope` | [`#4`](https://github.com/nhuy3011/project-qldacnttt/issues/4) (`1.4`: `8.0`), [`#18`](https://github.com/nhuy3011/project-qldacnttt/issues/18) (`5.1`: `15.0`), [`#19`](https://github.com/nhuy3011/project-qldacnttt/issues/19) (`5.2`: `25.0`), [`#20`](https://github.com/nhuy3011/project-qldacnttt/issues/20) (`5.3`: `20.0`) | [`#22`](https://github.com/nhuy3011/project-qldacnttt/issues/22) (`6.2`: `9.0`) | **4** / 5 *(+1 đồng gán `#24`)* | **68.0** | **77.0** | `#4` đã đóng (*closed*); tham gia đồng gán tại `#24` trên GitHub. |
| | **TỔNG CỘNG (24 ISSUES)** | **5 thành viên** | **21 Issue `[LÕI]`** (`#1`–`#7`, `#9`–`#16`, `#18`–`#21`, `#23`–`#24`) | **3 Issue `[DỰ PHÒNG]`** (`#8`, `#17`, `#22`) | **21** / **24** | **302.5** | **329.5** | Khớp 100% giá trị `E` trong `02_bang_uoc_luong_pert_wbs.md`. |

### A.2. Đối chiếu tải thực tế sau chia sẻ vai trò `R` và cân bằng nguồn lực (Task 03)

Vì các gói công việc tổng hợp như `#24` (`37.5 h`), `#20` (`20.0 h`), `#23` (`19.5 h`), `#21` (`16.0 h`) và `#6` (`13.0 h`) có nhiều thành viên cùng giữ vai trò `R` (đặc biệt trên GitHub Issue `#24` đã gán cả 5 thành viên), nhóm đối chiếu thêm tải giờ công thực tế theo phân rã RACI + 12 hành động cân bằng tải (`L01`–`L12`) + công việc ẩn (`An-1`–`An-4`) + quỹ `SPOF-K4/K5`:

| Thành viên (`GitHub Username`) | Giờ `Estimate` thực thi theo Issue `[LÕI]` + ẩn + SPOF (h) | Quỹ giờ khả dụng 12 tuần (`Capacity`, `FF = 0.75`) (h) | Tỷ lệ tải (`Utilization`) | GĐ1 (Tuần 1–4) | GĐ2 (Tuần 5–8) | GĐ3 (Tuần 9–12) | Trạng thái cân bằng |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thị Như Ý** (`nhuy3011`) | **67.5** | 90.0 | **75.00%** | 76.7% | 64.6% | 80.6% | ✅ Đều qua 3 giai đoạn |
| **Ngô Thị Thanh Vân** (`Thanhvan1109206`) | **63.5** | 84.0 | **75.60%** | 86.1% | 47.9% | 87.5% | ✅ Đã giải tỏa tải GĐ1 |
| **Lê Việt Du** (`levietdu2006-bit`) | **78.5** | 90.0 | **87.22%** | 91.7% | 85.0% | 83.3% | ✅ Đã giải tỏa tải GĐ1 |
| **Nguyễn Thị Diệu** (`dieung100206`) | **88.5** | 102.0 | **86.76%** | 86.1% | 90.3% | 83.3% | ✅ Đã giải tỏa tải GĐ2 |
| **Nguyễn Thị Hằng** (`nguyennhang416`) | **87.0** | 102.0 | **85.29%** | 93.1% | 85.0% | 77.8% | ✅ Đã giải tỏa tải GĐ3 |
| **TOÀN NHÓM (CƠ SỞ)** | **385.0** | **468.0** | **82.26%** | **87.1%** | **76.7%** | **82.0%** | ✅ **Đạt chuẩn cân bằng** |

### A.3. Đánh giá mức độ cân bằng tải & Biện pháp điều phối

1. **Chênh lệch tải thô trên thẻ Issue chính (chưa chia sẻ `R`):**
   - Nếu chỉ cộng `Estimate` trên thẻ chính của 21 Issue `[LÕI]`, tải thô dao động từ **44.0 h** (`Vân`) và **45.5 h** (`Du`) đến **73.0 h** (`Ý`) và **72.0 h** (`Diệu`), tức chênh lệch **29.0 h**. Nguyên nhân chính là Issue `#24` (`WBS 7.2`, `37.5 h`) và `#23` (`WBS 7.1`, `19.5 h`) đứng tên phụ trách chính là PM (`Ý`), còn nhóm RLVR (`#13`–`#16`, `64.0 h`) tập trung vào `Diệu`.
2. **Mức độ cân bằng sau phân rã `Co-Assignee` (`R`) và Resource Leveling/Smoothing:**
   - Số lượng Issue mỗi người phụ trách chính rất đồng đều: **3 đến 5 Issue `[LÕI]`** (tổng **3 đến 6 Issue** nếu tính cả gói `[DỰ PHÒNG]`, cộng thêm đồng gán tại `#24`).
   - Khi chia phần `R` hợp tác tại `#6`, `#7`, `#9`, `#10`, `#12`, `#15`, `#20`, `#21`, `#23`, `#24` và dịch chuyển các đầu việc trong độ trễ cho phép (`L01`–`L12`), **không có thành viên nào vượt quá 100% quỹ giờ khả dụng** ở cả tổng 12 tuần (cao nhất `87.22%`) lẫn từng giai đoạn (cao nhất `93.1%`).
   - Độ lệch tải giữa thành viên cao nhất (`87.22%`) và thấp nhất (`75.00%`) chỉ còn **12.22 điểm phần trăm** (đạt ngưỡng chuẩn $\le 20\%$), đồng thời giữ nguyên vùng đệm dự phòng **15%** (`57.75 h`, tổng kế hoạch `442.75 h ≤ 468.0 h`).
3. **Kiểm soát các gói `[DỰ PHÒNG]` (`#8`, `#17`, `#22`):**
   - Cả 3 Issue dự phòng (`27.0 h`) giữ ở nhãn ưu tiên `priority:low` và trạng thái `Backlog` / chờ kích hoạt từ Tuần 9 để không làm quá tải nhóm trước Mốc 2.

---

## Phần B. Báo Cáo Kết Quả Mô Phỏng & Thực Thi Vòng Đời GitHub Issues (`#1`, `#2`, `#4`)

Nhóm đã thực hiện đầy đủ vòng đời quy chuẩn **`Todo → In Progress → In Review → Done (Closed)`** trên GitHub Issues và nhánh `nhom10-66httt2` cho các gói công việc Giai đoạn khởi tạo. Dưới đây là **03 Issue tiêu biểu** đã khép kín vòng đời kèm **link Issue** và **SHA commit thực tế**:

### B.1. Issue `#1` — `[WBS-1.1] Lập Tổng quan, Mục tiêu SMART & Stakeholders`

- **Link Issue:** [https://github.com/nhuy3011/project-qldacnttt/issues/1](https://github.com/nhuy3011/project-qldacnttt/issues/1)
- **Thông tin thẻ:** Assignee: `Thanhvan1109206` *(Ngô Thị Thanh Vân)* · Reviewer/Approver (`A`): `nhuy3011` *(Nguyễn Thị Như Ý)* · Milestone: `GĐ1 - Khởi tạo và nền tảng` · Labels: `priority:medium`, `type:docs` · Estimate: `8.0 h`
- **Commit SHA tham chiếu:**
  - `8545992366c58c634d6324823eccf3c4fefa50ef` (`8545992` — `nhuy3011`, `2026-12-12`: *docs(nhom10-66httt2): [task02] hoan thien tong quan va muc tieu SMART WBS-1.1 (Refs #1)*)
  - `62b5a543965cb4a24f7f1c4e5f4d25fd907f157c` (`62b5a54` — `Thanhvan1109206`, `2026-12-13`: *git commit -m "docs(nhom10-66httt2): [task02] hoan thien tong quan WBS-1.1 (Refs #1)"*, cập nhật `+49 / -1` dòng tại `01_tong_quan_va_muc_tieu.md`)
- **Diễn biến vòng đời thực tế ghi nhận trên Issue `#1`:**

| Giai đoạn Workflow | Thời điểm (UTC) | Chủ thể thực hiện | Hành động & Bằng chứng kiểm chứng |
| :--- | :---: | :--- | :--- |
| **1. `Todo → In Progress`** | `2026-12-12 16:40:07` | `Thanhvan1109206` | Bình luận xác nhận nhận nhiệm vụ `T-01`, thời điểm bắt đầu và cam kết hoàn thành theo Acceptance Criteria trong Issue. |
| **2. Thực thi & Commit** | `2026-12-12` – `2026-12-13` | `nhuy3011`, `Thanhvan1109206` | Hoàn thiện bối cảnh bài toán Giải tích một biến, mục tiêu SMART `OBJ-01`–`OBJ-04`, Power/Interest Grid và lộ trình Milestones trong `01_tong_quan_va_muc_tieu.md`; đẩy commit SHA `62b5a543965cb4a24f7f1c4e5f4d25fd907f157c` gắn `(Refs #1)`. |
| **3. `In Progress → In Review`** | `2026-12-12 17:28:34` | `Thanhvan1109206` | Dẫn link commit trên nhánh `nhom10-66httt2`, gửi đề nghị PM kiểm tra và phê duyệt Acceptance Criteria. |
| **4. `In Review → Done (Closed)`** | `2026-12-13 06:45:59` | `nhuy3011` | Đăng kết quả **KẾT QUẢ KIỂM DUYỆT – APPROVED**, xác nhận đạt nội dung, tệp lưu đúng vị trí, commit liên kết hợp lệ và đóng (`closed`) Issue `#1`. |

### B.2. Issue `#2` — `[WBS-1.2] Xây dựng Tuyên bố phạm vi (In/Out-of-Scope)`

- **Link Issue:** [https://github.com/nhuy3011/project-qldacnttt/issues/2](https://github.com/nhuy3011/project-qldacnttt/issues/2)
- **Thông tin thẻ:** Assignee: `levietdu2006-bit` *(Lê Việt Du)* · Approver (`A`): `nhuy3011` *(Nguyễn Thị Như Ý)* · Milestone: `GĐ1 - Khởi tạo và nền tảng` · Labels: `priority:medium`, `type:docs` · Estimate: `7.5 h`
- **Commit SHA tham chiếu:**
  - `5db4656987368541439d71899f45630bba017c01` (`5db4656` — `Lê Việt Du`, `2026-12-13`: *docs(nhom10-66httt2): [task02] hoan thien va bo sung xay dung Tuyen bo pham vi (In/Out-of-scope) WBS-1.2 (Refs #2)*, cập nhật `+96 / -59` dòng tại `02_tuyen_bo_pham_vi.md`)
- **Diễn biến vòng đời thực tế ghi nhận trên Issue `#2`:**

| Giai đoạn Workflow | Thời điểm (UTC) | Chủ thể thực hiện | Hành động & Bằng chứng kiểm chứng |
| :--- | :---: | :--- | :--- |
| **1. `Todo → In Progress`** | `2026-12-13 07:13:42` – `07:14:30` | `levietdu2006-bit` | Bình luận xác nhận nhận nhiệm vụ `T-02` và gắn checklist **8 tiêu chí Acceptance Criteria** (In-Scope/Out-of-Scope, `D1`–`D6`, giả định & ràng buộc 12 tuần, 1–2 GPU). |
| **2. Thực thi & Commit** | `2026-12-13 07:25:08` | `levietdu2006-bit` | Đồng bộ hóa `02_tuyen_bo_pham_vi.md` với WBS 31 gói và RACI, đẩy commit SHA `5db4656987368541439d71899f45630bba017c01` gắn `(Refs #2)` lên nhánh `nhom10-66httt2`. |
| **3. `In Progress → In Review`** | `2026-12-13 07:30:15` | `levietdu2006-bit` | Báo cáo hoàn thành kèm SHA `5db4656987368541439d71899f45630bba017c01`, chuyển trạng thái sang `In Review` và đề nghị nghiệm thu. |
| **4. `In Review → Done (Closed)`** | `2026-12-13 07:33:01` | `levietdu2006-bit` / PM duyệt | Ghi nhận **KẾT QUẢ KIỂM DUYỆT – APPROVED**, xác nhận đủ 8/8 Acceptance Criteria, chuyển `Done` và đóng (`closed`) Issue `#2`. |

### B.3. Issue `#4` — `[WBS-1.4] Ma trận RACI & Quy trình kiểm soát phạm vi`

- **Link Issue:** [https://github.com/nhuy3011/project-qldacnttt/issues/4](https://github.com/nhuy3011/project-qldacnttt/issues/4)
- **Thông tin thẻ:** Assignee: `nguyennhang416` *(Nguyễn Thị Hằng)* · Approver (`A`): `nhuy3011` *(Nguyễn Thị Như Ý)* · Milestone: `GĐ1 - Khởi tạo và nền tảng` · Labels: `priority:medium`, `type:docs` · Estimate: `8.0 h`
- **Commit SHA tham chiếu:**
  - `70b9c6927936e36ab0987ef571e6dcdfd03d4eec` (`70b9c69` — `Nguyen Thi Hang`, `2026-12-12`: *docs(nhom10-66httt2): [task02] cap nhat bang anh xa WBS-1.4 va lien ket commit (Refs #4)*)
  - `55a5658e1bdc4eafae8d63167a52b9c85cc7ce04` (`55a5658` — `Nguyen Thi Hang`, `2026-12-12`: *docs(nhom10-66httt2): [task02] cap nhat trang thai Done cho WBS-1.4 (Refs #4)*)
  - `eab256bd65f08924fc03907805b69676c85032db` (`eab256b` — `Nguyen Thi Hang`, `2026-12-13`: *docs(nhom10-66httt2): [task02] cap nhat trang thai In review cho WBS-1.4 (Refs #4)*)
- **Diễn biến vòng đời thực tế ghi nhận trên Issue `#4`:**

| Giai đoạn Workflow | Thời điểm (UTC) | Chủ thể thực hiện | Hành động & Bằng chứng kiểm chứng |
| :--- | :---: | :--- | :--- |
| **1. `Todo → In Progress`** | `2026-12-12 12:56:35` | `nguyennhang416` | Xác nhận nhận nhiệm vụ `WBS-1.4` kèm checklist **9 tiêu chí Acceptance Criteria** (RACI cho `REQ-01`–`REQ-27`, quy trình Change Control 6 bước, CCB 3 mức). |
| **2. Thực thi & `In Review`** | `2026-12-12 13:02:32` – `2026-12-13` | `nguyennhang416` | Hoàn thiện `04_raci_va_kiem_soat_pham_vi.md`, cập nhật bảng truy vết `02_bang_anh_xa_wbs_issues.md` với SHA `70b9c6927936e36ab0987ef571e6dcdfd03d4eec` và `eab256bd65f08924fc03907805b69676c85032db` gắn `(Refs #4)`. |
| **3. `In Review → Done (Closed)`** | `2026-12-13 07:05:16` | `nhuy3011` | Xác nhận **KẾT QUẢ KIỂM DUYỆT – APPROVED**, kiểm tra đối chiếu commit và đóng (`closed`) Issue `#4`. |

---

## Phần C. Báo Cáo Xử Lý Tình Huống Change Request `[CR-01]`

### C.1. Thông tin hồ sơ Change Request `[CR-01]` & Liên kết Issue

- **Mã yêu cầu thay đổi:** `[CR-01]` *(tương ứng `CR-001` trên `Scope Change Log` của `04_raci_va_kiem_soat_pham_vi.md`)*
- **GitHub Issue liên kết trực tiếp:**
  - **Issue được đề xuất kích hoạt:** [Issue `#17` — `[WBS-4.6] RL đa lượt tương tác công cụ (Multi-turn Tool RL)`](https://github.com/nhuy3011/project-qldacnttt/issues/17)
  - **Issue tiền nhiệm phụ thuộc (`Depends on`):** [Issue `#16` — `[WBS-4.4] Huấn luyện RLVR (GRPO/PPO) với SymPy Verifier`](https://github.com/nhuy3011/project-qldacnttt/issues/16)
  - **Hạng mục bị từ chối/giữ nguyên loại trừ để bù trừ nguồn lực (*Trade-off*):** `WBS 6.3` (`REQ-24` — Đóng gói dịch vụ REST API `FastAPI + Docker`, không tạo Issue thực thi)
- **Người đề xuất:** Nguyễn Thị Diệu (`dieung100206` — Kỹ sư Huấn luyện LLM & RLVR)
- **Phân loại mức độ (theo mục 4.2 của `04_raci`):** **Mức 2 — Thay đổi trung bình (*Moderate*)** *(kích hoạt gói `[DỰ PHÒNG]` đã có sẵn trong đường cơ sở, không đụng chạm 7 gói `[NGOÀI PV]` bị cấm và không thay đổi mục tiêu SMART)*.

### C.2. Bối cảnh phát sinh tình huống `[CR-01]`

Tại thời điểm kết thúc **Mốc 2 (Cuối Tuần 8)**, sau khi hoàn thành huấn luyện RLVR đơn lượt tại [Issue `#16`](https://github.com/nhuy3011/project-qldacnttt/issues/16) (`WBS 4.4`), kết quả đánh giá sơ bộ cho thấy:
- Mô hình đã hội tụ tốt về chiến lược giải toán Giải tích, nhưng vẫn còn **~12% lỗi cú pháp lời gọi `<sympy>` hoặc lỗi phân tích biểu thức ở lượt sinh đầu tiên**, làm chỉ số **Pass@1** chưa bứt phá ổn định qua ngưỡng cam kết **`+10% đến +15%`** so với Baseline.
- Đồng thời, có đề xuất phụ xem xét làm thêm REST API (`WBS 6.3`) để tích hợp ngoài.
- Do đó, người phụ trách mảng `ML/RL` (`dieung100206`) gửi yêu cầu **`[CR-01]`** đề nghị kích hoạt gói dự phòng [Issue `#17`](https://github.com/nhuy3011/project-qldacnttt/issues/17) (`WBS 4.6`, tối đa $N = 3$ lượt tự sửa lỗi theo phản hồi từ Sandbox `#12`), đồng thời giữ nguyên loại trừ `WBS 6.3` để bảo toàn quỹ thời gian và GPU cho Ablation Study (`#19`).

### C.3. Quy trình xử lý 6 bước & Đánh giá tác động đa chiều

| Bước quy trình (`04_raci`) | Nội dung thực hiện đối với `[CR-01]` trên GitHub Projects | Kết quả / Minh chứng |
| :--- | :--- | :--- |
| **1. Đề xuất CR** | `dieung100206` mở đề xuất `[CR-01]` trực tiếp trên [Issue `#17`](https://github.com/nhuy3011/project-qldacnttt/issues/17), đính kèm số liệu lỗi cú pháp ~12% từ kết quả đánh giá của `#16`. | Nêu rõ hiện trạng, lý do và giới hạn tối đa $N = 3$ lượt tự sửa lỗi. |
| **2. Tiếp nhận & Phân loại** | PM `nhuy3011` tiếp nhận, gắn thêm nhãn `type:change-request` và phân loại **Mức 2 (*Moderate*)** theo quy tắc CCB. | Không cần nâng lên Mức 3 vì `WBS 4.6` là gói `[DỰ PHÒNG]` hợp lệ. |
| **3. Đánh giá tác động 4 chiều** | - **Chất lượng & Verifier:** Cải thiện trực tiếp tỷ lệ *Tool Error* lượt đầu mà không làm sai lệch `Symbolic Verifier` (`#10`) hay gây *reward hacking*.<br>- **Hạ tầng 1–2 GPU (24GB–80GB):** Tái sử dụng checkpoint LoRA từ `#16`, thời gian chạy tăng ~3 ngày (~`10–12 GPU-hours` dự phòng), **không vượt VRAM**.<br>- **Tiến độ & Giờ công (`12 tuần`):** Cần thêm **`10.0 h`** (`Diệu 5.0 h`, `Du 4.0 h`, `Hằng 1.0 h`) trong Tuần 9–10; nằm gọn trong **quỹ giờ dư tự nhiên GĐ3 (`27.0 h`)** và hoàn thành trước `Code Freeze` (Tuần 11).<br>- **Trade-off chống Scope Creep:** Từ chối mở `WBS 6.3` (`FastAPI + Docker`) và chưa kích hoạt đồng thời cả `2.4` + `6.2` để tập trung cho Ablation (`#19`). | Đạt 4/4 ngưỡng an toàn tài nguyên của Task 03 (`Utilization ≤ 100%`). |
| **4. Thẩm định & Phê duyệt (CCB)** | Biểu quyết CCB nhóm gồm `nhuy3011` (PM) cùng 4 thành viên (`Thanhvan1109206`, `levietdu2006-bit`, `dieung100206`, `nguyennhang416`). | **Chấp thuận (`Approved`)** kích hoạt Issue `#17`; **Từ chối** `WBS 6.3`. |
| **5. Cập nhật Baseline & GitHub Projects** | - Trên [Issue `#17`](https://github.com/nhuy3011/project-qldacnttt/issues/17): chuyển `Status` từ `Backlog` → `Todo` / `In Progress`; nâng `Priority` từ `priority:low` → `priority:medium`; gắn nhãn `type:change-request`; bổ sung `levietdu2006-bit` phối hợp `R` cùng `dieung100206`; cập nhật `Start Date`/`Target Date` vào Tuần 9–10.<br>- Ghi nhận dòng `CR-001` vào `Scope Change Log` (`04_raci`) và cập nhật `02_bang_anh_xa_wbs_issues.md`. | Đồng bộ 100% giữa GitHub Projects, Task 01 và Task 03. |
| **6. Triển khai, Kiểm thử & Đóng CR** | Thực thi Multi-turn Tool RL trên nhánh `nhom10-66httt2`, kiểm thử qua pipeline `#18`, đưa kết quả đối chứng vào Ablation `#19` và chuyển `#17` qua `In Review → Done` trước `Mốc 3` (Tuần 11). | Đóng `[CR-01]`, đảm bảo KPI **Pass@1 +10% đến +15%** cho `D3` và `D4`. |
