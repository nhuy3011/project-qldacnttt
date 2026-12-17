# 03. Phân Công, Cân Bằng Tải, Mô Phỏng Vòng Đời Issue và Xử Lý Change Request `[CR-01]`

- **Thuộc nhiệm vụ:** `TASK 02 — Ánh xạ phạm vi dự án NCKH vào GitHub Projects và Quản trị công việc nhóm`
- **Nhóm thực hiện:** `nhom10-66httt2` — Lớp `66HTTT2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Repository Fork:** [nhuy3011/project-qldacnttt](https://github.com/nhuy3011/project-qldacnttt) (Nhánh làm việc: `nhom10-66httt2`)
- **Tài liệu đối chiếu đồng bộ:**
  - `01_cau_hinh_github_project.md` (Quy ước GitHub Projects, Workflow 4 trạng thái, Labels, Milestones)
  - `02_bang_anh_xa_wbs_issues.md` (Ma trận ánh xạ 24 gói WBS thực thi → GitHub Issues `#1`–`#24`)
  - `../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` & `../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md`
  - `../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md` & `../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md`

---

## Phần A. Thống Kê Tải Công Việc Theo Thành Viên & Đánh Giá Mức Độ Cân Bằng Tải

### A.1. Bảng thống kê số Issue phụ trách và tổng `Estimate` trên GitHub Issues (`#1`–`#24`)

Trên kho `nhuy3011/project-qldacnttt`, nhóm đã khởi tạo **24 GitHub Issues** tương ứng với **21 gói `[LÕI]`** và **3 gói `[DỰ PHÒNG]`** (`7` gói `[NGOÀI PV]` không tạo Issue thực thi). Sau khi rà soát và điều chỉnh lại `Estimate` cho các gói từ `WBS 2.1` đến `7.2` *(giữ nguyên hoàn toàn 4 gói `WBS 1.1`–`1.4` / `#1`–`#4` đã hoàn thành)*, thống kê theo **Người phụ trách chính** như sau:

