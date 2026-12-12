# 01. CẤU HÌNH GITHUB PROJECT VÀ QUY ƯỚC QUẢN LÝ CÔNG VIỆC

- **Thuộc nhiệm vụ:** `TASK 02 — Thiết lập và quản lý dự án trên GitHub Projects`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Repository Fork:** [nhuy3011/project-qldacnttt](https://github.com/nhuy3011/project-qldacnttt)
- **Nhánh làm việc:** `nhom10-66httt2`
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*).
- **Thời gian thực hiện:** 12 tuần.
- **Người phụ trách cấu hình:** Nguyễn Thị Như Ý (Project Manager).

---

## Phần 1. Mục Đích và Nguyên Tắc Quản Lý Dự Án

### 1.1. Mục đích

Tài liệu này quy định cấu hình và cách sử dụng GitHub Projects để quản lý, phân công, theo dõi và kiểm soát tiến độ thực hiện đề tài NCKH của nhóm `nhom10-66httt2`.

GitHub được sử dụng làm nền tảng quản lý tập trung với các chức năng:

- **GitHub Projects:** Quản lý công việc, tiến độ, thời gian và nguồn lực.
- **GitHub Issues:** Giao nhiệm vụ, mô tả công việc và theo dõi kết quả.
- **GitHub Labels:** Phân loại công việc, mức độ ưu tiên và kiểm soát phạm vi.
- **GitHub Milestones:** Theo dõi các mốc quan trọng của dự án.
- **GitHub Commits:** Theo dõi lịch sử đóng góp của từng thành viên.

### 1.2. Nguyên tắc quản lý

1. Mỗi gói công việc WBS cấp 3 thuộc phạm vi thực hiện được ánh xạ thành một GitHub Issue tương ứng.
2. Mỗi Issue phải có mã WBS, người phụ trách, sản phẩm đầu ra và tiêu chí nghiệm thu.
3. Mọi thành viên phải cập nhật trạng thái công việc thường xuyên trên GitHub Projects.
4. Các nhiệm vụ phải được gắn Labels phù hợp.
5. Những công việc dự phòng chỉ được kích hoạt khi có quyết định tại Mốc 2.
6. Các thay đổi về phạm vi phải tuân thủ quy trình Change Request tại tài liệu Task 01.
7. Không commit trực tiếp vào nhánh `main`.

---

## Phần 2. Cấu Hình Repository và Nhánh Làm Việc

### 2.1. Thông tin Repository

| Thuộc tính | Giá trị |
| :--- | :--- |
| Nền tảng | GitHub |
| Tài khoản sở hữu Fork | `nhuy3011` |
| Tên Repository | `project-qldacnttt` |
| Repository URL | https://github.com/nhuy3011/project-qldacnttt |
| Nhánh chính | `main` |
| Nhánh làm việc nhóm | `nhom10-66httt2` |
| Quy mô nhóm | 5 thành viên |

**Quy định:**

- Sử dụng kho Fork hiện có của nhóm, không tạo Fork mới.
- Tất cả thành viên làm việc trên nhánh `nhom10-66httt2`.
- Không commit trực tiếp vào `main`.
- Không tự ý sửa `README.md`, `.gitignore` và `_template_nhom/`.
- Không đưa các tệp rác, file nén không cần thiết hoặc trọng số mô hình lên kho Git của lớp.

### 2.2. Cấu trúc thư mục quản lý Task 02

```text
nhom10-66httt2/
│
├── danhsachnhom.md
│
└── projects/
    └── 01-nckh/
        │
        ├── 01-pham-vi-du-an/
        │   ├── 01_tong_quan_va_muc_tieu.md
        │   ├── 02_tuyen_bo_pham_vi.md
        │   ├── 03_wbs_phan_ra_cong_viec.md
        │   └── 04_raci_va_kiem_soat_pham_vi.md
        │
        └── 02-anh-xa-github-projects/
            ├── 01_cau_hinh_github_project.md
            ├── 01_phan_tich_va_liet_ke_nhiem_vu.md
            └── ...
```

---

## Phần 3. Cấu Hình GitHub Projects

### 3.1. Thiết lập Project

Nhóm sử dụng GitHub Projects để quản lý tập trung 24 nhiệm vụ được phân rã từ WBS.

