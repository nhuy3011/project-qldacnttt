# 03. Biểu Đồ Gantt, Đường Cơ Sở Lịch Biểu (Schedule Baseline) và Tối Ưu Tiến Độ

- **Thuộc nhiệm vụ:** `TASK 04 — Lập lịch biểu dự án, mạng công việc CPM và tối ưu tiến độ`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Người phụ trách:**
  - **Phần 1 & Phần 2 (Biểu đồ Gantt & Schedule Baseline):** Nguyễn Thị Hằng (`QA/Scope`)
  - **Phần 3 (Nén tiến độ — Fast Tracking & Crashing):** Nguyễn Thị Diệu (`ML/RL`) *(cập nhật bổ sung)*
- **Tài liệu đầu vào tham chiếu:**
  - `../../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` (Cây WBS 3 cấp & Milestone Gates)
  - `../../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md` (24 GitHub Issues `#1`–`#24`, `Start Date`, `Target Date`, `Depends on`)
  - `../../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md` (Ước lượng PERT `500.00 h` cơ sở + `75.00 h` dự phòng 15%)
  - `../../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md` (Lịch sau cân bằng tải 12 tuần)

---

## Phần 1. Biểu Đồ Gantt Tiến Độ Thực Hiện 12 Tuần (`2026-12-01` → `2027-02-20`)

Biểu đồ Gantt dưới đây trực quan hóa toàn bộ **21 gói công việc `[LÕI]`**, **4 cột mốc kiểm soát (Milestones)** và **3 gói `[DỰ PHÒNG]`** theo đúng ngày bắt đầu (`Start Date`) và ngày kết thúc (`Target Date`) đã đồng bộ trên GitHub Projects:

```mermaid
gantt
    title Lịch Biểu Dự Án NCKH Nhóm 10 (12 Tuần: 2026-12-01 đến 2027-02-20)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Mốc 0 - Khởi tạo
    WBS 1.1 Tổng quan & SMART (#1 - Vân)          :done, t01, 2026-12-01, 2026-12-02
    WBS 1.2 Tuyên bố phạm vi (#2 - Du)             :done, t02, 2026-12-01, 2026-12-03
    WBS 1.3 WBS 3 cấp & Từ điển (#3 - Diệu)        :done, t03, 2026-12-03, 2026-12-05
    WBS 1.4 RACI & Kiểm soát phạm vi (#4 - Hằng)   :done, t04, 2026-12-12, 2026-12-14
    Cổng Mốc 0 (Chốt Scope Baseline)               :milestone, m0, 2026-12-13, 0d

    section Mốc 1 - Dữ liệu D1 & SymPy D2
    WBS 2.1 Thu thập & lọc Giải tích (#5 - Vân)    :t05, 2026-12-14, 2026-12-22
    WBS 2.2 Chuẩn hóa LaTeX (#6 - Vân)             :t06, 2026-12-16, 2026-12-27
    WBS 2.3 Bộ sinh SymPy (#7 - Vân)               :t07, 2026-12-18, 2027-01-04
    WBS 3.1 LaTeX sang SymPy (#9 - Du)             :t09, 2026-12-14, 2026-12-21
    WBS 3.2 Symbolic Verifier (#10 - Du)           :crit, t10, 2026-12-18, 2026-12-28
    WBS 3.3 Giao diện Tool-use (#11 - Du)          :t11, 2026-12-19, 2026-12-26
    WBS 3.4 Sandbox & Timeout (#12 - Du)           :crit, t12, 2026-12-21, 2026-12-28
    WBS 4.1 Baseline LLM 3B-7B (#13 - Diệu)        :t13, 2026-12-20, 2026-12-28
    Cổng Mốc 1 (Đạt Unit Test & Data Split)       :milestone, m1, 2026-12-27, 0d

    section Mốc 2 - SFT, Reward & RLVR D3
    WBS 4.2 Cold-start SFT LoRA (#14 - Diệu)       :crit, t14, 2026-12-25, 2027-01-05
    WBS 4.3 Hàm phần thưởng (#15 - Diệu)           :crit, t15, 2026-12-28, 2027-01-07
    WBS 4.4 Huấn luyện RLVR GRPO (#16 - Diệu)      :crit, t16, 2027-01-05, 2027-01-25
    WBS 5.1 Pipeline đánh giá tự động (#18 - Hằng) :t18, 2027-01-08, 2027-01-25
    Cổng Mốc 2 (RLVR hội tụ > Baseline)            :milestone, m2, 2027-01-24, 0d

    section Mốc 3 - Đánh giá D4, Tái lập & Báo cáo
    WBS 6.1 Tái lập & Logging W&B (#21 - Ý)        :active, t21, 2026-12-14, 2027-02-15
    WBS 5.2 Ablation Study 5 cấu hình (#19 - Hằng) :crit, t19, 2027-01-19, 2027-02-08
    WBS 5.3 Phân tích lỗi & Case Study (#20 - Hằng):crit, t20, 2027-02-04, 2027-02-15
    WBS 7.1 Tài liệu kỹ thuật & README (#23 - Ý)   :t23, 2027-02-02, 2027-02-15
    Cổng Mốc 3 (Code Freeze Tuần 11)               :milestone, m3, 2027-02-14, 0d

    section Tuần 12 - Bảo vệ Đồ án
    WBS 7.2 Báo cáo tổng kết & Slide (#24 - Ý)     :crit, t24, 2027-01-15, 2027-02-21
    Bảo vệ trước Hội đồng & GVHD                   :milestone, m4, 2027-02-20, 0d

    section Khối Dự phòng (Chỉ chạy nếu duyệt tại Mốc 2)
    WBS 2.4 Test song ngữ Anh-Việt (#8 - Vân)      :t08, 2027-01-25, 2027-02-04
    WBS 4.6 Multi-turn Tool RL (#17 - Diệu)        :t17, 2027-01-25, 2027-02-07
    WBS 6.2 Web Demo Gradio (#22 - Hằng)           :t22, 2027-01-25, 2027-02-06
```