| STT | Thành viên (`GitHub Username`) | Vai trò | Danh sách Issue phụ trách chính (`[LÕI]`) | Issue `[DỰ PHÒNG]` | Số Issue `[LÕI]` / Tổng Issue | Tổng `Estimate` `[LÕI]` (h) | Tỷ trọng `[LÕI]` (%) | Tổng `Estimate` cả `[DỰ PHÒNG]` (h) | Ghi chú gán trên GitHub thực tế |
| :-: | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | **Nguyễn Thị Như Ý**<br>(`nhuy3011`) | `PM` | [`#21`](https://github.com/nhuy3011/project-qldacnttt/issues/21) (`6.1`: `19.0`), [`#23`](https://github.com/nhuy3011/project-qldacnttt/issues/23) (`7.1`: `22.0`), [`#24`](https://github.com/nhuy3011/project-qldacnttt/issues/24) (`7.2`: `41.0`) | — | **3** / 3 | **82.0** | 21.03% | **82.0** | Giữ quyền duyệt `A` cho cả `#1`–`#4`; thẻ `#24` gán đủ 5 Assignees trên GitHub. |
| 2 | **Ngô Thị Thanh Vân**<br>(`Thanhvan1109206`) | `Data / BA` | [`#1`](https://github.com/nhuy3011/project-qldacnttt/issues/1) (`1.1`: `8.0`), [`#5`](https://github.com/nhuy3011/project-qldacnttt/issues/5) (`2.1`: `20.0`), [`#6`](https://github.com/nhuy3011/project-qldacnttt/issues/6) (`2.2`: `22.0`), [`#7`](https://github.com/nhuy3011/project-qldacnttt/issues/7) (`2.3`: `23.0`) | [`#8`](https://github.com/nhuy3011/project-qldacnttt/issues/8) (`2.4`: `10.0`) | **4** / 5 *(+1 đồng gán `#24`)* | **73.0** | 18.72% | **83.0** | `#1` đã đóng (*closed*); tham gia đồng gán tại `#24` trên GitHub. |
| 3 | **Lê Việt Du**<br>(`levietdu2006-bit`) | `SymPy / QA` | [`#2`](https://github.com/nhuy3011/project-qldacnttt/issues/2) (`1.2`: `7.5`), [`#9`](https://github.com/nhuy3011/project-qldacnttt/issues/9) (`3.1`: `17.5`), [`#10`](https://github.com/nhuy3011/project-qldacnttt/issues/10) (`3.2`: `20.0`), [`#11`](https://github.com/nhuy3011/project-qldacnttt/issues/11) (`3.3`: `16.0`), [`#12`](https://github.com/nhuy3011/project-qldacnttt/issues/12) (`3.4`: `19.0`) | — | **5** / 5 *(+1 đồng gán `#24`)* | **80.0** | 20.51% | **80.0** | `#2` đã đóng (*closed*); tham gia đồng gán tại `#24` trên GitHub. |
| 4 | **Nguyễn Thị Diệu**<br>(`dieung100206`) | `ML / RL` | [`#3`](https://github.com/nhuy3011/project-qldacnttt/issues/3) (`1.3`: `8.0`), [`#13`](https://github.com/nhuy3011/project-qldacnttt/issues/13) (`4.1`: `12.5`), [`#14`](https://github.com/nhuy3011/project-qldacnttt/issues/14) (`4.2`: `18.0`), [`#15`](https://github.com/nhuy3011/project-qldacnttt/issues/15) (`4.3`: `15.5`), [`#16`](https://github.com/nhuy3011/project-qldacnttt/issues/16) (`4.4`: `22.0`) | [`#17`](https://github.com/nhuy3011/project-qldacnttt/issues/17) (`4.6`: `13.0`) | **5** / 6 *(+1 đồng gán `#24`)* | **76.0** | 19.49% | **89.0** | `#3` đã đóng (*closed*); tham gia đồng gán tại `#24` trên GitHub. |
| 5 | **Nguyễn Thị Hằng**<br>(`nguyennhang416`) | `QA / Scope` | [`#4`](https://github.com/nhuy3011/project-qldacnttt/issues/4) (`1.4`: `8.0`), [`#18`](https://github.com/nhuy3011/project-qldacnttt/issues/18) (`5.1`: `17.0`), [`#19`](https://github.com/nhuy3011/project-qldacnttt/issues/19) (`5.2`: `30.0`), [`#20`](https://github.com/nhuy3011/project-qldacnttt/issues/20) (`5.3`: `24.0`) | [`#22`](https://github.com/nhuy3011/project-qldacnttt/issues/22) (`6.2`: `12.0`) | **4** / 5 *(+1 đồng gán `#24`)* | **79.0** | 20.26% | **91.0** | `#4` đã đóng (*closed*); tham gia đồng gán tại `#24` trên GitHub. |
| | **TỔNG CỘNG (24 ISSUES)** | **5 thành viên** | **21 Issue `[LÕI]`** (`#1`–`#7`, `#9`–`#16`, `#18`–`#21`, `#23`–`#24`) | **3 Issue `[DỰ PHÒNG]`** (`#8`, `#17`, `#22`) | **21** / **24** | **390.0** | **100.00%** | **425.0** | Khớp 100% giá trị `E` trong `02_bang_uoc_luong_pert_wbs.md`. |

**Kiểm tra chênh lệch tải trên GitHub Issues (`≤ 20%`):**
- **Xét 21 Issue `[LÕI]` (`390.0 h`):** Thấp nhất là **Ngô Thị Thanh Vân (`73.0 h`)**, cao nhất là **Nguyễn Thị Như Ý (`82.0 h`)**.
  - Chênh lệch theo mức thấp nhất: $(82.0 - 73.0) / 73.0 = \mathbf{12.33\%} \le 20\%$.
  - Chênh lệch theo mức cao nhất: $(82.0 - 73.0) / 82.0 = \mathbf{10.98\%} \le 20\%$.
  - Chênh lệch tỷ trọng đóng góp trên tổng `390.0 h`: $21.03\% - 18.72\% = \mathbf{2.31}$ điểm phần trăm.
- **Xét cả 24 Issue gồm 3 gói `[DỰ PHÒNG]` (`425.0 h`):** Thấp nhất là **Lê Việt Du (`80.0 h`)**, cao nhất là **Nguyễn Thị Hằng (`91.0 h`)** → chênh lệch $(91.0 - 80.0) / 80.0 = \mathbf{13.75\%} \le 20\%$ ($12.09\%$ theo max).

### A.2. Đối chiếu tải thực tế sau phân rã vai trò `R` và cân bằng nguồn lực (Task 03)

Vì các gói công việc tổng hợp như `#24` (`41.0 h`), `#20` (`24.0 h`), `#23` (`22.0 h`), `#21` (`19.0 h`) và `#6` (`22.0 h`) có nhiều thành viên cùng giữ vai trò `R` (đặc biệt trên GitHub Issue `#24` đã gán cả 5 thành viên), nhóm đối chiếu tải giờ công thực tế theo phân rã RACI + 14 hành động cân bằng tải (`L01`–`L14`) + công việc ẩn (`An-1`–`An-4`) + quỹ `SPOF-K4/K5`:

| Thành viên (`GitHub Username`) | Giờ từ 21 gói `[LÕI]` (h) | Giờ công việc ẩn & SPOF (h) | Tổng tải thực tế `Demand` (h) | Quỹ giờ khả dụng 12 tuần (`Capacity`, `FF = 0.75`) (h) | Tỷ lệ tải (`Utilization`) | GĐ1 (Tuần 1–4) | GĐ2 (Tuần 5–8) | GĐ3 (Tuần 9–12) | Trạng thái cân bằng |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thị Như Ý** (`nhuy3011`) | 68.5 | 26.5 | **95.0** *(19.00%)* | 120.0 | **79.17%** | 82.1% | 71.2% | 82.2% | ✅ Đều qua 3 giai đoạn |
| **Ngô Thị Thanh Vân** (`Thanhvan1109206`) | 74.5 | 19.5 | **94.0** *(18.80%)* | 114.0 | **82.46%** | 97.9% | 68.2% | 74.2% | ✅ Đã giải tỏa tải GĐ1 |
| **Lê Việt Du** (`levietdu2006-bit`) | 75.0 | 25.5 | **100.5** *(20.10%)* | 123.0 | **81.71%** | 93.8% | 76.2% | 71.2% | ✅ Đã giải tỏa tải GĐ1 |
| **Nguyễn Thị Diệu** (`dieung100206`) | 87.0 | 19.5 | **106.5** *(21.30%)* | 135.0 | **78.89%** | 85.4% | 81.2% | 67.9% | ✅ Đã giải tỏa tải GĐ2 |
| **Nguyễn Thị Hằng** (`nguyennhang416`) | 85.0 | 19.0 | **104.0** *(20.80%)* | 138.0 | **75.36%** | 83.3% | 69.0% | 72.9% | ✅ Đã giải tỏa tải GĐ3 |
| **TOÀN NHÓM (CƠ SỞ)** | **390.0** | **110.0** | **500.0** *(100.00%)* | **630.0** | **79.37%** | **88.7%** | **73.7%** | **74.0%** | ✅ **Đạt chuẩn cân bằng** |

### A.3. Đánh giá mức độ cân bằng tải & Biện pháp điều phối

1. **Cân bằng đầu việc & `Estimate` trên GitHub Issues (`#1`–`#24`):**
   - Số lượng Issue mỗi thành viên phụ trách chính rất đồng đều: **3 đến 5 Issue `[LÕI]`** (`3` đến `6` Issue nếu tính cả gói `[DỰ PHÒNG]`, cộng thêm đồng gán tại `#24`).
   - Sau khi giữ nguyên 4 gói đã hoàn thành (`#1`–`#4`) và cân đối lại `Estimate` từ `WBS 2.1` đến `7.2`, tổng `Estimate` của 21 Issue `[LÕI]` nằm trong khoảng **`73.0 h – 82.0 h`** (chênh lệch **`12.33%`**, thấp hơn nhiều so với ngưỡng `20%`).
2. **Mức độ cân bằng tải thực tế theo năng lực & quỹ thời gian (`Utilization` & giờ công):**
   - **Không ai bị quá tải:** Toàn bộ 5 thành viên có `Utilization` tổng trong khoảng **`75.36% – 82.46%`** và tải từng giai đoạn (`GĐ1`, `GĐ2`, `GĐ3`) đều **$\le 97.9\%$ ($\le 100\%$)**.
   - **Chênh lệch tải hợp lý:** Chênh lệch `Utilization` giữa thành viên cao nhất (`82.46%`) và thấp nhất (`75.36%`) chỉ là **`7.10` điểm phần trăm** ($\le 20\%$); chênh lệch giờ công thực tế (`94.0 h` vs `106.5 h`) là **`13.30%`** theo min (`11.74%` theo max), và tỷ trọng đóng góp của mỗi người nằm trong khoảng **`18.80% – 21.30%`** (chênh **`2.50` điểm phần trăm**), đều **$\le 20\%$**.
   - **An toàn dự phòng:** Tổng giờ cơ sở cộng **15% quỹ dự phòng rủi ro** ($500.0 + 75.00 = \mathbf{575.00\text{ h}}$) vẫn thấp hơn quỹ giờ khả dụng `630.0 h` (còn đệm an toàn **`55.00 h`**).
3. **Kiểm soát các gói `[DỰ PHÒNG]` (`#8`, `#17`, `#22`):**
   - Cả 3 Issue dự phòng (`35.0 h`) giữ ở nhãn ưu tiên `priority:low` và trạng thái `Backlog` / chờ kích hoạt từ Tuần 9 để không làm quá tải nhóm trước Mốc 2; `7` gói `[NGOÀI PV]` không tạo Issue thực thi.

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

## Phần C. BÁO CÁO XỬ LÝ TÌNH HUỐNG CHANGE REQUEST [CR-01]

### C.1. Thông tin yêu cầu thay đổi

Trong quá trình triển khai dự án **"Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua học tăng cường (RL) và SymPy"**, nhóm mô phỏng một tình huống phát sinh yêu cầu thay đổi phạm vi (Scope Creep).

- **Mã yêu cầu:** CR-01
- **Tên yêu cầu:** Phát triển ứng dụng di động Android/iOS hỗ trợ giải bài toán Giải tích bằng LLM.
- **Người đề xuất:** Thành viên dự án.
- **Người xem xét:** Ý – Nhóm trưởng/Project Manager.
- **Phân loại:** Change Request – Yêu cầu thay đổi phạm vi.
- **Kết quả xử lý:** Từ chối (Rejected).

**Mô tả yêu cầu phát sinh:**

Một thành viên đề xuất mở rộng sản phẩm nghiên cứu bằng cách phát triển ứng dụng di động trên hai nền tảng Android và iOS. Ứng dụng cho phép người dùng nhập bài toán Giải tích, gửi yêu cầu đến mô hình LLM, hiển thị lời giải và các bước lập luận toán học, đồng thời tích hợp SymPy để kiểm tra kết quả.

Đây là yêu cầu mới chưa được đề cập trong phạm vi và cấu trúc phân rã công việc (WBS) ban đầu của dự án.

### C.2. Phân tích tác động của yêu cầu thay đổi

Sau khi tiếp nhận yêu cầu CR-01, nhóm tiến hành đánh giá tác động trên ba phương diện:

| Yếu tố | Tác động |
|---|---|
| Phạm vi (WBS) | Phát sinh các công việc mới như phân tích yêu cầu, thiết kế giao diện, lập trình ứng dụng Android/iOS, tích hợp LLM và SymPy, kiểm thử ứng dụng. |
| Tiến độ | Ước tính cần bổ sung khoảng 2–3 tuần, có nguy cơ ảnh hưởng đến các mốc Milestone và thời hạn hoàn thành dự án 12 tuần. |
| Nhân lực | Cần bổ sung nhân lực có chuyên môn phát triển ứng dụng di động; làm tăng khối lượng công việc và ảnh hưởng đến việc phân bổ nhiệm vụ hiện tại của các thành viên. |

Qua phân tích, nhóm nhận thấy yêu cầu CR-01 có mức độ ảnh hưởng đáng kể đến kế hoạch thực hiện và không phù hợp với nguồn lực hiện có.

### C.3. Phương án xử lý và quyết định của nhóm trưởng

Sau khi xem xét các tác động, nhóm trưởng/Project Manager quyết định:

**TỪ CHỐI (REJECTED) yêu cầu CR-01 trong giai đoạn hiện tại.**

**Cơ sở đưa ra quyết định:**

- Yêu cầu phát triển ứng dụng di động nằm ngoài phạm vi dự án đã được thống nhất và phê duyệt.
- Việc bổ sung chức năng làm phát sinh nhiều gói công việc WBS mới.
- Nhóm chưa có kế hoạch nhân lực và thời gian phù hợp để triển khai.
- Có nguy cơ ảnh hưởng đến mục tiêu nghiên cứu cốt lõi và tiến độ hoàn thành dự án.

**Các hành động kiểm soát được thực hiện:**

1. Tạo Issue mới trên repository Fork với tiêu đề `[CR-01] Phát triển ứng dụng di động Android/iOS hỗ trợ giải bài toán Giải tích bằng LLM`.
2. Gắn nhãn `type:change-request` để phân loại yêu cầu thay đổi.
3. Gắn nhãn `out-of-scope` để xác định yêu cầu nằm ngoài phạm vi dự án.
4. Nhóm trưởng đưa ra quyết định từ chối và ghi rõ lý do trong phần bình luận của Issue.
5. Đóng Issue với trạng thái `Closed as not planned`.
6. Giữ nguyên WBS, Estimate và Target Date đã được phê duyệt, không bổ sung công việc triển khai ứng dụng di động vào kế hoạch hiện tại.

Yêu cầu được ghi nhận như một định hướng có thể xem xét trong giai đoạn phát triển tiếp theo.

### C.4. Kết quả xử lý

Yêu cầu thay đổi CR-01 đã được nhóm tiếp nhận, phân tích tác động, xem xét và đưa ra quyết định theo quy trình kiểm soát thay đổi phạm vi đã đề xuất tại Task 01.

Kết quả cuối cùng: **Từ chối yêu cầu thay đổi và đóng Issue với trạng thái Closed as not planned.**

Việc xử lý CR-01 giúp nhóm kiểm soát phạm vi dự án, hạn chế tình trạng Scope Creep, tránh phát sinh công việc ngoài kế hoạch và đảm bảo tập trung nguồn lực vào các mục tiêu nghiên cứu đã được phê duyệt.

**Minh chứng thực hiện trên GitHub:**

- **Issue CR-01:** [Xem yêu cầu thay đổi CR-01](https://github.com/nhuy3011/project-qldacnttt/issues/25)
- **Người phê duyệt:** Ý – Nhóm trưởng/Project Manager.
- **Kết quả:** Rejected – Closed as not planned.