| Thuộc tính | Thiết lập |
| :--- | :--- |
| Tên Project đề xuất | `NCKH - Nhóm 10 - LLM Calculus RLVR + SymPy` |
| Repository liên kết | `nhuy3011/project-qldacnttt` |
| Nhánh làm việc | `nhom10-66httt2` |
| Loại quản lý | Board, Table và Roadmap |
| Đơn vị ước lượng | Person-hours |
| Số lượng Issues | 24 |
| Thời gian | 12 tuần |
| Người quản lý | Nguyễn Thị Như Ý |

### 3.2. Các trường dữ liệu (Custom Fields)

Nhóm thiết lập các trường dữ liệu để theo dõi công việc:

| STT | Tên trường | Kiểu dữ liệu | Mục đích |
| :-: | :--- | :--- | :--- |
| 1 | Status | Single Select | Theo dõi trạng thái công việc |
| 2 | Priority | Single Select | Xác định mức độ ưu tiên |
| 3 | Estimate | Number | Ước lượng giờ công theo PERT |
| 4 | Start Date | Date | Ngày bắt đầu công việc |
| 5 | Target Date | Date | Ngày dự kiến hoàn thành |
| 6 | WBS | Text | Mã gói công việc WBS |
| 7 | Assignee | Assignees | Người chịu trách nhiệm |

### 3.3. Quy ước trạng thái công việc

| Trạng thái | Ý nghĩa |
| :--- | :--- |
| Todo | Công việc chưa bắt đầu |
| In Progress | Công việc đang thực hiện |
| In Review | Công việc đang được kiểm tra |
| Done | Công việc đã hoàn thành và nghiệm thu |
| Backlog | Công việc dự phòng, chưa được kích hoạt |

**Quy tắc chuyển trạng thái:**

- Todo → In Progress: Thành viên bắt đầu thực hiện.
- In Progress → In Review: Hoàn thành phần việc và gửi kiểm tra.
- In Review → Done: Đạt đầy đủ tiêu chí nghiệm thu.
- Backlog → Todo: Nhóm trưởng phê duyệt kích hoạt công việc dự phòng.

### 3.4. Quy ước cập nhật tiến độ

- Thành viên cập nhật trạng thái Issue khi có thay đổi thực tế.
- Trường `Estimate` phải khớp giá trị `E` trong bảng PERT, đơn vị giờ và làm tròn 1 chữ số thập phân.
- `Start Date` và `Target Date` phải khớp lịch sau cân bằng nguồn lực.
- Nhóm trưởng và người phụ trách QA kiểm tra tính đồng bộ giữa GitHub Projects và tài liệu PERT.
- Sử dụng Table để đối chiếu dữ liệu và Roadmap để theo dõi tiến độ theo thời gian.

---

## Phần 4. Thiết Lập Bộ Labels Chuẩn

Nhóm thống nhất xây dựng 11 Labels, chia thành 3 nhóm phân loại.

### 4.1. Nhóm loại công việc (Type)

| Label | Màu đề xuất | Mô tả |
| :--- | :--- | :--- |
| `type:research` | `#8B5CF6` | Nghiên cứu, tìm hiểu phương pháp |
| `type:docs` | `#0075CA` | Soạn thảo tài liệu, báo cáo |
| `type:design` | `#D876E3` | Thiết kế kiến trúc, sơ đồ |
| `type:dev` | `#1D76DB` | Phát triển, lập trình |
| `type:test` | `#0E8A16` | Kiểm thử và đánh giá |
| `type:change-request` | `#FBCA04` | Yêu cầu thay đổi phạm vi |

### 4.2. Nhóm mức độ ưu tiên (Priority)

| Label | Màu đề xuất | Mô tả |
| :--- | :--- | :--- |
| `priority:high` | `#D93F0B` | Công việc ưu tiên cao |
| `priority:medium` | `#FBCA04` | Công việc ưu tiên trung bình |
| `priority:low` | `#0E8A16` | Công việc ưu tiên thấp |

### 4.3. Nhóm kiểm soát trạng thái / phạm vi

| Label | Màu đề xuất | Mô tả |
| :--- | :--- | :--- |
| `blocked` | `#B60205` | Công việc đang bị cản trở |
| `out-of-scope` | `#6A737D` | Công việc nằm ngoài phạm vi dự án |

### 4.4. Quy định sử dụng Labels

