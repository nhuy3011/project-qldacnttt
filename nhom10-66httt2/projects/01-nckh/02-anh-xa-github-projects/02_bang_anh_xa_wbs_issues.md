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

| Mã WBS | Tên gói công việc | Mã & Link Issue (`#id`) | Milestone | Người thực hiện (`R` — GitHub Username) | Estimate (`h`) | Start Date | Target Date | Phụ thuộc (`Depends on`) | Trạng thái |
| :---: | :--- | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **1.1** | Lập Tổng quan, Mục tiêu SMART & Stakeholders | [`#1`](https://github.com/nhuy3011/project-qldacnttt/issues/1) | `[Cập nhật Milestone]` | `Thanhvan1109206` *(Ngô Thị Thanh Vân)* | `8.0` | `[YYYY-MM-DD]` | `2026-12-01` | — | `[Cập nhật]` |
| **1.2** | Xây dựng Tuyên bố phạm vi (`In/Out-of-Scope`) | [`#2`](https://github.com/nhuy3011/project-qldacnttt/issues/2) | `[Cập nhật Milestone]` | `levietdu2006-bit` *(Lê Việt Du)* | `7.5` | `[YYYY-MM-DD]` | `2026-12-02` | `Depends on #1` | `[Cập nhật]` |
| **1.3** | Phân rã WBS 3 cấp & Từ điển WBS | [`#3`](https://github.com/nhuy3011/project-qldacnttt/issues/3) | `[Cập nhật Milestone]` | `dieung100206` *(Nguyễn Thị Diệu)* | `8.0` | `[YYYY-MM-DD]` | `2026-12-04` | `Depends on #2` | `[Cập nhật]` |
| **1.4** | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | [`#4`](https://github.com/nhuy3011/project-qldacnttt/issues/4) | `Mốc 0 — Khởi tạo` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `8.0` | `2026-12-05` | `2026-12-08` | `Depends on #3` | `Done` |
| **2.1** | Thu thập & lọc dữ liệu Giải tích một biến (`train`/`val`/`test`) | `[#id — Vân điền]` | `Mốc 1 — Tuần 4` | `[Thanhvan1109206]` | `14.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #2` | `[Todo]` |
| **2.2** | Chuẩn hóa bài toán & đáp án LaTeX (`\boxed{...}`) | `[#id — Vân điền]` | `Mốc 1 — Tuần 4` | `[Thanhvan1109206]` | `16.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #2.1, #3.1` | `[Todo]` |
| **2.3** | Xây dựng bộ sinh bài toán Giải tích bằng SymPy | `[#id — Vân điền]` | `Mốc 1 — Tuần 4` | `[Thanhvan1109206]` | `16.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #2.1, #3.1` | `[Todo]` |
| **2.4** | Biên soạn & hiệu đính tập test song ngữ Anh–Việt `[DỰ PHÒNG]` | `[#id — Vân điền]` | `Mốc 3 — Tuần 11` | `[Thanhvan1109206]` | `8.0` *(Dự phòng)* | `[Tuần 9]` | `[Tuần 10]` | `Depends on #2.2` | `Backlog` |
| **3.1** | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ | `[#id — Du điền]` | `Mốc 1 — Tuần 4` | `[levietdu2006-bit]` | `12.5` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #2` | `[Todo]` |
| **3.2** | Bộ kiểm chứng tương đương ký hiệu (*Symbolic Verifier*) | `[#id — Du điền]` | `Mốc 1 — Tuần 4` | `[levietdu2006-bit]` | `14.5` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #3.1` | `[Todo]` |
| **3.3** | Giao diện gọi công cụ SymPy cho LLM (*Tool-use*) | `[#id — Du điền]` | `Mốc 1 — Tuần 4` | `[levietdu2006-bit]` | `12.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #3.1` | `[Todo]` |
| **3.4** | Cô lập Sandbox & giới hạn tài nguyên | `[#id — Du điền]` | `Mốc 1 — Tuần 4` | `[levietdu2006-bit]` | `14.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #3.3` | `[Todo]` |
| **4.1** | Thiết lập Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | `[#id — Diệu điền]` | `Mốc 1 — Tuần 4` | `[dieung100206]` | `9.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #2` | `[Todo]` |
| **4.2** | Huấn luyện Cold-start SFT (`LoRA/QLoRA`) định dạng gọi tool | `[#id — Diệu điền]` | `Mốc 2 — Tuần 8` | `[dieung100206]` | `13.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #2.2, #3.3` | `[Todo]` |
| **4.3** | Thiết kế hàm phần thưởng đa thành phần (*Outcome + Format/Tool*) | `[#id — Diệu điền]` | `Mốc 2 — Tuần 8` | `[dieung100206]` | `11.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #3.2, #3.4` | `[Todo]` |
| **4.4** | Triển khai huấn luyện RLVR (`GRPO/PPO`) với SymPy Verifier | `[#id — Diệu điền]` | `Mốc 2 — Tuần 8` | `[dieung100206]` | `15.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #4.2, #4.3` | `[Todo]` |
| **4.6** | Học tăng cường đa lượt tương tác công cụ `[DỰ PHÒNG]` | `[#id — Diệu điền]` | `Mốc 3 — Tuần 11` | `[dieung100206]` | `10.0` *(Dự phòng)* | `[Tuần 9]` | `[Tuần 10]` | `Depends on #4.4` | `Backlog` |
| **5.1** | Pipeline đánh giá tự động đa chỉ số (`Pass@1`, `Tool Error`) | `[#id — Hằng điền]` | `Mốc 2 — Tuần 8` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `12.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #2.2, #3.2, #4.1` | `Todo` |
| **5.2** | Thực nghiệm Ablation Study (5 cấu hình đối chứng) | `[#id — Hằng điền]` | `Mốc 3 — Tuần 11` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `20.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #4.4, #5.1` | `Todo` |
| **5.3** | Phân tích định tính lỗi & nghiên cứu tình huống | `[#id — Hằng điền]` | `Mốc 3 — Tuần 11` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `16.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #5.2` | `Todo` |
| **6.1** | Đảm bảo tái lập & theo dõi thực nghiệm (`Config, Seed, Log`) | `[#id — Ý điền]` | `Mốc 3 — Tuần 11` | `[nhuy3011]` *(Nguyễn Thị Như Ý)* | `14.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #1` | `[In Progress]` |
| **6.2** | Giao diện Web Demo tương tác (Gradio / Streamlit) `[DỰ PHÒNG]` | `[#id — Hằng điền]` | `Mốc 3 — Tuần 11` | `nguyennhang416` *(Nguyễn Thị Hằng)* | `9.0` *(Dự phòng)* | `[Tuần 9]` | `[Tuần 10]` | `Depends on #4.4` | `Backlog` |
| **7.1** | Soạn tài liệu kỹ thuật & hướng dẫn sử dụng mã nguồn (`README.md`) | `[#id — Ý điền]` | `Mốc 3 — Tuần 11` | `[nhuy3011]` *(Nguyễn Thị Như Ý)* | `16.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #5.1, #6.1` | `[Todo]` |
| **7.2** | Hoàn thiện báo cáo khoa học tổng kết & Slide bảo vệ | `[#id — Ý điền]` | `Bảo vệ — Tuần 12` | `[nhuy3011]` *(Nguyễn Thị Như Ý)* | `30.0` | `[YYYY-MM-DD]` | `[YYYY-MM-DD]` | `Depends on #5.2, #5.3, #7.1` | `[Todo]` |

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

## Phần 3. Nhật Ký Cập Nhật Trạng Thái Ánh Xạ

| Ngày cập nhật | Mã WBS / Issue | Nội dung thay đổi | Người cập nhật |
| :---: | :---: | :--- | :--- |
| `2026-12-12` | `WBS 1.4` ([`#4`](https://github.com/nhuy3011/project-qldacnttt/issues/4)) | Chuyển trạng thái từ `In Review` sang `Done` sau khi nghiệm thu tài liệu `04_raci_va_kiem_soat_pham_vi.md`. | `nguyennhang416` |