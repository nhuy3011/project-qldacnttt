# 01. Phân Tích và Liệt Kê Các Hạng Mục, Nhiệm Vụ Chính Của Dự Án NCKH

- **Thuộc nhiệm vụ:** `TH2 — Ánh xạ phạm vi dự án NCKH vào GitHub Projects để quản lý công việc nhóm` (Hoàn thành **Mục 01** trong Checklist)
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Thời gian thực hiện dự kiến:** 12 tuần (`Mốc 0` → `Mốc 1` → `Mốc 2` → `Mốc 3 / Code Freeze` → `Bảo vệ Tuần 12`)
- **Hạ tầng tính toán mục tiêu:** 1–2 GPU nghiên cứu (VRAM 24GB–80GB)
- **Tài liệu cơ sở tham chiếu (`01-pham-vi-du-an`):**
  - `../01-pham-vi-du-an/01_tong_quan_va_muc_tieu.md` (Tổng quan, Mục tiêu SMART `OBJ-01`–`OBJ-04`, Stakeholders & Milestones)
  - `../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md` (Ranh giới In-Scope / Out-of-Scope, Deliverables `D1`–`D6`, Tiêu chí nghiệm thu)
  - `../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` (Cấu trúc WBS 3 cấp, Từ điển WBS, Phụ thuộc & Milestone Gate)
  - `../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI `REQ-01`–`REQ-27`, Kiểm soát phạm vi & Change Control)

---

## Phần 1. Phân Tích Cấu Trúc Hạng Mục & Nhiệm Vụ Từ Phạm Vi Dự Án

### 1.1. Mục tiêu phân tích

Để chuẩn bị dữ liệu đầu vào chính xác cho việc quản lý tiến độ và phân công trên GitHub Projects, toàn bộ phạm vi dự án NCKH trong thư mục `01-pham-vi-du-an` được phân tích và chuyển hóa thành danh sách **Hạng mục (Work Package Groups / Epics)** và **Nhiệm vụ cụ thể (Work Packages / Tasks)** đảm bảo 4 nguyên tắc:

1. **Bao phủ 100% Đường cơ sở phạm vi (Scope Baseline v1.0):** Ánh xạ đầy đủ 4 mục tiêu `OBJ-01`–`OBJ-04`, 6 sản phẩm bàn giao `D1`–`D6` và toàn bộ 31 gói công việc cấp 3 trong WBS (`1.1`–`1.4` và `REQ-01`–`REQ-27`).
2. **Phân tách rõ trạng thái thực thi để chống *Scope Creep*:**
   - **21 gói `[LÕI]` (In-Scope):** Nhiệm vụ bắt buộc đưa vào kế hoạch triển khai, có người chịu trách nhiệm (`A`), người thực hiện (`R`) và thời hạn hoàn thành rõ ràng.
   - **3 gói `[DỰ PHÒNG]` (Dự phòng / Mở rộng):** `2.4` (`REQ-04`), `4.6` (`REQ-17`), `6.2` (`REQ-23`) — đưa vào nhóm nhiệm vụ chờ kích hoạt sau **Mốc 2 (Tuần 8)** khi các hạng mục lõi đã ổn định.
   - **7 gói `[NGOÀI PV]` (Out-of-Scope):** `2.5` (`REQ-05`), `2.6` (`REQ-06`), `3.5` (`REQ-11`), `4.5` (`REQ-16`), `4.7` (`REQ-18`), `6.3` (`REQ-24`), `6.4` (`REQ-25`) — **không** lập thành nhiệm vụ thực thi trên luồng công việc chính, chỉ lưu trong danh sách loại trừ để giám sát ranh giới phạm vi.
3. **Rõ trách nhiệm theo Ma trận RACI:** Mỗi nhiệm vụ gắn duy nhất **01 người chịu trách nhiệm phê duyệt/nghiệm thu (`A`)**, ít nhất **01 người thực hiện (`R`)**, cùng các vai trò tham vấn (`C`) tương ứng với 5 thành viên nhóm `nhom10-66httt2`.
4. **Rõ thời hạn và quan hệ phụ thuộc:** Mọi nhiệm vụ đều gắn khung thời gian theo lộ trình **12 tuần**, liên kết trực tiếp với **4 mốc kiểm soát (`Mốc 0`, `Mốc 1`, `Mốc 2`, `Mốc 3`)** và lịch bảo vệ **Tuần 12**.

### 1.2. Tổng hợp 7 hạng mục chính & luồng phụ thuộc thực thi

Dựa trên `03_wbs_phan_ra_cong_viec.md`, dự án NCKH gồm **7 hạng mục chính** (WBS cấp 2):

| Mã HM | Tên Hạng mục chính | Nhóm Gate | Số gói Lõi | Số gói Dự phòng | Số gói Ngoài PV | Sản phẩm (`D1`–`D6`) | Khung thời gian | Mốc kiểm soát |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **HM-01** | Khởi tạo & Quản trị phạm vi (`WBS 1`) | — | 4 | 0 | 0 | Scope Baseline v1.0 | Tuần 1–2 | **Mốc 0** (Tuần 2) |
| **HM-02** | Dữ liệu Giải tích (`WBS 2`) | **Nhóm A** | 3 | 1 | 2 | `D1` | Tuần 2–4 *(2.4: Tuần 9–10)* | **Mốc 1** (Cuối Tuần 4) |
| **HM-03** | Cầu nối Tính toán ký hiệu & Sandbox (`WBS 3`) | **Nhóm B** | 4 | 0 | 1 | `D2` | Tuần 2–4 | **Mốc 1** (Cuối Tuần 4) |
| **HM-04** | Mô hình nền, Reward & Huấn luyện RLVR (`WBS 4`) | **Nhóm C** | 4 | 1 | 2 | `D3`, `D4` | Tuần 3–8 *(4.6: Tuần 9–10)* | **Mốc 2** (Cuối Tuần 8) |
| **HM-05** | Đánh giá thực nghiệm & Phân tích lỗi (`WBS 5`) | **Nhóm D** | 3 | 0 | 0 | `D4` | Tuần 6–11 | **Mốc 3** (Cuối Tuần 11) |
| **HM-06** | Tái lập, Theo dõi thực nghiệm & Demo (`WBS 6`) | **Nhóm E** | 1 | 1 | 2 | `D5` | Tuần 1–11 *(6.2: Tuần 9–10)* | **Mốc 3** (Cuối Tuần 11) |
| **HM-07** | Tài liệu, Báo cáo & Slide bảo vệ (`WBS 7`) | **Nhóm F** | 2 | 0 | 0 | `D5`, `D6` | Tuần 9–12 | **Mốc 3** (Tuần 11) → **Bảo vệ Tuần 12** |
| **Tổng** | **7 Hạng mục cấp 2** | — | **21** | **3** | **7** | **`D1`–`D6`** | **12 tuần** | **31 gói cấp 3** |

```mermaid
flowchart LR
    M0["HM-01: Khởi tạo & Phạm vi<br/>(Tuần 1–2 | Mốc 0)"] --> A["HM-02 (Nhóm A): Dữ liệu D1<br/>(Tuần 2–4)"]
    M0 --> B["HM-03 (Nhóm B): SymPy & Sandbox D2<br/>(Tuần 2–4)"]
    A --> G1{"Mốc 1 (Cuối Tuần 4)<br/>Đạt Unit Test & Data Split"}
    B --> G1
    G1 --> C["HM-04 (Nhóm C): Baseline, SFT, Reward & RLVR D3<br/>(Tuần 3–8)"]
    C --> G2{"Mốc 2 (Cuối Tuần 8)<br/>RLVR hội tụ > Baseline"}
    G2 --> D["HM-05 (Nhóm D): Eval & Ablation D4<br/>(Tuần 6–11)"]
    G2 -. "Kích hoạt nếu đạt Mốc 2" .-> OPT["Gói Dự phòng: 2.4, 4.6, 6.2<br/>(Tuần 9–10)"]
    M0 --> E["HM-06 (Nhóm E): Tái lập & Logging D5<br/>(Tuần 1–11 xuyên suốt)"]
    D --> F["HM-07 (Nhóm F): Tài liệu, Báo cáo & Slide D5–D6<br/>(Tuần 9–12 | Code Freeze Tuần 11)"]
    E --> F