- Mỗi Issue nên có ít nhất một Label thuộc nhóm `type`.
- Mỗi Issue được gắn mức ưu tiên phù hợp.
- Label `blocked` được sử dụng khi công việc bị phụ thuộc hoặc gặp trở ngại.
- Label `out-of-scope` dùng để nhận diện các yêu cầu nằm ngoài phạm vi, không đưa vào kế hoạch thực thi.
- Ba Issue dự phòng phải được nhận diện riêng bằng trạng thái Backlog và nhãn dự phòng phù hợp.

---

## Phần 5. Biểu Mẫu Mô Tả Issue Chuẩn

### 5.1. Mục đích

Thống nhất cấu trúc mô tả công việc nhằm đảm bảo các thành viên hiểu rõ nhiệm vụ, sản phẩm cần bàn giao và điều kiện nghiệm thu.

### 5.2. Mẫu Issue bắt buộc

Khi tạo Issue mới, thành viên sử dụng biểu mẫu sau:

```markdown
## 1. Mã WBS
- Mã WBS: [Ví dụ: 1.1]

## 2. Mô tả công việc
- Nội dung công việc:
- Mục tiêu cần đạt:
- Người phụ trách:
- Thời hạn hoàn thành:

## 3. Sản phẩm đầu ra (Deliverable)
- Sản phẩm cần bàn giao:
- Định dạng / vị trí lưu sản phẩm:

## 4. Phụ thuộc công việc (Dependencies)
- Depends on #id: [Số Issue phụ thuộc nếu có]
- Nếu không có: Không có.

## 5. Tiêu chí nghiệm thu (Acceptance Criteria)
- [ ] Hoàn thành đầy đủ nội dung công việc.
- [ ] Sản phẩm đầu ra đúng yêu cầu.
- [ ] Tài liệu hoặc mã nguồn được lưu đúng vị trí.
- [ ] Kết quả được kiểm tra và xác nhận.
```

### 5.3. Quy định sử dụng

1. Mỗi nhiệm vụ thực thi phải có một Issue tương ứng.
2. Bắt buộc điền đủ 5 mục trong biểu mẫu.
3. Mã WBS phải khớp với tài liệu `03_wbs_phan_ra_cong_viec.md`.
4. Người thực hiện phải được gán vào Issue.
5. Nếu có công việc phụ thuộc, ghi rõ số Issue liên quan.
6. Chỉ đóng Issue khi các tiêu chí nghiệm thu đã đạt.

---

## Phần 6. Cấu Hình Milestones và Lộ Trình 12 Tuần

Nhóm sử dụng Milestones để kiểm soát các giai đoạn quan trọng của dự án.

| Milestone | Thời gian | Nội dung nghiệm thu |
| :--- | :--- | :--- |
| Mốc 0 | Khởi động dự án | Hoàn thiện kế hoạch, phạm vi và phân công |
| Mốc 1 | Cuối Tuần 4 | Hoàn thành nền tảng nghiên cứu, dữ liệu và các thành phần ban đầu |
| Mốc 2 | Cuối Tuần 8 | Hoàn thành huấn luyện, tích hợp và đánh giá bước đầu |
| Mốc 3 – Code Freeze | Cuối Tuần 11 | Khóa mã nguồn, hoàn thiện thực nghiệm và báo cáo |
| Bảo vệ | Tuần 12 | Hoàn thiện slide và bảo vệ kết quả nghiên cứu |

### 6.1. Quy định theo dõi Milestones

- Các Issue phải được gắn Milestone tương ứng.
- Nhóm trưởng kiểm tra số Issue hoàn thành trước mỗi mốc.
- Các nhiệm vụ chưa đạt phải được ghi nhận và có kế hoạch khắc phục.
- Mốc 3 là thời điểm Code Freeze, hạn chế thay đổi mã nguồn và phạm vi trừ trường hợp được phê duyệt.

---

## Phần 7. Ánh Xạ WBS Với GitHub Issues và Phân Công Thành Viên

### 7.1. Nguyên tắc ánh xạ

Toàn bộ 24 nhiệm vụ `T-01` đến `T-24` được ánh xạ tương ứng với 24 gói công việc WBS cấp 3 thuộc phạm vi thực hiện.

Cơ cấu bao gồm:

- 21 gói công việc `[LÕI]`.
- 3 gói công việc `[DỰ PHÒNG]`.
- 7 gói công việc `[NGOÀI PHẠM VI]` không tạo nhiệm vụ thực thi trong đường cơ sở.

### 7.2. Bảng phân công nhiệm vụ

