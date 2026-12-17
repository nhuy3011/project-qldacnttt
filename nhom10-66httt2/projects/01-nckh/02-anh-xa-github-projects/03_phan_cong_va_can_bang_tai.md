# 03. Báo Cáo Phân Công, Thống Kê Tải Công Việc và Cân Bằng Tải Trên GitHub Projects

- **Thuộc nhiệm vụ:** `TASK 02 — Ánh xạ phạm vi dự án NCKH vào GitHub Projects và Quản trị công việc nhóm`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Repository Fork:** [nhuy3011/project-qldacnttt](https://github.com/nhuy3011/project-qldacnttt) (Nhánh làm việc: `nhom10-66httt2`)
- **Tài liệu đối chiếu đồng bộ:**
  - [01_cau_hinh_github_project.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/02-anh-xa-github-projects/01_cau_hinh_github_project.md) (Cấu hình Project, Labels, Milestones, Custom Fields)
  - [02_bang_anh_xa_wbs_issues.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md) (Bảng ánh xạ 24 gói WBS Cấp 3 sang GitHub Issues)
  - [04_raci_va_kiem_soat_pham_vi.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md) (Ma trận RACI)
  - [02_bang_uoc_luong_pert_wbs.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) & [03_danh_gia_va_can_bang_nguon_luc.md](file:///d:/QLDACNTT/project-qldacnttt/nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md) (Ước lượng PERT & Cân bằng nguồn lực 12 tuần)

---

## Phần (a). Thống Kê Tải Công Việc Theo Từng Thành Viên và Đánh Giá Cân Bằng Tải

### A.1. Bảng thống kê theo GitHub Issue Assignee chính (trực tiếp từ `02_bang_anh_xa_wbs_issues.md`)

Trên GitHub Projects, toàn bộ **24 gói WBS thực thi** được ánh xạ thành **24 Issues** (`21` gói `[LÕI]` đang hoạt động + `3` gói `[DỰ PHÒNG]` đặt ở trạng thái `Backlog` chờ xét kích hoạt sau Mốc 2; `7` gói `[NGOÀI PV]` không tạo Issue thực thi). Sau khi rà soát và điều chỉnh lại `Estimate` cho các gói từ `WBS 2.1` đến `7.2` *(giữ nguyên hoàn toàn 4 gói `WBS 1.1`–`1.4` đã hoàn thành)*, phân bổ số Issue và tổng `Estimate` theo từng thành viên như sau:

| STT | Thành viên | GitHub Username | Vai trò NCKH | Số Issue Lõi (`[LÕI]`) | Danh sách mã WBS Lõi phụ trách chính | Tổng Estimate Lõi (`h`) | Tỷ trọng Lõi (%) | Issue Dự phòng (`Backlog`) | Tổng Estimate 24 Issues (`h`) |
| :-: | :--- | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | **Nguyễn Thị Như Ý** | `nhuy3011` | `PM` | **3** | `6.1`, `7.1`, `7.2` | **60.0** | 20.94% | 0 | **60.0** |
| 2 | **Ngô Thị Thanh Vân** | `Thanhvan1109206` | `Data` | **4** | `1.1` *(8.0h)*, `2.1`, `2.2`, `2.3` | **54.0** | 18.85% | 1 (`2.4`: 8.0h) | **62.0** |
| 3 | **Lê Việt Du** | `levietdu2006-bit` | `SymPy` | **5** | `1.2` *(7.5h)*, `3.1`, `3.2`, `3.3`, `3.4` | **60.5** | 21.12% | 0 | **60.5** |
| 4 | **Nguyễn Thị Diệu** | `dieung100206` | `ML/RL` | **5** | `1.3` *(8.0h)*, `4.1`, `4.2`, `4.3`, `4.4` | **56.0** | 19.55% | 1 (`4.6`: 10.0h) | **66.0** |
| 5 | **Nguyễn Thị Hằng** | `nguyennhang416` | `QA/Scope` | **4** | `1.4` *(8.0h)*, `5.1`, `5.2`, `5.3` | **56.0** | 19.55% | 1 (`6.2`: 9.0h) | **65.0** |
| | **TỔNG CỘNG** | **5 thành viên** | — | **21** | **`1.1`–`7.2` (trừ 3 dự phòng)** | **286.5** | **100.00%** | **3 (`27.0 h`)** | **313.5** |

**Kiểm tra chênh lệch tải trên GitHub Issues (`≤ 20%`):**
- **Xét 21 Issue `[LÕI]` (`286.5 h`):** Thấp nhất là **Ngô Thị Thanh Vân (`54.0 h`)**, cao nhất là **Lê Việt Du (`60.5 h`)**.
  - Chênh lệch theo mức thấp nhất: $(60.5 - 54.0) / 54.0 = \mathbf{12.04\%} \le 20\%$.
  - Chênh lệch theo mức cao nhất: $(60.5 - 54.0) / 60.5 = \mathbf{10.74\%} \le 20\%$.
  - Chênh lệch tỷ trọng đóng góp trên tổng `286.5 h`: $21.12\% - 18.85\% = \mathbf{2.27}$ điểm phần trăm.
- **Xét cả 24 Issue gồm 3 gói `[DỰ PHÒNG]` (`313.5 h`):** Thấp nhất là **Nguyễn Thị Như Ý (`60.0 h`)**, cao nhất là **Nguyễn Thị Diệu (`66.0 h`)** → chênh lệch $(66.0 - 60.0) / 60.0 = \mathbf{10.00\%} \le 20\%$ (và $9.09\%$ theo max).

### A.2. Bảng thống kê tải thực tế sau phân rã RACI đa thành viên & Cân bằng nguồn lực (12 tuần)

Do nhiều gói WBS (như `2.2`, `2.3`, `3.1`–`3.4`, `5.3`, `6.1`, `7.1`, `7.2`) có nhiều thành viên cùng giữ `R` phối hợp thực hiện theo Ma trận RACI, khi phân rã đúng giờ đóng góp thực tế vào **21 gói `[LÕI]` (`286.5 h`)** cộng thêm **4 nhóm công việc ẩn + giờ khắc phục SPOF (`82.5 h`)** từ Task 03, tải thực tế của từng thành viên so với quỹ giờ khả dụng (`468.0 h`, `Focus Factor = 0.75`) đạt trạng thái cân bằng như sau:

| STT | Thành viên | GitHub Username | Giờ từ 21 gói `[LÕI]` (h) | Giờ công việc ẩn & SPOF (h) | Tổng tải thực tế `Demand` (h) | Quỹ giờ khả dụng `Available` (h) | Tỷ lệ tải `Utilization` (%) | Đỉnh tải theo giai đoạn (`GĐ1`/`GĐ2`/`GĐ3`) | Trạng thái |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | **Nguyễn Thị Như Ý** | `nhuy3011` | 49.0 | 19.5 | **68.5** | 90.0 | **76.11%** | 91.7% *(GĐ1)* | ✅ Cân bằng |
| 2 | **Ngô Thị Thanh Vân** | `Thanhvan1109206` | 53.5 | 15.5 | **69.0** | 84.0 | **82.14%** | 97.2% *(GĐ1)* | ✅ Cân bằng |
| 3 | **Lê Việt Du** | `levietdu2006-bit` | 54.0 | 19.5 | **73.5** | 90.0 | **81.67%** | 95.8% *(GĐ1)* | ✅ Cân bằng |
| 4 | **Nguyễn Thị Diệu** | `dieung100206` | 67.0 | 14.0 | **81.0** | 102.0 | **79.41%** | 90.3% *(GĐ1)* | ✅ Cân bằng |
| 5 | **Nguyễn Thị Hằng** | `nguyennhang416` | 63.0 | 14.0 | **77.0** | 102.0 | **75.49%** | 90.3% *(GĐ1)* | ✅ Cân bằng |
| | **TOÀN NHÓM** | **5 thành viên** | **286.5** | **82.5** | **369.0** | **468.0** | **78.85%** | **93.1% *(GĐ1)*** | ✅ **Đạt chuẩn** |

### A.3. Đánh giá mức độ cân bằng tải tổng thể

1. **Cân bằng đầu việc trên GitHub Projects (`Số Issue` & `Estimate`):**
   - Mỗi thành viên phụ trách chính từ **3 đến 5 Issue lõi** (`3–6` Issue nếu tính cả gói dự phòng), không có thành viên bị dồn quá nhiều đầu việc hay bỏ trống trách nhiệm.
   - Tổng `Estimate` của các Issue phụ trách chính dao động hẹp trong khoảng **`54.0 h – 60.5 h`** (chênh lệch **`12.04%`**, thấp hơn nhiều so với ngưỡng `20%`), khắc phục hoàn toàn tình trạng chênh lệch trước đó (`44.0 h – 73.0 h`, tương đương `> 39%`).
2. **Cân bằng tải thực tế theo năng lực & quỹ thời gian (`Utilization` & giờ công):**
   - **Không ai bị quá tải:** Toàn bộ 5 thành viên có `Utilization` tổng trong khoảng **`75.49% – 82.14%`** và tải từng giai đoạn (`GĐ1`, `GĐ2`, `GĐ3`) đều **$\le 97.2\%$ ($\le 100\%$)**.
   - **Chênh lệch tải hợp lý:** Chênh lệch `Utilization` giữa cao nhất và thấp nhất chỉ là $82.14\% - 75.49\% = \mathbf{6.65}$ điểm phần trăm (`≤ 20%`); chênh lệch số giờ làm việc thực tế giữa người ít nhất (`68.5 h`) và nhiều nhất (`81.0 h`) là **`18.25%`** theo min (`15.43%` theo max), đều **$\le 20\%$**.
   - **An toàn dự phòng:** Tổng giờ cơ sở cộng **15% quỹ dự phòng rủi ro** ($369.0 + 55.35 = \mathbf{424.35\text{ h}}$) vẫn thấp hơn quỹ giờ khả dụng `468.0 h` (còn đệm an toàn **`43.65 h`**).
3. **Kiểm soát phạm vi & Lưu ý đồng bộ:**
   - **3 gói `[DỰ PHÒNG]`** (`2.4`, `4.6`, `6.2` = `27.0 h`) giữ ở trạng thái `Backlog` từ Tuần 9, không cộng vào đường cơ sở `286.5 h` / `369.0 h`; **7 gói `[NGOÀI PV]`** không tạo Issue thực thi.
   - **Điểm cần tiếp tục cập nhật trên bảng ánh xạ `02`:** 4 Issue đã khởi tạo (`#1`–`#4` tương ứng `WBS 1.1`–`1.4`) được giữ nguyên Estimate & Assignee (`Thanhvan1109206`, `levietdu2006-bit`, `dieung100206`, `nguyennhang416`); các Issue `WBS 2.1`–`7.2` sau khi tạo chính thức trên GitHub sẽ điền nốt `#id`, `Start Date`, `Target Date` và `Estimate` khớp đúng bảng A.1.

---

## Phần (b). Báo Cáo Kết Quả Mô Phỏng Vòng Đời Issue (Tối Thiểu 02 Issue)

*(Phần nội dung chi tiết cho mục (b) — kèm link Issue và SHA commit tham chiếu — sẽ được thành viên phụ trách cập nhật bổ sung tại đây.)*

---

## Phần (c). Báo Cáo Xử Lý Tình Huống Change Request `[CR-01]`

*(Phần nội dung chi tiết cho mục (c) — kèm link Issue xử lý Change Request `[CR-01]` — sẽ được thành viên phụ trách cập nhật bổ sung tại đây.)*
