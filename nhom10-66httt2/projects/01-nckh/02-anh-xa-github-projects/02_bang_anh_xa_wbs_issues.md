# 02. Bảng Ánh Xạ WBS Cấp 3 Sang GitHub Issues (Traceability Matrix)

- **Thuộc nhiệm vụ:** `TASK 02 — Ánh xạ phạm vi dự án NCKH vào GitHub Projects và Quản trị công việc nhóm`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Repository Fork:** [nhuy3011/project-qldacnttt](https://github.com/nhuy3011/project-qldacnttt) (Nhánh: `nhom10-66httt2`)
- **Tài liệu đối chiếu:**
  - `../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` (WBS 3 cấp — 21 `[LÕI]`, 3 `[DỰ PHÒNG]`, 7 `[NGOÀI PV]`)
  - `../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI)
  - `01_cau_hinh_github_project.md` (Quy ước Project, Labels, Milestones, Custom Fields)
  - `../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md` (Giá trị `Estimate = E` theo PERT)

> **Quy tắc cập nhật nhóm:** Theo quy định Task 02 (*"mỗi thành viên tự cập nhật các dòng ánh xạ Issue của mình trong `02_bang_anh_xa_wbs_issues.md` để 100% thành viên đều có commit `[task02]`"*), các thành viên tự điền mã `#id`, ngày `Start Date` / `Target Date` và `Trạng thái` thực tế trên GitHub Projects cho phần việc mình phụ trách (`R` / Assignee).

---

## Phần 1. Bảng Ma Trận Truy Vết WBS Cấp 3 → GitHub Issues (24 Gói Thực Thi)

| Mã WBS | Tên gói công việc | Mã & Link Issue (`#id`) | Milestone | Người thực hiện (`R` — GitHub Username) | Estimate (`h`) | Start Date | Target Date | Phụ thuộc (`Depends on`) | Trạng thái | Priority / nhãn |
| :---: | :--- | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1.1** | Lập Tổng quan, Mục tiêu SMART & Stakeholders | [`#1`](https://github.com/nhuy3011/project-qldacnttt/issues/1) | `Mốc 0 — Khởi tạo` | `Thanhvan1109206` *(Ngô Thị Thanh Vân)* | `8.0` | `2026-12-01` | `2026-12-01` | — | `Done` | `Medium` / `priority:medium` |
| **1.2** | Xây dựng Tuyên bố phạm vi (`In/Out-of-Scope`) | [`#2`](https://github.com/nhuy3011/project-qldacnttt/issues/2) | `Mốc 0 — Khởi tạo` | `levietdu2006-bit` *(Lê Việt Du)* | `7.5` | `2026-12-01` | `2026-12-02` | `Depends on #1` | `Done` | `Medium` / `priority:medium` |
| **1.3** | Phân rã WBS 3 cấp & Từ điển WBS | [`#3`](https://github.com/nhuy3011/project-qldacnttt/issues/3) | `Mốc 0 — Khởi tạo` | `dieung100206` *(Nguyễn Thị Diệu)* | `8.0` | `2026-12-03` | `2026-12-04` | `Depends on #2` | `Done` | `Medium` / `priority:medium` |
| **1.4** | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | [`#4`](https://github.com/nhuy3011/project-qldacnttt/issues/4) | `Mốc 0 — Khởi tạo` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `8.0` | `2026-12-12` | `2026-12-13` | `Depends on #3` | `Done` | `Medium` / `priority:medium` |
| **2.1** | Thu thập & lọc dữ liệu Giải tích một biến (`train`/`val`/`test`) | [`#5`](https://github.com/nhuy3011/project-qldacnttt/issues/5) | `Mốc 1 — Tuần 4` | `Thanhvan1109206` | `20.0` | `2026-12-14` | `2026-12-21` | `Depends on #2` | `Todo` | `High` / `priority:high` |
| **2.2** | Chuẩn hóa bài toán & đáp án LaTeX (`\boxed{...}`) | [`#6`](https://github.com/nhuy3011/project-qldacnttt/issues/6) | `Mốc 1 — Tuần 4` | `Thanhvan1109206` | `22.0` | `2026-12-16` | `2026-12-26` | `Depends on #5, #9` | `Todo` | `Medium` / `priority:medium` |
| **2.3** | Xây dựng bộ sinh bài toán Giải tích bằng SymPy | [`#7`](https://github.com/nhuy3011/project-qldacnttt/issues/7) | `Mốc 1 — Tuần 4` | `Thanhvan1109206` | `23.0` | `2026-12-18` | `2027-01-03` *(Mốc 1 + 8.0h đầu Tuần 5)* | `Depends on #5, #9` | `Todo` | `High` / `priority:high` |
| **2.4** | Biên soạn & hiệu đính tập test song ngữ Anh–Việt `[DỰ PHÒNG]` | [`#8`](https://github.com/nhuy3011/project-qldacnttt/issues/8) | `Mốc 3 — Tuần 11` | `Thanhvan1109206` | `10.0` *(Dự phòng)* | `2027-01-25` | `2027-02-03` | `Depends on #6` | `Backlog` | `Low` / `priority:low`, `reserve` |
| **3.1** | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ | [`#9`](https://github.com/nhuy3011/project-qldacnttt/issues/9) | `Mốc 1 — Tuần 4` | `levietdu2006-bit` | `17.5` | `2026-12-14` | `2026-12-20` | `Depends on #2` | `Todo` | `Medium` / `priority:medium` |
| **3.2** | Bộ kiểm chứng tương đương ký hiệu (*Symbolic Verifier*) | [`#10`](https://github.com/nhuy3011/project-qldacnttt/issues/10) | `Mốc 1 — Tuần 4` | `levietdu2006-bit` | `20.0` | `2026-12-18` | `2026-12-27` | `Depends on #9` | `Todo` | `High` / `priority:high` |
| **3.3** | Giao diện gọi công cụ SymPy cho LLM (*Tool-use*) | [`#11`](https://github.com/nhuy3011/project-qldacnttt/issues/11) | `Mốc 1 — Tuần 4` | `levietdu2006-bit` | `16.0` | `2026-12-19` | `2026-12-25` | `Depends on #9` | `Todo` | `Medium` / `priority:medium` |
| **3.4** | Cô lập Sandbox & giới hạn tài nguyên | [`#12`](https://github.com/nhuy3011/project-qldacnttt/issues/12) | `Mốc 1 — Tuần 4` | `levietdu2006-bit` | `19.0` | `2026-12-21` | `2026-12-27` | `Depends on #11` | `Todo` | `High` / `priority:high` |
| **4.1** | Thiết lập Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | [`#13`](https://github.com/nhuy3011/project-qldacnttt/issues/13) | `Mốc 1 — Tuần 4` | `dieung100206` | `12.5` | `2026-12-20` | `2026-12-27` | `Depends on #2` | `Todo` | `Medium` / `priority:medium` |
| **4.2** | Huấn luyện Cold-start SFT (`LoRA/QLoRA`) định dạng gọi tool | [`#14`](https://github.com/nhuy3011/project-qldacnttt/issues/14) | `Mốc 2 — Tuần 8` | `dieung100206` | `18.0` | `2026-12-25` *(sớm Tuần 4)* | `2027-01-04` | `Depends on #6, #11` | `Todo` | `High` / `priority:high` |
| **4.3** | Thiết kế hàm phần thưởng đa thành phần (*Outcome + Format/Tool*) | [`#15`](https://github.com/nhuy3011/project-qldacnttt/issues/15) | `Mốc 2 — Tuần 8` | `dieung100206` | `15.5` | `2026-12-28` | `2027-01-06` | `Depends on #10, #12` | `Todo` | `Medium` / `priority:medium` |
| **4.4** | Triển khai huấn luyện RLVR (`GRPO/PPO`) với SymPy Verifier | [`#16`](https://github.com/nhuy3011/project-qldacnttt/issues/16) | `Mốc 2 — Tuần 8` | `dieung100206` | `22.0` | `2027-01-05` | `2027-01-24` | `Depends on #14, #15` | `Todo` | `High` / `priority:high` |
| **4.6** | Học tăng cường đa lượt tương tác công cụ `[DỰ PHÒNG]` | [`#17`](https://github.com/nhuy3011/project-qldacnttt/issues/17) | `Mốc 3 — Tuần 11` | `dieung100206` | `13.0` *(Dự phòng)* | `2027-01-25` | `2027-02-06` | `Depends on #16` | `Backlog` | `Low` / `priority:low`, `reserve` |
| **5.1** | Pipeline đánh giá tự động đa chỉ số (`Pass@1`, `Tool Error`) | [`#18`](https://github.com/nhuy3011/project-qldacnttt/issues/18) | `Mốc 2 — Tuần 8` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `17.0` | `2027-01-08` | `2027-01-24` | `Depends on #6, #10, #13` | `Todo` | `Medium` / `priority:medium` |
| **5.2** | Thực nghiệm Ablation Study (5 cấu hình đối chứng) | [`#19`](https://github.com/nhuy3011/project-qldacnttt/issues/19) | `Mốc 3 — Tuần 11` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `30.0` | `2027-01-19` *(sớm Tuần 8)* | `2027-02-07` | `Depends on #16, #18` | `Todo` | `Medium` / `priority:medium` |
| **5.3** | Phân tích định tính lỗi & nghiên cứu tình huống | [`#20`](https://github.com/nhuy3011/project-qldacnttt/issues/20) | `Mốc 3 — Tuần 11` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `24.0` | `2027-02-04` | `2027-02-14` | `Depends on #19` | `Todo` | `High` / `priority:high` |
| **6.1** | Đảm bảo tái lập & theo dõi thực nghiệm (`Config, Seed, Log`) | [`#21`](https://github.com/nhuy3011/project-qldacnttt/issues/21) | `Mốc 3 — Tuần 11` | `nhuy3011` *(Nguyễn Thị Như Ý)* | `19.0` | `2026-12-14` | `2027-02-14` | `Depends on #1` | `Todo` | `Medium` / `priority:medium` |
| **6.2** | Giao diện Web Demo tương tác (Gradio / Streamlit) `[DỰ PHÒNG]` | [`#22`](https://github.com/nhuy3011/project-qldacnttt/issues/22) | `Mốc 3 — Tuần 11` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `12.0` *(Dự phòng)* | `2027-01-25` | `2027-02-05` | `Depends on #16` | `Backlog` | `Low` / `priority:low`, `reserve` |
| **7.1** | Soạn tài liệu kỹ thuật & hướng dẫn sử dụng mã nguồn (`README.md`) | [`#23`](https://github.com/nhuy3011/project-qldacnttt/issues/23) | `Mốc 3 — Tuần 11` | `nhuy3011` *(Nguyễn Thị Như Ý)* | `22.0` | `2027-02-02` | `2027-02-14` | `Depends on #18, #21` | `Todo` | `Medium` / `priority:medium` |
| **7.2** | Hoàn thiện báo cáo khoa học tổng kết & Slide bảo vệ | [`#24`](https://github.com/nhuy3011/project-qldacnttt/issues/24) | `Bảo vệ — Tuần 12` | `nhuy3011` *(PM chủ trì)*; đồng Assignees: `dieung100206`, `levietdu2006-bit`, `nguyennhang416`, `Thanhvan1109206` | `41.0` | `2027-01-15` *(khung GĐ2)* | `2027-02-20` | `Depends on #19, #20, #23` | `Todo` | `Medium` / `priority:medium` |

---

## Phần 2. Xác Nhận Không Tạo Issue Thực Thi Cho 7 Gói Ngoài Phạm Vi (`Out-of-Scope`)

Tuân thủ mục 12.10 của `01_cau_hinh_github_project.md` và mục 3.3 của `04_raci_va_kiem_soat_pham_vi.md`, **7 gói WBS `[NGOÀI PV]`** sau **không tạo Issue thực thi** trên luồng công việc chính (chỉ lưu vết kiểm soát phòng chống *Scope Creep*):

- `WBS 2.5` (`REQ-05`): Giải tích nhiều biến nâng cao & PTVP cấp cao
- `WBS 2.6` (`REQ-06`): Hỗ trợ đầu vào hình ảnh công thức toán (OCR / Multimodal)
- `WBS 3.5` (`REQ-11`): Tích hợp bộ chứng minh định lý hình thức Lean 4
- `WBS 4.5` (`REQ-16`): Process Reward Model (PRM)
- `WBS 4.7` (`REQ-18`): Tiền huấn luyện LLM từ đầu (*Pre-training from scratch*)
- `WBS 6.3` (`REQ-24`): Đóng gói dịch vụ REST API (FastAPI + Docker)
- `WBS 6.4` (`REQ-25`): Nền tảng SaaS đa người dùng, phân quyền & thanh toán

---

## Phần 3. Nhật ký đồng bộ FINAL-01 — đợt 03 (28/12/2026)

- **Issue theo dõi:** [#26 — FINAL-01](https://github.com/nhuy3011/project-qldacnttt/issues/26); [GitHub Project #10](https://github.com/users/nhuy3011/projects/10).
- Kiểm tra 24/24 Issue thực thi (#1–#24): đầy đủ ánh xạ, assignee, milestone, Estimate, Start Date, Target Date, Priority; ánh xạ 21 lõi + 3 dự phòng. Không tạo Issue thực thi cho 7 gói ngoài phạm vi. CR-01 (#25) bị từ chối, không tính vào 24 gói.
- Bổ sung mô tả/Deliverable/Acceptance Criteria (checklist) cho #2–#24 từ từ điển WBS, giữ nguyên nội dung #1 và lịch sử nghiệm thu #1–#4. Khai báo `Depends on` cho 23 Issue có tiền nhiệm; bảng này là ánh xạ quan hệ chính, loại liên kết FS/SS/FF/SF và độ trễ phải đối chiếu PDM/CPM TASK 04, không suy diễn mọi liên kết là FS.
- Điền Priority cho 22 Issue còn thiếu, hiển thị Priority trong Table (Group by Milestone); chỉnh nhãn repository `high` → `priority:high` mà giữ liên kết Issue. Giá trị custom field `Higt` hiện hữu tương đương `High` (ưu tiên cao); chưa đổi tên toàn tài khoản vì cần PM xác nhận.
- Bổ sung Status `Backlog` và label `reserve` cho #8, #17, #22; chỉ kích hoạt sau Mốc 2 khi đáp ứng điều kiện Scope Statement và CR được duyệt. Estimate dự phòng 35h tách riêng khỏi 390h lõi (tổng danh mục 425h).
- Sửa #24 trên Project: Estimate 37,5h → 41h; Start Date 18/01/2027 → 15/01/2027; Target Date 22/02/2027 → 20/02/2027. Giữ PM chủ trì và bốn thành viên phối hợp.
- Trạng thái thực tế 28/12/2026: 4 Done (#1–#4), 17 Todo, 3 Backlog. #21 trên Project vẫn Todo, chưa có bình luận nhận việc thực hiện kỹ thuật; sửa dòng trạng thái trong bảng thay vì tự đánh dấu In Progress. Các gói đã qua Target Date nhưng còn Todo cần thành viên cập nhật tiến độ dựa trên minh chứng; không tự đóng.
- Xác minh 3 Views: Table theo Milestone; Kanban theo Status; Roadmap dùng Start Date/Target Date. Mốc NCKH 20/02/2027 không phải ngày bảo vệ BTL CSE392.
- Phần còn tiếp: kiểm tra PERT/RBS, dự toán, PDM/CPM, đường găng và gate nghiệm thu theo FINAL-01; chưa kết luận toàn bộ #26 hoàn tất.