| Mã Issue | Mã WBS | Người phụ trách | Phân loại |
| :---: | :---: | :--- | :--- |
| T-01 | 1.1 | Nguyễn Thị Như Ý | Lõi |
| T-02 | 1.2 | Nguyễn Thị Như Ý | Lõi |
| T-03 | 1.3 | Nguyễn Thị Như Ý | Lõi |
| T-04 | 1.4 | Nguyễn Thị Như Ý | Lõi |
| T-05 | 2.1 | Ngô Thị Thanh Vân | Lõi |
| T-06 | 2.2 | Ngô Thị Thanh Vân | Lõi |
| T-07 | 2.3 | Ngô Thị Thanh Vân | Lõi |
| T-08 | 2.4 | Ngô Thị Thanh Vân | Dự phòng |
| T-09 | 3.1 | Lê Việt Du | Lõi |
| T-10 | 3.2 | Lê Việt Du | Lõi |
| T-11 | 3.3 | Lê Việt Du | Lõi |
| T-12 | 3.4 | Lê Việt Du | Lõi |
| T-13 | 4.1 | Nguyễn Thị Diệu | Lõi |
| T-14 | 4.2 | Nguyễn Thị Diệu | Lõi |
| T-15 | 4.3 | Nguyễn Thị Diệu | Lõi |
| T-16 | 4.4 | Nguyễn Thị Diệu | Lõi |
| T-17 | 4.6 | Nguyễn Thị Diệu | Dự phòng |
| T-18 | 5.1 | Nguyễn Thị Hằng | Lõi |
| T-19 | 5.2 | Nguyễn Thị Hằng | Lõi |
| T-20 | 5.3 | Nguyễn Thị Hằng | Lõi |
| T-21 | 6.1 | Nguyễn Thị Như Ý | Lõi |
| T-22 | 6.2 | Nguyễn Thị Hằng | Dự phòng |
| T-23 | 7.1 | Nguyễn Thị Như Ý | Lõi |
| T-24 | 7.2 | Nguyễn Thị Như Ý | Lõi |

**Lưu ý:** Bảng trên thể hiện người phụ trách chính theo phân công RACI. Vai trò A/R/C/I chi tiết được xác định trong `04_raci_va_kiem_soat_pham_vi.md`.

### 7.3. Quy định đối với nhiệm vụ dự phòng

Ba nhiệm vụ dự phòng gồm:

- `T-08` – WBS `2.4`.
- `T-17` – WBS `4.6`.
- `T-22` – WBS `6.2`.

Quy định:

1. Ban đầu đặt trạng thái Backlog.
2. Gắn nhãn nhận diện `[DỰ PHÒNG]`.
3. Ngày bắt đầu dự kiến từ Tuần 9.
4. Chỉ chuyển sang Todo/In Progress khi có quyết định kích hoạt tại Mốc 2.
5. Không tự ý cộng giờ công dự phòng vào đường cơ sở khi chưa kích hoạt.

---

## Phần 8. Quy Trình Làm Việc và Kiểm Soát Git

### 8.1. Quy trình thực hiện công việc

```text
Nhóm trưởng tạo / phân công Issue
              |
              v
Thành viên nhận nhiệm vụ
              |
              v
Đọc WBS và tiêu chí nghiệm thu
              |
              v
Cập nhật Status: In Progress
              |
              v
Thực hiện công việc trên máy cá nhân
              |
              v
Git add -> Commit -> Push
              |
              v
Cập nhật Deliverable lên GitHub
              |
              v
Chuyển Status: In Review
              |
              v
Nhóm trưởng / người kiểm tra đánh giá
              |
       +------+------+
       |             |
      Đạt          Chưa đạt
       |             |
       v             v
      Done       Yêu cầu sửa
```

### 8.2. Quy ước Commit

Mỗi thành viên phải sử dụng thông điệp Commit có mã nhiệm vụ tương ứng.

Cấu trúc:

```bash
git commit -m "[task02] Noi dung cong viec"
```

Ví dụ:

```bash
git commit -m "[task02] Configure GitHub Project and Issues"
```

### 8.3. Các lệnh Git cơ bản

Cập nhật nhánh làm việc:

```bash
git checkout nhom10-66httt2
git pull origin nhom10-66httt2
```

Kiểm tra thay đổi:

```bash
git status
```

Đưa tài liệu vào Staging:

```bash
git add projects/01-nckh/02-anh-xa-github-projects/
```