*(Ghi chú kỹ thuật: Trong cú pháp `gantt` của Mermaid, ngày kết thúc là mốc cận trên độc quyền — exclusive end date — nên các thanh hiển thị cộng `+1` ngày so với `Target Date` để thanh đồ họa bao phủ trọn vẹn ngày làm việc cuối cùng của từng gói.)*

---

## Phần 2. Đường Cơ Sở Lịch Biểu (Schedule Baseline v1.0)

### 2.1. Bảng Schedule Baseline cho 21 gói `[LÕI]` (Khung thời gian `2026-12-01` – `2027-02-20`)

| Mã WBS | Issue | Tên gói công việc | Người phụ trách (`R`) | Effort `E` (h) | Start Date | Target Date | Thời lượng (ngày lịch) | Milestone | Phụ thuộc (`Depends on`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **`1.1`** | `#1` | Lập Tổng quan, Mục tiêu SMART & Stakeholders | Ngô Thị Thanh Vân | `8.0` | `2026-12-01` | `2026-12-01` | 1 ngày | `Mốc 0 — Khởi tạo` | — |
| **`1.2`** | `#2` | Xây dựng Tuyên bố phạm vi (`In/Out-of-Scope`) | Lê Việt Du | `7.5` | `2026-12-01` | `2026-12-02` | 2 ngày | `Mốc 0 — Khởi tạo` | `#1` |
| **`1.3`** | `#3` | Phân rã WBS 3 cấp & Từ điển WBS | Nguyễn Thị Diệu | `8.0` | `2026-12-03` | `2026-12-04` | 2 ngày | `Mốc 0 — Khởi tạo` | `#2` |
| **`1.4`** | `#4` | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | Nguyễn Thị Hằng | `8.0` | `2026-12-12` | `2026-12-13` | 2 ngày | `Mốc 0 — Khởi tạo` | `#3` |
| **`2.1`** | `#5` | Thu thập & lọc dữ liệu Giải tích một biến | Ngô Thị Thanh Vân | `20.0` | `2026-12-14` | `2026-12-21` | 8 ngày | `Mốc 1 — Tuần 4` | `#2` |
| **`2.2`** | `#6` | Chuẩn hóa bài toán & đáp án LaTeX (`\boxed{...}`) | Ngô Thị Thanh Vân | `22.0` | `2026-12-16` | `2026-12-26` | 11 ngày | `Mốc 1 — Tuần 4` | `#5`, `#9` |
| **`2.3`** | `#7` | Xây dựng bộ sinh bài toán Giải tích bằng SymPy | Ngô Thị Thanh Vân | `23.0` | `2026-12-18` | `2027-01-03` | 17 ngày | `Mốc 1 — Tuần 4` *(+Tuần 5)* | `#5`, `#9` |
| **`3.1`** | `#9` | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ | Lê Việt Du | `17.5` | `2026-12-14` | `2026-12-20` | 7 ngày | `Mốc 1 — Tuần 4` | `#2` |
| **`3.2`** | `#10` | Bộ kiểm chứng tương đương ký hiệu (*Symbolic Verifier*) | Lê Việt Du | `20.0` | `2026-12-18` | `2026-12-27` | 10 ngày | `Mốc 1 — Tuần 4` | `#9` |
| **`3.3`** | `#11` | Giao diện gọi công cụ SymPy cho LLM (*Tool-use*) | Lê Việt Du | `16.0` | `2026-12-19` | `2026-12-25` | 7 ngày | `Mốc 1 — Tuần 4` | `#9` |
| **`3.4`** | `#12` | Cô lập Sandbox & giới hạn tài nguyên | Lê Việt Du | `19.0` | `2026-12-21` | `2026-12-27` | 7 ngày | `Mốc 1 — Tuần 4` | `#11` |
| **`4.1`** | `#13` | Thiết lập Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | Nguyễn Thị Diệu | `12.5` | `2026-12-20` | `2026-12-27` | 8 ngày | `Mốc 1 — Tuần 4` | `#2` |
| **`4.2`** | `#14` | Huấn luyện Cold-start SFT (`LoRA/QLoRA`) gọi tool | Nguyễn Thị Diệu | `18.0` | `2026-12-25` | `2027-01-04` | 11 ngày | `Mốc 2 — Tuần 8` | `#6`, `#11` |
| **`4.3`** | `#15` | Thiết kế hàm phần thưởng đa thành phần | Nguyễn Thị Diệu | `15.5` | `2026-12-28` | `2027-01-06` | 10 ngày | `Mốc 2 — Tuần 8` | `#10`, `#12` |
| **`4.4`** | `#16` | Triển khai huấn luyện RLVR (`GRPO/PPO`) với SymPy | Nguyễn Thị Diệu | `22.0` | `2027-01-05` | `2027-01-24` | 20 ngày | `Mốc 2 — Tuần 8` | `#14`, `#15` |
| **`5.1`** | `#18` | Pipeline đánh giá tự động đa chỉ số (`Pass@1`) | Nguyễn Thị Hằng | `17.0` | `2027-01-08` | `2027-01-24` | 17 ngày | `Mốc 2 — Tuần 8` | `#6`, `#10`, `#13` |
| **`6.1`** | `#21` | Đảm bảo tái lập & theo dõi thực nghiệm (`Config, Seed, Log`) | Nguyễn Thị Như Ý | `19.0` | `2026-12-14` | `2027-02-14` | 63 ngày | `Mốc 3 — Tuần 11` | `#1` |
| **`5.2`** | `#19` | Thực nghiệm Ablation Study (5 cấu hình đối chứng) | Nguyễn Thị Hằng | `30.0` | `2027-01-19` | `2027-02-07` | 20 ngày | `Mốc 3 — Tuần 11` | `#16`, `#18` |
| **`5.3`** | `#20` | Phân tích định tính lỗi & nghiên cứu tình huống | Nguyễn Thị Hằng | `24.0` | `2027-02-04` | `2027-02-14` | 11 ngày | `Mốc 3 — Tuần 11` | `#19` |
| **`7.1`** | `#23` | Soạn tài liệu kỹ thuật & hướng dẫn sử dụng (`README.md`) | Nguyễn Thị Như Ý | `22.0` | `2027-02-02` | `2027-02-14` | 13 ngày | `Mốc 3 — Tuần 11` | `#18`, `#21` |
| **`7.2`** | `#24` | Hoàn thiện báo cáo khoa học tổng kết & Slide bảo vệ | Nguyễn Thị Như Ý | `41.0` | `2027-01-15` | `2027-02-20` | 37 ngày | `Bảo vệ — Tuần 12` | `#19`, `#20`, `#23` |

### 2.2. Các mốc kiểm soát (Milestone Baseline) & Điều kiện qua cổng

| Mốc kiểm soát | Ngày chốt (Due Date) | Gói công việc hoàn tất tại mốc | Sản phẩm (`D1`–`D6`) | Điều kiện qua cổng (Gate Criteria) |
| :--- | :---: | :--- | :---: | :--- |
| **`Mốc 0 — Khởi tạo`** | `2026-12-13` | `1.1`, `1.2`, `1.3`, `1.4` | Scope Baseline v1.0 | Đủ 4 tệp phạm vi, WBS 31 gói, RACI & 24 Issues trên GitHub Projects. |
| **`Mốc 1 — Tuần 4`** | `2026-12-27` | `2.1`, `2.2`, `3.1`–`3.4`, `4.1` *(cùng `2.3` lõi)* | `D1`, `D2`, Baseline `D4` | Tập dữ liệu chia `train/val/test` không rò rỉ; Verifier (`#10`) & Sandbox (`#12`) vượt unit test. |
| **`Mốc 2 — Tuần 8`** | `2027-01-24` | `4.2`, `4.3`, `4.4`, `5.1` | `D3`, Eval Script `D4` | RLVR đơn lượt (`#16`) hội tụ vượt Baseline; quyết định kích hoạt hoặc giữ `Backlog` cho 3 gói dự phòng. |
| **`Mốc 3 — Code Freeze`** | `2027-02-14` | `5.2`, `5.3`, `6.1`, `7.1` | `D4`, `D5` (Code & Docs) | Đóng băng mã nguồn; hoàn tất 5 cấu hình Ablation Study (`Pass@1` tăng `+10–15%`) và phân tích lỗi. |
| **`Bảo vệ — Tuần 12`** | `2027-02-20` | `7.2` | `D5`, `D6` | Số liệu đồng nhất 100% giữa `D4`–`D6`; bảo vệ trước Hội đồng & GVHD Đỗ Oanh Cường. |

### 2.3. Lịch biểu có điều kiện cho 3 gói `[DỰ PHÒNG]` (Không nằm trong Schedule Baseline lõi)

| Mã WBS | Issue | Tên gói dự phòng | Người phụ trách | Effort `E` (h) | Start Date dự kiến | Target Date dự kiến | Trạng thái | Điều kiện kích hoạt |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`2.4`** | `#8` | Tập test song ngữ Anh–Việt ($\ge 200$ bài) | Ngô Thị Thanh Vân | `10.0` | `2027-01-25` | `2027-02-03` | `Backlog` | Duyệt CR Mức 2 tại `Mốc 2` nếu dư quỹ giờ GĐ3. |
| **`4.6`** | `#17` | RL đa lượt tương tác công cụ (*Multi-turn Tool RL*) | Nguyễn Thị Diệu | `13.0` | `2027-01-25` | `2027-02-06` | `Backlog` | Ưu tiên số 1 nếu `#16` còn lỗi cú pháp lượt đầu. |
| **`6.2`** | `#22` | Giao diện Web Demo tương tác (Gradio / Streamlit) | Nguyễn Thị Hằng | `12.0` | `2027-01-25` | `2027-02-05` | `Backlog` | Chỉ làm nếu không kích hoạt đồng thời `#8` và `#17`. |

### 2.4. Nguyên tắc kiểm soát Schedule Baseline

1. **Ngưỡng cảnh báo sai lệch tiến độ:** Theo dõi hàng tuần qua `Roadmap View` trên GitHub Projects; nếu bất kỳ gói nằm trên đường găng (`3.2`, `3.4`, `4.2`, `4.3`, `4.4`, `5.2`, `5.3`, `7.2`) bị trễ $\ge 2$ ngày so với `Target Date`, phải báo cáo ngay cho PM Nguyễn Thị Như Ý để kích hoạt phương án nén tiến độ ở Phần 3.
2. **Bảo vệ mốc Code Freeze (`2027-02-14`):** Mọi thay đổi mã nguồn sau `2027-02-14` bị khóa để giữ nguyên tính đồng nhất số liệu giữa `D4`, `D5` và `D6`.
3. **Thay đổi Baseline:** Mọi điều chỉnh `Target Date` làm dịch chuyển Mốc 1–3 phải đi qua phiếu **Change Request** theo quy trình tại `04_raci_va_kiem_soat_pham_vi.md`.

---

## Phần 3. Tối Ưu Tiến Độ — Nén Tiến Độ (Fast Tracking & Crashing)

*(Phần này do **Nguyễn Thị Diệu** phụ trách thực hiện theo phân công Task 04 của nhóm.)*

- [ ] Phân tích **Fast Tracking** (song song hóa các cặp gói công việc trên đường găng và mức rủi ro *rework*).
- [ ] Phân tích **Crashing** (bổ sung giờ/tài nguyên GPU hoặc điều chuyển nhân lực để rút ngắn thời lượng gói găng và đánh giá chi phí tăng thêm).
- [ ] Tổng hợp phương án rút ngắn tiến độ tối ưu giữ nguyên mốc **Code Freeze (`2027-02-14`)** và **Bảo vệ (`2027-02-20`)**.