```

### 1.3. Phân tích nhân sự & vai trò phụ trách chính

| Mã TV | Họ và tên | Mã SV | Vai trò theo hồ sơ nhóm (`danhsachnhom.md`) | Vai trò kỹ thuật NCKH (`04_raci`) | Nhóm nhiệm vụ giữ quyền chịu trách nhiệm chính (`A`) |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **Ý** | **Nguyễn Thị Như Ý** | `2451160856` | Nhóm trưởng (PM) | Quản lý dự án & Kiểm soát phạm vi | Toàn bộ `HM-01` (`1.1`–`1.4`), `6.1` (Tái lập & log), `7.1`–`7.2` (Tài liệu, Báo cáo & Slide) |
| **Vân** | **Ngô Thị Thanh Vân** | `2451160849` | Business Analyst (BA) | Kỹ sư Dữ liệu Giải tích | Toàn bộ gói thực thi của `HM-02` (`2.1`–`2.4`) — Sản phẩm `D1` |
| **Du** | **Lê Việt Du** | `2451160759` | Tester (TEST/QA) | Kỹ sư Tính toán ký hiệu & Sandbox | Toàn bộ gói thực thi của `HM-03` (`3.1`–`3.4`) — Sản phẩm `D2` |
| **Diệu** | **Nguyễn Thị Diệu** | `2451160756` | Developer (DEV) | Kỹ sư Huấn luyện LLM & RLVR | Toàn bộ gói thực thi của `HM-04` (`4.1`–`4.4`, `4.6`) — Sản phẩm `D3` |
| **Hằng** | **Nguyễn Thị Hằng** | `2451160772` | UI/UX Designer | Kiểm thử, Đánh giá & Kiểm soát phạm vi | Toàn bộ `HM-05` (`5.1`–`5.3`) — Sản phẩm `D4`, và `6.2` (Web Demo dự phòng) |
| **GVHD** | **Đỗ Oanh Cường** | — | Giảng viên hướng dẫn | Cố vấn khoa học *(Ngoài nhóm)* | Tham vấn (`C`) các mốc lớn, Change Request Mức 3, Reward/Ablation & Báo cáo cuối kỳ |

---

## Phần 2. Liệt Kê Chi Tiết Các Hạng Mục Và Nhiệm Vụ Chính Của Dự Án

### Hạng mục 1 (`HM-01` / WBS `1`): Khởi Tạo & Quản Trị Phạm Vi

- **Mục tiêu liên quan:** Nền tảng quản trị dự án cho `OBJ-01`–`OBJ-04`
- **Khung thời gian:** Tuần 1–2 | **Mốc kiểm soát:** **Mốc 0** (Chốt Scope Baseline v1.0, `CR-000`)
- **Người chịu trách nhiệm tổng thể hạng mục:** Nguyễn Thị Như Ý (`PM`)

| Mã NV | Mã WBS / REQ | Tên nhiệm vụ | Trạng thái | Đầu việc chi tiết & Tiêu chí hoàn thành (DoD) | Người chịu trách nhiệm (`A`) | Người thực hiện / Phối hợp (`R` / `C`) | Thời hạn hoàn thành | Phụ thuộc |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **`T-01`** | `1.1` / — | Lập Tổng quan dự án, Mục tiêu SMART & Danh sách Stakeholders | `[LÕI]` | - Phân tích bài toán ảo giác tính toán & sai số tích lũy của LLM.<br>- Xây dựng mục tiêu tổng quát và `OBJ-01`–`OBJ-04` theo chuẩn SMART.<br>- Lập danh sách Stakeholders & Power/Interest Grid.<br>- **Đầu ra:** `01_tong_quan_va_muc_tieu.md`. | Nguyễn Thị Như Ý | **R:** Ý, Hằng<br>**C:** Vân, Du, Diệu | Cuối Tuần 2 *(Mốc 0)* | — |
| **`T-02`** | `1.2` / — | Xây dựng Tuyên bố phạm vi (Scope Statement) | `[LÕI]` | - Phân định ranh giới In-Scope (4 chủ đề Giải tích một biến, LLM 3B–7B, SymPy, RLVR) và Out-of-Scope.<br>- Xác định danh mục bàn giao `D1`–`D6`, tiêu chí nghiệm thu, giả định và ràng buộc (12 tuần, 1–2 GPU).<br>- **Đầu ra:** `02_tuyen_bo_pham_vi.md`. | Nguyễn Thị Như Ý | **R:** Vân<br>**C:** Du, Diệu, Hằng, GVHD | Cuối Tuần 2 *(Mốc 0)* | `T-01` |
| **`T-03`** | `1.3` / — | Phân rã WBS 3 cấp & Từ điển WBS | `[LÕI]` | - Xây dựng sơ đồ WBS 3 cấp (7 hạng mục, 31 gói công việc).<br>- Viết Từ điển WBS, gắn mã `REQ-01`–`REQ-27`, gán mốc thời gian và sơ đồ phụ thuộc.<br>- **Đầu ra:** `03_wbs_phan_ra_cong_viec.md`. | Nguyễn Thị Như Ý | **R:** Du, Diệu<br>**C:** Vân, Hằng | Cuối Tuần 2 *(Mốc 0)* | `T-02` |
| **`T-04`** | `1.4` / — | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | `[LÕI]` | - Ánh xạ trách nhiệm R/A/C/I cho toàn bộ `REQ-01`–`REQ-27`.<br>- Thiết lập quy trình Change Control 6 bước, phân cấp CCB 3 mức, biểu mẫu CR và ghi `CR-000`.<br>- **Đầu ra:** `04_raci_va_kiem_soat_pham_vi.md`. | Nguyễn Thị Như Ý | **R:** Hằng<br>**C:** Vân, Du, Diệu | Cuối Tuần 2 *(Mốc 0)* | `T-03` |

---

### Hạng mục 2 (`HM-02` / WBS `2` — Nhóm A): Dữ Liệu Giải Tích (`D1`)

- **Mục tiêu liên quan:** `OBJ-01` | **Sản phẩm bàn giao:** `D1 — Bộ dữ liệu Giải tích chuẩn hóa`
- **Khung thời gian:** Tuần 2–4 *(gói dự phòng `2.4`: Tuần 9–10)* | **Mốc kiểm soát:** **Mốc 1** (Cuối Tuần 4)
- **Người chịu trách nhiệm tổng thể hạng mục:** Ngô Thị Thanh Vân (`Data`)

| Mã NV | Mã WBS / REQ | Tên nhiệm vụ | Trạng thái | Đầu việc chi tiết & Tiêu chí hoàn thành (DoD) | Người chịu trách nhiệm (`A`) | Người thực hiện / Phối hợp (`R` / `C`) | Thời hạn hoàn thành | Phụ thuộc |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **`T-05`** | `2.1` / `REQ-01` | Thu thập & lọc dữ liệu Giải tích một biến (`train`/`val`/`test`) | `[LÕI]` | - Thu thập dữ liệu công khai thuộc 4 nhóm chủ đề (Giới hạn & liên tục, Đạo hàm & vi phân, Tích phân, Chuỗi số & PTVP cấp 1).<br>- Lọc trùng, loại mẫu lỗi/thiếu đáp án.<br>- Chia tách `train`/`val`/`test` và kiểm tra không rò rỉ dữ liệu (*data leakage*).<br>- **Đầu ra:** Tập dữ liệu **2.000–5.000+ mẫu**. | Ngô Thị Thanh Vân | **R:** Vân<br>**C:** Du, Diệu, Hằng | Cuối Tuần 3 | `T-02` |
| **`T-06`** | `2.2` / `REQ-02` | Chuẩn hóa định dạng bài toán & đáp án LaTeX (`\boxed{...}`) | `[LÕI]` | - Viết script chuẩn hóa đề bài và đáp án cuối về chuẩn LaTeX đặt trong `\boxed{...}`.<br>- Kiểm thử khả năng parse qua cầu nối SymPy.<br>- **DoD:** Tỷ lệ parse LaTeX đạt **> 95%** trên toàn tập và **100% hợp lệ** trên tập `test`. | Ngô Thị Thanh Vân | **R:** Vân, Du, Hằng<br>**C:** Diệu | Cuối Tuần 4 *(Mốc 1)* | `T-05`, `T-09` |
| **`T-07`** | `2.3` / `REQ-03` | Xây dựng bộ sinh bài toán Giải tích tự động bằng SymPy | `[LÕI]` | - Thiết kế template sinh tự động bài toán Giải tích (đạo hàm, tích phân, giới hạn, chuỗi/PTVP đơn giản) kèm đáp án chuẩn do SymPy tính.<br>- Kiểm tra loại trùng tuyệt đối với tập `test`.<br>- **DoD:** Generator tạo **$\ge 3.000$ mẫu** sạch, không trùng tập `test`. | Ngô Thị Thanh Vân | **R:** Vân, Du<br>**C:** Diệu, Hằng | Cuối Tuần 4 *(Mốc 1)* | `T-05`, `T-09` |
| **`T-08`** | `2.4` / `REQ-04` | Biên soạn & hiệu đính tập kiểm thử song ngữ Anh–Việt | `[DỰ PHÒNG]` | - Chỉ kích hoạt sau **Mốc 2** nếu RLVR lõi ổn định.<br>- Dịch và hiệu đính thủ công các bài toán kiểm thử sang tiếng Việt, giữ nguyên chuẩn đáp án LaTeX.<br>- **DoD:** Tập test song ngữ **$\ge 200$ bài** đã hiệu đính. | Ngô Thị Thanh Vân | **R:** Vân, Hằng<br>**C:** Ý, GVHD | Tuần 9–10 *(nếu kích hoạt)* | `T-06`, Mốc 2 |

---

### Hạng mục 3 (`HM-03` / WBS `3` — Nhóm B): Cầu Nối Tính Toán Ký Hiệu & Sandbox (`D2`)

- **Mục tiêu liên quan:** `OBJ-02` | **Sản phẩm bàn giao:** `D2 — Cầu nối Tính toán ký hiệu & Sandbox SymPy`
- **Khung thời gian:** Tuần 2–4 | **Mốc kiểm soát:** **Mốc 1** (Cuối Tuần 4)
- **Người chịu trách nhiệm tổng thể hạng mục:** Lê Việt Du (`SymPy`)

| Mã NV | Mã WBS / REQ | Tên nhiệm vụ | Trạng thái | Đầu việc chi tiết & Tiêu chí hoàn thành (DoD) | Người chịu trách nhiệm (`A`) | Người thực hiện / Phối hợp (`R` / `C`) | Thời hạn hoàn thành | Phụ thuộc |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **`T-09`** | `3.1` / `REQ-07` | Xây dựng module chuyển đổi LaTeX → biểu thức SymPy | `[LÕI]` | - Tích hợp `latex2sympy2` / `math-verify`.<br>- Xử lý các biến thể cú pháp LaTeX thường gặp trong Giải tích (phân số, căn, lượng giác, logarit, hằng số tích phân, vô cùng).<br>- Viết bộ unit test cho parser.<br>- **Đầu ra:** Module parser + bộ unit test đạt chuẩn. | Lê Việt Du | **R:** Du, Hằng<br>**C:** Vân, Diệu | Cuối Tuần 3 | `T-02` |
| **`T-10`** | `3.2` / `REQ-08` | Xây dựng bộ kiểm chứng tương đương ký hiệu (*Symbolic Verifier*) | `[LÕI]` | - Chuẩn hóa và rút gọn biểu thức SymPy.<br>- Kiểm tra tương đương đại số/giải tích (ví dụ `\frac{1}{2}x` $\equiv$ `\frac{x}{2}`) kết hợp kiểm tra số học tại điểm thử.<br>- Giảm thiểu *false negative* khi chấm thưởng RL.<br>- **DoD:** Vượt qua toàn bộ bộ test tương đương ký hiệu & số học. | Lê Việt Du | **R:** Du, Hằng<br>**C:** Ý, Vân, Diệu | Cuối Tuần 4 *(Mốc 1)* | `T-09` |
| **`T-11`** | `3.3` / `REQ-09` | Thiết kế giao diện gọi công cụ SymPy cho LLM (*Tool-use*) | `[LÕI]` | - Quy định chuẩn định dạng lời gọi công cụ (`<sympy>` hoặc JSON tool call).<br>- Xây dựng parser trích xuất lời gọi từ sinh văn bản của LLM, chuyển tới bộ thực thi và trả kết quả về ngữ cảnh mô hình.<br>- **Đầu ra:** Đặc tả chuẩn Tool-use & parser gọi hàm. | Lê Việt Du | **R:** Du, Diệu<br>**C:** Hằng | Cuối Tuần 4 *(Mốc 1)* | `T-09` |
| **`T-12`** | `3.4` / `REQ-10` | Triển khai cơ chế cô lập Sandbox & giới hạn tài nguyên | `[LÕI]` | - Cô lập thực thi mã Python/SymPy sinh ra trong tiến trình riêng.<br>- Áp dụng **timeout 2–5 giây**, giới hạn bộ nhớ, chặn truy cập hệ điều hành/mạng/file.<br>- Bắt lỗi cú pháp và vòng lặp vô hạn để không treo pipeline RL.<br>- **DoD:** Vượt unit test an toàn & timeout. | Lê Việt Du | **R:** Du, Hằng<br>**C:** Ý, Diệu | Cuối Tuần 4 *(Mốc 1)* | `T-11` |

---

### Hạng mục 4 (`HM-04` / WBS `4` — Nhóm C): Mô Hình Nền, Reward & Huấn Luyện RLVR (`D3`, `D4`)

- **Mục tiêu liên quan:** `OBJ-03` | **Sản phẩm bàn giao:** `D3 — Pipeline huấn luyện RLVR & Mô hình sau tinh chỉnh` *(cùng dữ liệu Baseline cho `D4`)*
- **Khung thời gian:** Tuần 3–8 *(gói dự phòng `4.6`: Tuần 9–10)* | **Mốc kiểm soát:** **Mốc 2** (Cuối Tuần 8)
- **Người chịu trách nhiệm tổng thể hạng mục:** Nguyễn Thị Diệu (`ML/RL`)

| Mã NV | Mã WBS / REQ | Tên nhiệm vụ | Trạng thái | Đầu việc chi tiết & Tiêu chí hoàn thành (DoD) | Người chịu trách nhiệm (`A`) | Người thực hiện / Phối hợp (`R` / `C`) | Thời hạn hoàn thành | Phụ thuộc |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **`T-13`** | `4.1` / `REQ-12` | Thiết lập Baseline LLM (3B–7B) & đánh giá Zero-shot/CoT | `[LÕI]` | - Lựa chọn mô hình nền mã nguồn mở 3B–7B (vd: `Qwen2.5-Math` / `Llama-3`).<br>- Thiết lập cấu hình inference phù hợp 1–2 GPU (24GB–80GB).<br>- Chạy đánh giá Zero-shot / Chain-of-Thought trên tập test làm điểm chuẩn đối chiếu.<br>- **Đầu ra:** Cấu hình inference & bảng điểm Baseline. | Nguyễn Thị Diệu | **R:** Diệu, Hằng<br>**I:** Ý, Vân, Du, GVHD | Cuối Tuần 4 | `T-02` |
| **`T-14`** | `4.2` / `REQ-13` | Huấn luyện Cold-start SFT (LoRA/QLoRA) định dạng gọi công cụ | `[LÕI]` | - Chuẩn bị dữ liệu mẫu có bước lập luận kèm lời gọi tool đúng chuẩn `3.3`.<br>- Thực hiện tinh chỉnh có giám sát (SFT) bằng LoRA/QLoRA làm bước khởi tạo trước RL.<br>- **DoD:** Checkpoint SFT đạt tỷ lệ tuân thủ định dạng gọi công cụ **> 90%**. | Nguyễn Thị Diệu | **R:** Diệu<br>**C:** Vân, Du, Hằng | Cuối Tuần 5 | `T-06`, `T-11` |
| **`T-15`** | `4.3` / `REQ-14` | Thiết kế hàm phần thưởng đa thành phần (*Outcome + Format/Tool*) | `[LÕI]` | - Kết hợp phần thưởng kết quả cuối (*Outcome Reward* từ `3.2` Verifier) và phần thưởng định dạng/gọi công cụ (*Format/Tool Reward*).<br>- Kiểm tra chống *reward hacking* (vd: gọi tool giả, ép định dạng sai).<br>- **DoD:** Module Reward Function chạy ổn định theo batch. | Nguyễn Thị Diệu | **R:** Diệu, Du<br>**C:** Ý, Hằng, GVHD | Cuối Tuần 5 | `T-10`, `T-12` |
| **`T-16`** | `4.4` / `REQ-15` | Triển khai quy trình huấn luyện RLVR (GRPO/PPO) với SymPy Verifier | `[LÕI]` | - Tích hợp pipeline RLVR (`TRL` / `veRL` hoặc tương đương) trên 1–2 GPU với LoRA/QLoRA và *gradient checkpointing*.<br>- Kết nối Sandbox (`3.4`) và Reward Function (`4.3`).<br>- Theo dõi đường hội tụ reward, không tràn VRAM, lưu checkpoint/adapter tốt nhất.<br>- **DoD:** RLVR hội tụ ổn định và đạt **Pass@1 vượt Baseline tối thiểu +10% đến +15%**. | Nguyễn Thị Diệu | **R:** Diệu<br>**C:** Ý, Du, GVHD | Cuối Tuần 8 *(Mốc 2)* | Mốc 1 (`T-06`, `T-10`, `T-12`), `T-14`, `T-15` |
| **`T-17`** | `4.6` / `REQ-17` | Học tăng cường đa lượt tương tác công cụ (*Multi-turn Tool RL*) | `[DỰ PHÒNG]` | - Chỉ kích hoạt sau **Mốc 2** nếu RLVR đơn lượt ổn định hoặc cần cải thiện lỗi cú pháp lượt đầu.<br>- Cho phép LLM nhận phản hồi lỗi từ Sandbox và tự sửa trong tối đa $N$ lượt.<br>- **DoD:** Mô hình tự sửa lỗi cú pháp/tính toán trong $N$ lượt. | Nguyễn Thị Diệu | **R:** Diệu, Du<br>**C:** Ý, Hằng | Tuần 9–10 *(nếu kích hoạt)* | `T-16`, Mốc 2 |

---

### Hạng mục 5 (`HM-05` / WBS `5` — Nhóm D): Đánh Giá Thực Nghiệm & Phân Tích Lỗi (`D4`)

- **Mục tiêu liên quan:** `OBJ-04` | **Sản phẩm bàn giao:** `D4 — Bộ đánh giá tự động & Kết quả thực nghiệm`
- **Khung thời gian:** Tuần 6–11 | **Mốc kiểm soát:** **Mốc 3** (Cuối Tuần 11)
- **Người chịu trách nhiệm tổng thể hạng mục:** Nguyễn Thị Hằng (`QA/Scope`)

| Mã NV | Mã WBS / REQ | Tên nhiệm vụ | Trạng thái | Đầu việc chi tiết & Tiêu chí hoàn thành (DoD) | Người chịu trách nhiệm (`A`) | Người thực hiện / Phối hợp (`R` / `C`) | Thời hạn hoàn thành | Phụ thuộc |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **`T-18`** | `5.1` / `REQ-19` | Xây dựng pipeline đánh giá tự động đa chỉ số (`Pass@1`, `Tool Error`) | `[LÕI]` | - Viết script đánh giá tự động cho cả Baseline, SFT và RL + SymPy.<br>- Đo lường chỉ số **Pass@1**, tỷ lệ lỗi cú pháp/lỗi gọi công cụ, tỷ lệ timeout Sandbox.<br>- **DoD:** Script chạy bằng một lệnh, xuất báo cáo JSON/CSV chuẩn hóa. | Nguyễn Thị Hằng | **R:** Hằng<br>**C:** Vân, Du, Diệu | Cuối Tuần 8 | `T-06`, `T-10`, `T-13` |
| **`T-19`** | `5.2` / `REQ-20` | Thực nghiệm Ablation Study (5 cấu hình đối chứng RL & SymPy) | `[LÕI]` | - Thiết lập và chạy đối chứng 5 cấu hình (Baseline, SFT, RL không tool, RL + tool không reward format / biến thể cấu hình RLVR).<br>- Tổng hợp bảng số liệu định lượng theo từng chủ đề Giải tích.<br>- **DoD:** Đủ 5 cấu hình đối chứng, chứng minh mức tăng **Pass@1 +10% đến +15%** so với Baseline. | Nguyễn Thị Hằng | **R:** Hằng, Diệu<br>**C:** Ý, Du, GVHD | Cuối Tuần 10 | `T-16`, `T-18` |
| **`T-20`** | `5.3` / `REQ-21` | Phân tích định tính lỗi & nghiên cứu tình huống (*Error & Case Analysis*) | `[LÕI]` | - Phân loại các nhóm lỗi điển hình (lỗi suy luận toán, lỗi gọi tool, lỗi parser LaTeX, lỗi timeout).<br>- Chọn các ví dụ đối chiếu trực tiếp trước và sau RL + SymPy.<br>- **DoD:** Báo cáo phân loại lỗi & bộ *case study* minh họa đầy đủ. | Nguyễn Thị Hằng | **R:** Hằng, Vân, Du, Diệu<br>**C:** Ý | Cuối Tuần 11 *(Mốc 3)* | `T-19` |

---

### Hạng mục 6 (`HM-06` / WBS `6` — Nhóm E): Tái Lập, Theo Dõi Thực Nghiệm & Demo (`D5`)

- **Mục tiêu liên quan:** `OBJ-04` | **Sản phẩm bàn giao:** Thành phần tái lập của `D5` *(cùng Web Demo dự phòng)*
- **Khung thời gian:** Tuần 1–11 *(gói dự phòng `6.2`: Tuần 9–10)* | **Mốc kiểm soát:** **Mốc 3** (Cuối Tuần 11)
- **Người chịu trách nhiệm tổng thể hạng mục:** Nguyễn Thị Như Ý (`6.1`), Nguyễn Thị Hằng (`6.2` dự phòng)

| Mã NV | Mã WBS / REQ | Tên nhiệm vụ | Trạng thái | Đầu việc chi tiết & Tiêu chí hoàn thành (DoD) | Người chịu trách nhiệm (`A`) | Người thực hiện / Phối hợp (`R` / `C`) | Thời hạn hoàn thành | Phụ thuộc |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **`T-21`** | `6.1` / `REQ-22` | Đảm bảo khả năng tái lập & theo dõi thực nghiệm (*Config, Seed, Log*) | `[LÕI]` | - Quản lý cấu hình siêu tham số bằng YAML/JSON, cố định *random seed*.<br>- Ghim phiên bản thư viện (`requirements.txt`).<br>- Thiết lập theo dõi nhật ký huấn luyện & đánh giá bằng Weights & Biases / TensorBoard.<br>- **DoD:** Toàn bộ thí nghiệm chính truy vết được cấu hình và log tái lập. | Nguyễn Thị Như Ý | **R:** Vân, Du, Diệu, Hằng | Tuần 1–11 *(Xuyên suốt đến Mốc 3)* | `T-01` |
| **`T-22`** | `6.2` / `REQ-23` | Xây dựng giao diện Web Demo tương tác (Gradio / Streamlit) | `[DỰ PHÒNG]` | - Chỉ triển khai nếu hạng mục lõi ổn định sau Mốc 2 và còn quỹ thời gian.<br>- Tạo giao diện nhập đề Giải tích, hiển thị công thức LaTeX/KaTeX và quá trình gọi công cụ SymPy.<br>- **DoD:** Web Demo nội bộ nhẹ chạy ổn định. | Nguyễn Thị Hằng | **R:** Hằng<br>**C:** Ý, Du, Diệu | Tuần 9–10 *(nếu kích hoạt)* | `T-16`, Mốc 2 |

---

### Hạng mục 7 (`HM-07` / WBS `7` — Nhóm F): Tài Liệu, Báo Cáo & Slide Bảo Vệ (`D5`, `D6`)

- **Mục tiêu liên quan:** `OBJ-04` | **Sản phẩm bàn giao:** `D5 — Báo cáo NCKH & Tài liệu tái lập`, `D6 — Slide bảo vệ đồ án`
- **Khung thời gian:** Tuần 9–12 | **Mốc kiểm soát:** **Mốc 3 / Code Freeze** (Cuối Tuần 11) → **Bảo vệ** (Tuần 12)
- **Người chịu trách nhiệm tổng thể hạng mục:** Nguyễn Thị Như Ý (`PM`)

| Mã NV | Mã WBS / REQ | Tên nhiệm vụ | Trạng thái | Đầu việc chi tiết & Tiêu chí hoàn thành (DoD) | Người chịu trách nhiệm (`A`) | Người thực hiện / Phối hợp (`R` / `C`) | Thời hạn hoàn thành | Phụ thuộc |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **`T-23`** | `7.1` / `REQ-26` | Soạn thảo tài liệu kỹ thuật & hướng dẫn sử dụng mã nguồn (`README.md`) | `[LÕI]` | - Hoàn thiện `README.md` cấp nhóm, sơ đồ kiến trúc hệ thống.<br>- Viết hướng dẫn cài đặt môi trường, chuẩn bị dữ liệu, chạy huấn luyện RLVR và đánh giá lại từ cấu hình đi kèm.<br>- **DoD:** Người đánh giá cài đặt và chạy lại được quy trình đánh giá theo hướng dẫn. | Nguyễn Thị Như Ý | **R:** Vân, Du, Diệu, Hằng | Cuối Tuần 11 *(Mốc 3)* | `T-21`, `T-18` |
| **`T-24`** | `7.2` / `REQ-27` | Hoàn thiện báo cáo khoa học tổng kết & Slide bảo vệ đồ án | `[LÕI]` | - Tổng hợp đầy đủ cơ sở lý thuyết, kiến trúc RLVR + SymPy, kết quả Ablation (`D4`), phân tích lỗi và hạn chế.<br>- Thiết kế Slide bảo vệ đồ án.<br>- Rà soát đối chiếu số liệu **đồng nhất 100%** giữa `D4`, Báo cáo (`D5`) và Slide (`D6`); tập duyệt trình bày.<br>- **DoD:** Bản báo cáo tổng kết & slide hoàn chỉnh phục vụ bảo vệ. | Nguyễn Thị Như Ý | **R:** Ý, Vân, Du, Diệu, Hằng<br>**C:** GVHD | Bản chính: Cuối Tuần 11 *(Mốc 3)*<br>Hoàn chỉnh & Bảo vệ: Tuần 12 | `T-19`, `T-20`, `T-23` |

---

### Danh Mục Hạng Mục Ngoài Phạm Vi (`[NGOÀI PV]` — Không Đưa Vào Luồng Thực Thi)

Theo `02_tuyen_bo_pham_vi.md`, `03_wbs_phan_ra_cong_viec.md` và `04_raci_va_kiem_soat_pham_vi.md`, **7 gói công việc sau bị loại trừ khỏi Scope Baseline v1.0**, không lập thẻ nhiệm vụ thực thi và không phân bổ nguồn lực trừ khi có Change Request được phê duyệt theo quy trình CCB:

| Mã WBS | Mã REQ | Tên hạng mục ngoài phạm vi | Phân loại | Lý do kiểm soát |
| :---: | :---: | :--- | :---: | :--- |
| `2.5` | `REQ-05` | Mở rộng Giải tích nhiều biến nâng cao & PTVP cấp cao | Ngoài PV *(CR)* | Nguy cơ lỗi parser $\text{LaTeX} \leftrightarrow \text{SymPy}$ cao, làm sai lệch reward RL. |
| `2.6` | `REQ-06` | Hỗ trợ đầu vào hình ảnh công thức toán (OCR / Multimodal) | Ngoài PV *(CR)* | Cần thêm VLM/OCR, vượt giới hạn 1–2 GPU (24–80GB) và lệch hướng nghiên cứu. |
| `3.5` | `REQ-11` | Tích hợp bộ chứng minh định lý hình thức Lean 4 | Ngoài PV *(Won't)* | Khác hoàn toàn kiến trúc SymPy Verifier, môi trường biên dịch nặng. |
| `4.5` | `REQ-16` | Huấn luyện/tích hợp Process Reward Model (PRM) | Ngoài PV *(CR)* | Tốn thêm bộ nhớ GPU và nhãn từng bước; chỉ xem xét qua CR nếu `REQ-15` vượt tiến độ. |
| `4.7` | `REQ-18` | Tiền huấn luyện LLM từ đầu (*Pre-training from scratch*) | Ngoài PV *(Won't)* | Bất khả thi về dữ liệu và hạ tầng 1–2 GPU. |
| `6.3` | `REQ-24` | Đóng gói dịch vụ REST API (FastAPI + Docker) | Ngoài PV *(CR)* | Tránh phân tán nguồn lực khỏi Ablation Study (`D4`). |
| `6.4` | `REQ-25` | Xây dựng nền tảng SaaS đa người dùng, phân quyền & thanh toán | Ngoài PV *(Won't)* | Thuộc sản phẩm thương mại ngoài phạm vi đồ án NCKH. |

---

## Phần 3. Tổng Hợp Phân Công Theo Thành Viên & Mốc Thời Gian (12 Tuần)

### 3.1. Bảng phân công nhiệm vụ theo thành viên (dựa trên 24 nhiệm vụ `T-01`–`T-24`)

| Thành viên | Vai trò NCKH | Nhiệm vụ chịu trách nhiệm chính (`A` / `A/R`) | Nhiệm vụ phối hợp thực hiện (`R`) | Số lượng `A` |
| :--- | :--- | :--- | :--- | :---: |
| **Nguyễn Thị Như Ý** | PM & Quản trị phạm vi | `T-01` (`1.1`), `T-02` (`1.2`), `T-03` (`1.3`), `T-04` (`1.4`), `T-21` (`6.1`), `T-23` (`7.1`), `T-24` (`7.2`) | — *(đã gồm `A/R` ở `T-01`, `T-24`)* | **7** |
| **Ngô Thị Thanh Vân** | Kỹ sư Dữ liệu (`D1`) | `T-05` (`2.1`), `T-06` (`2.2`), `T-07` (`2.3`), `T-08` (`2.4` — *dự phòng*) | `T-02`, `T-20`, `T-21`, `T-23`, `T-24` | **4** |
| **Lê Việt Du** | Kỹ sư SymPy & Sandbox (`D2`) | `T-09` (`3.1`), `T-10` (`3.2`), `T-11` (`3.3`), `T-12` (`3.4`) | `T-03`, `T-06`, `T-07`, `T-15`, `T-17` (*dp*), `T-20`, `T-21`, `T-23`, `T-24` | **4** |
| **Nguyễn Thị Diệu** | Kỹ sư LLM & RLVR (`D3`) | `T-13` (`4.1`), `T-14` (`4.2`), `T-15` (`4.3`), `T-16` (`4.4`), `T-17` (`4.6` — *dự phòng*) | `T-03`, `T-19`, `T-20`, `T-21`, `T-23`, `T-24` | **5** |
| **Nguyễn Thị Hằng** | Kiểm thử, Đánh giá & Scope (`D4`) | `T-18` (`5.1`), `T-19` (`5.2`), `T-20` (`5.3`), `T-22` (`6.2` — *dự phòng*) | `T-01`, `T-04`, `T-06`, `T-08` (*dp*), `T-09`, `T-10`, `T-12`, `T-13`, `T-21`, `T-23`, `T-24` | **4** |

### 3.2. Bảng tiến độ nhiệm vụ theo các Mốc kiểm soát (Milestones)

| Giai đoạn / Mốc | Thời gian | Danh sách nhiệm vụ cần hoàn thành | Điều kiện nghiệm thu qua cổng (Gate Criteria) |
| :--- | :---: | :--- | :--- |
| **Mốc 0 — Khởi tạo** | Tuần 1–2 | `T-01`, `T-02`, `T-03`, `T-04`, khởi động `T-21` | Chốt Scope Baseline v1.0 (`01`–`04`), WBS, RACI và quy trình CR (`CR-000`). |
| **Mốc 1 — Dữ liệu & SymPy** | Tuần 2–4 | `T-05`, `T-06`, `T-07` (`D1`); `T-09`, `T-10`, `T-11`, `T-12` (`D2`); `T-13` (Baseline) | `D1` chia `train`/`val`/`test` không rò rỉ (parse > 95%, test 100%); Verifier (`T-10`) & Sandbox (`T-12`) vượt unit test. |
| **Mốc 2 — Huấn luyện RLVR** | Tuần 4–8 | `T-14` (SFT), `T-15` (Reward), `T-16` (RLVR GRPO/PPO), `T-18` (Eval script) | SFT tuân thủ gọi tool > 90%; RLVR đơn lượt hội tụ và vượt Baseline; xét kích hoạt `T-08`, `T-17`, `T-22`. |
| **Mốc 3 — Đánh giá & Code Freeze** | Tuần 8–11 | `T-19` (Ablation 5 cấu hình), `T-20` (Phân tích lỗi), hoàn tất `T-21`, `T-23`, bản chính `T-24`; (`T-08`, `T-17`, `T-22` nếu kích hoạt) | Đủ 5 cấu hình Ablation (`Pass@1` tăng +10–15%); đóng băng mã nguồn (**Code Freeze**) trước hạn nộp $\ge 1$ tuần. |
| **Bảo vệ đồ án** | Tuần 12 | Hoàn chỉnh `T-24` (`D5`, `D6`) | Rà soát số liệu đồng nhất 100% giữa `D4`–`D6` và trình bày trước Hội đồng / GVHD. |

---

## Phần 4. Kiểm Tra Hoàn Thành Checklist Mục 01 (TH2)

- [x] Đọc và đối chiếu đầy đủ 4 tài liệu trong `01-pham-vi-du-an` (`01_tong_quan_va_muc_tieu.md`, `02_tuyen_bo_pham_vi.md`, `03_wbs_phan_ra_cong_viec.md`, `04_raci_va_kiem_soat_pham_vi.md`).
- [x] Phân tích rõ cấu trúc 7 hạng mục chính (`HM-01`–`HM-07`), phân tách trạng thái `[LÕI]` (21 gói), `[DỰ PHÒNG]` (3 gói) và `[NGOÀI PV]` (7 gói).
- [x] Liệt kê đầy đủ 24 nhiệm vụ thực thi (`T-01`–`T-24`) kèm đầu việc chi tiết, tiêu chí hoàn thành (DoD), người chịu trách nhiệm (`A`), người thực hiện/phối hợp (`R`/`C`), thời hạn theo lộ trình 12 tuần và quan hệ phụ thuộc.
- [ ] **Bước tiếp theo (Checklist Mục 02 & 03 — thực hiện ở giai đoạn sau):** Tạo GitHub Project mới với các cột quản lý (`To Do`, `In Progress`, `Done`, v.v.) và ánh xạ 24 nhiệm vụ `T-01`–`T-24` vào các thẻ (cards) kèm người phụ trách và thời hạn cụ thể.