Commit và Push:

```bash
git commit -m "[task02] Complete GitHub Project configuration"
git push origin nhom10-66httt2
```

---

## Phần 9. Phân Công Trách Nhiệm Quản Lý GitHub Projects

| Thành viên | Vai trò | Trách nhiệm chính |
| :--- | :--- | :--- |
| Nguyễn Thị Như Ý | PM / Project Manager | Quản lý Project, phân công Issues, kiểm soát tiến độ và phạm vi |
| Ngô Thị Thanh Vân | Data / BA | Quản lý các nhiệm vụ dữ liệu và nghiên cứu đầu vào |
| Lê Việt Du | SymPy / QA | Theo dõi nhiệm vụ tính toán ký hiệu, Verifier và Sandbox |
| Nguyễn Thị Diệu | ML / RL | Quản lý nhiệm vụ mô hình LLM, SFT và RLVR |
| Nguyễn Thị Hằng | QA / Scope | Kiểm tra tiêu chí nghiệm thu, trạng thái và phạm vi |

---

## Phần 10. Checklist Kiểm Tra Cấu Hình GitHub Project

Nhóm sử dụng checklist sau để tự kiểm tra trước khi nghiệm thu Task 02.

### 10.1. Cấu hình Repository

- [ ] Sử dụng đúng Repository Fork hiện có.
- [ ] Làm việc trên nhánh `nhom10-66httt2`.
- [ ] Bật tính năng Issues trong Settings.
- [ ] Không commit trực tiếp vào `main`.

### 10.2. Cấu hình Labels

- [ ] Tạo đủ 6 Labels thuộc nhóm Type.
- [ ] Tạo đủ 3 Labels thuộc nhóm Priority.
- [ ] Tạo đủ 2 Labels thuộc nhóm trạng thái/phạm vi.
- [ ] Kiểm tra tên và màu sắc Labels.

### 10.3. Cấu hình Issues

- [ ] Xây dựng biểu mẫu mô tả Issue chuẩn.
- [ ] Có đủ 5 mục bắt buộc.
- [ ] Các Issue có mã WBS tương ứng.
- [ ] Có người phụ trách và tiêu chí nghiệm thu.

### 10.4. Cấu hình GitHub Projects

- [ ] Tạo Project và liên kết Repository.
- [ ] Thiết lập các trường Status, Priority, Estimate.
- [ ] Thiết lập Start Date và Target Date.
- [ ] Thiết lập WBS và Assignee.
- [ ] Tạo các View Board, Table và Roadmap.

### 10.5. Cấu hình Milestones và kiểm soát

- [ ] Tạo Milestone Mốc 1 – Tuần 4.
- [ ] Tạo Milestone Mốc 2 – Tuần 8.
- [ ] Tạo Milestone Mốc 3 – Code Freeze Tuần 11.
- [ ] Theo dõi mốc Bảo vệ Tuần 12.
- [ ] Ánh xạ 24 nhiệm vụ với WBS.
- [ ] Nhận diện 3 nhiệm vụ dự phòng.
- [ ] Kiểm tra sự đồng bộ giữa WBS, Issues và GitHub Projects.

---

## Phần 11. Kết Luận

Việc thiết lập GitHub Projects giúp nhóm `nhom10-66httt2` quản lý tập trung toàn bộ nhiệm vụ của đề tài NCKH, đảm bảo mỗi công việc đều có người phụ trách, thời hạn, sản phẩm đầu ra và tiêu chí nghiệm thu cụ thể.

Thông qua hệ thống Issues, Labels, Custom Fields và Milestones, nhóm có thể theo dõi tiến độ theo từng tuần, kiểm soát sự phụ thuộc giữa các công việc và phát hiện sớm những nhiệm vụ gặp trở ngại.

Đặc biệt, việc ánh xạ 24 Issues với 24 gói WBS thực thi giúp đảm bảo tính nhất quán giữa kế hoạch phạm vi Task 01, kế hoạch quản lý GitHub Projects Task 02 và dự toán nguồn lực Task 03.

**Kết luận:** GitHub Projects là công cụ quản lý và kiểm soát tiến độ tập trung của nhóm trong suốt 12 tuần thực hiện đề tài, hỗ trợ minh bạch hóa trách nhiệm, theo dõi kết quả và đảm bảo các sản phẩm bàn giao đáp ứng yêu cầu nghiên cứu khoa học.