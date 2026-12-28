# 04. Ma Trận Trách Nhiệm (RACI) và Kiểm Soát Phạm Vi Dự Án

- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Thời gian thực hiện dự kiến:** 12 tuần
- **Tài liệu tham chiếu:**
  - [danhsachnhom.md](../../../danhsachnhom.md) (Danh sách thành viên và phân công nhiệm vụ)
  - [01_tong_quan_va_muc_tieu.md](01_tong_quan_va_muc_tieu.md) (Tổng quan & Mục tiêu SMART)
  - [02_tuyen_bo_pham_vi.md](02_tuyen_bo_pham_vi.md) (Tuyên bố phạm vi dự án — Deliverables `D1`–`D6`)
  - [03_wbs_phan_ra_cong_viec.md](03_wbs_phan_ra_cong_viec.md) (Cấu trúc phân rã công việc WBS)
  - Danh sách hạng mục công việc & yêu cầu (`REQ-01` đến `REQ-27`)

---

## Phần 1. Quy Ước Vai Trò và Nguyên Tắc Lập Ma Trận RACI

### 1.1. Định nghĩa 4 mức trách nhiệm RACI

| Ký hiệu | Thuật ngữ | Ý nghĩa và phạm vi hành động |
| :-: | :--- | :--- |
| **R** | **Responsible** (Người thực hiện) | Thành viên trực tiếp thực thi công việc, viết mã nguồn, xử lý dữ liệu, chạy thực nghiệm hoặc soạn thảo tài liệu để tạo ra đầu ra (Deliverable). |
| **A** | **Accountable** (Người chịu trách nhiệm chính / Phê duyệt) | Người chịu trách nhiệm cuối cùng về chất lượng, tiến độ và kết quả nghiệm thu của gói công việc. **Mỗi gói công việc chỉ có duy nhất một chữ `A`.** |
| **C** | **Consulted** (Người được tham vấn) | Người cung cấp ý kiến chuyên môn, góp ý kỹ thuật, rà soát thiết kế hoặc phối hợp giao tiếp hai chiều trước khi chốt kết quả. |
| **I** | **Informed** (Người được thông báo) | Người được cập nhật tiến độ, quyết định hoặc kết quả đầu ra sau khi công việc hoàn thành (giao tiếp một chiều). |

### 1.2. Danh sách thành viên và phân công vai trò trong nhóm `nhom10-66httt2`

| Mã cột | Họ và tên | Mã sinh viên | Vai trò trong dự án | Phạm vi chuyên môn chính |
| :---: | :--- | :---: | :--- | :--- |
| **Ý (PM)** | **Nguyễn Thị Như Ý** | `2451160856` | Nhóm trưởng / Quản lý dự án | Điều phối tiến độ 12 tuần, quản lý phạm vi, chủ trì Change Control, rà soát tổng thể, hoàn thiện báo cáo & slide bảo vệ. |
| **Vân (Data)** | **Ngô Thị Thanh Vân** | `2451160849` | Kỹ sư Dữ liệu Giải tích | Thu thập, làm sạch dữ liệu Giải tích một biến (`train`/`val`/`test`), chuẩn hóa LaTeX, phối hợp xây dựng bộ sinh dữ liệu & tuyên bố phạm vi. |
| **Du (SymPy)** | **Lê Việt Du** | `2451160759` | Kỹ sư Tính toán ký hiệu & Sandbox | Xây dựng cầu nối $\text{LaTeX} \leftrightarrow \text{SymPy}$, bộ kiểm chứng tương đương toán học (Symbolic Verifier), giao diện Tool-use và môi trường Sandbox. |
| **Diệu (ML)** | **Nguyễn Thị Diệu** | `2451160756` | Kỹ sư Huấn luyện LLM & RLVR | Thiết lập Baseline LLM (3B–7B), Cold-start SFT (LoRA/QLoRA), thiết kế Reward Function và chạy pipeline RLVR (GRPO/PPO). |
| **Hằng (QA)** | **Nguyễn Thị Hằng** | `2451160772` | Kiểm thử, Đánh giá & Kiểm soát phạm vi | Xây dựng ma trận RACI & quy trình kiểm soát phạm vi, pipeline đánh giá tự động (`Pass@1`), Ablation Study, phân tích lỗi và tài liệu tái lập. |
| **GVHD** | **Đỗ Oanh Cường** | — | Giảng viên hướng dẫn *(Ngoài nhóm)* | Định hướng khoa học, tham vấn chuyên môn nghiên cứu và phê duyệt/góp ý các thay đổi phạm vi mức độ lớn. |

### 1.3. Nguyên tắc kiểm tra tính hợp lệ của Ma trận RACI

1. **Quy tắc duy nhất `A`:** Mọi gói công việc đang thực thi (In-Scope & Dự phòng) bắt buộc có **đúng 01 người giữ `A`**.
2. **Quy tắc tối thiểu `R`:** Mọi gói công việc đang thực thi bắt buộc có **ít nhất 01 người giữ `R`** (một người có thể vừa là `A` vừa là `R`, ký hiệu `A/R`, khi trực tiếp thực hiện và chịu trách nhiệm nghiệm thu bước đó).
3. **Phân tách trách nhiệm cân bằng:** Mỗi thành viên giữ vai trò `A` ở đúng mảng chuyên môn lõi của mình, tránh dồn toàn bộ `A` vào một cá nhân.
4. **Phân tách In-Scope và Ngoài phạm vi:** Các hạng mục thuộc danh sách Out-of-Scope trong `02_tuyen_bo_pham_vi.md` (`REQ-05`, `REQ-06`, `REQ-11`, `REQ-16`, `REQ-18`, `REQ-24`, `REQ-25`) không phân bổ `R` thực thi để ngăn ngừa *Scope Creep*.

---

## Phần 2. Ma Trận Trách Nhiệm RACI Theo Cấu Trúc WBS & Danh Mục Yêu Cầu (`REQ-01` – `REQ-27`)

### 2.1. Bảng Ma trận RACI chi tiết

| Mã WBS | Mã REQ | Gói công việc (Work Package) / Hạng mục | Sản phẩm (`02_tuyen_bo`) | Trạng thái phạm vi | Ý (PM) | Vân (Data) | Du (SymPy) | Diệu (ML) | Hằng (QA) | GVHD (Cường) | Đầu ra nghiệm thu (Deliverable) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1.1** | — | Lập Tổng quan, Mục tiêu SMART & Danh sách Stakeholders | — | In-Scope | **A/R** | R | C | C | R | I | `01_tong_quan_va_muc_tieu.md` |
| **1.2** | — | Xây dựng Tuyên bố phạm vi (In-Scope / Out-of-Scope) | — | In-Scope | **A** | R | R | C | C | C | `02_tuyen_bo_pham_vi.md` |
| **1.3** | — | Phân rã WBS 3 cấp & Từ điển WBS | — | In-Scope | **A** | C | R | R | C | I | `03_wbs_phan_ra_cong_viec.md` |
| **1.4** | — | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | — | In-Scope | **A** | C | C | C | R | I | `04_raci_va_kiem_soat_pham_vi.md` |
| **2.1** | `REQ-01` | Thu thập và lọc dữ liệu Giải tích một biến (`train`/`val`/`test`) | `D1` | In-Scope | I | **A/R** | C | C | C | I | Tập dữ liệu chuẩn hóa 2.000–5.000+ mẫu |
| **2.2** | `REQ-02` | Chuẩn hóa định dạng bài toán và đáp án LaTeX (`\boxed{...}`) | `D1` | In-Scope | I | **A/R** | R | C | R | — | Script chuẩn hóa & tỷ lệ parse > 95% |
| **2.3** | `REQ-03` | Xây dựng bộ sinh bài toán Giải tích tự động bằng SymPy | `D1` | In-Scope | I | **A/R** | R | C | C | — | Generator tạo $\ge 3.000$ mẫu không trùng test |
| **2.4** | `REQ-04` | Biên soạn & hiệu đính tập kiểm thử song ngữ Anh–Việt | `D1` | Dự phòng / Mở rộng | C | **A/R** | I | I | R | C | Tập test tiếng Việt $\ge 200$ bài đã hiệu đính |
| **2.5** | `REQ-05` | Mở rộng dữ liệu Giải tích nhiều biến nâng cao & PTVP cấp cao | — | Ngoài phạm vi *(CR)* | **A** | C | I | I | — | C | *Chỉ kích hoạt nếu có Change Request được duyệt* |
| **2.6** | `REQ-06` | Hỗ trợ đầu vào hình ảnh công thức toán (OCR / Multimodal) | — | Ngoài phạm vi *(CR)* | **A** | C | — | I | C | — | *Loại trừ theo mục 2.3 của `02_tuyen_bo_pham_vi.md`* |
| **3.1** | `REQ-07` | Xây dựng module chuyển đổi LaTeX sang biểu thức SymPy | `D2` | In-Scope | I | C | **A/R** | C | R | — | Parser `latex2sympy2`/`math-verify` + unit test |
| **3.2** | `REQ-08` | Xây dựng bộ kiểm chứng tương đương ký hiệu (Symbolic Verifier) | `D2` | In-Scope | C | C | **A/R** | C | R | I | Verifier xử lý biểu thức tương đương & số học |
| **3.3** | `REQ-09` | Thiết kế giao diện gọi công cụ SymPy cho LLM (Tool-use) | `D2` | In-Scope | I | I | **A/R** | R | C | — | Chuẩn `<sympy>` / JSON tool call & parser gọi hàm |
| **3.4** | `REQ-10` | Triển khai cơ chế cô lập Sandbox và giới hạn tài nguyên | `D2` | In-Scope | C | I | **A/R** | C | R | — | Tiến trình sandbox có timeout (2–5s), giới hạn RAM & chặn OS/mạng/file |
| **3.5** | `REQ-11` | Tích hợp bộ chứng minh định lý hình thức Lean 4 | — | Ngoài phạm vi *(Won't)* | **A** | — | C | C | — | I | *Loại trừ theo mục 2.3 của `02_tuyen_bo_pham_vi.md`* |
| **4.1** | `REQ-12` | Thiết lập mô hình nền (Baseline LLM 3B–7B) & đánh giá Zero-shot/CoT | `D3`, `D4` | In-Scope | I | I | I | **A/R** | R | I | Cấu hình inference & bảng điểm Baseline |
| **4.2** | `REQ-13` | Huấn luyện Cold-start SFT (LoRA/QLoRA) định dạng gọi công cụ | `D3` | In-Scope | I | C | C | **A/R** | C | — | Checkpoint SFT tuân thủ gọi tool > 90% |
| **4.3** | `REQ-14` | Thiết kế hàm phần thưởng đa thành phần (Outcome + Format/Tool) | `D3` | In-Scope | C | I | R | **A/R** | C | C | Module Reward Function chạy ổn định theo batch |
| **4.4** | `REQ-15` | Triển khai quy trình huấn luyện RLVR (GRPO/PPO) với SymPy Verifier | `D3` | In-Scope | C | I | C | **A/R** | I | C | Pipeline RL hội tụ ổn định & checkpoint tốt nhất |
| **4.5** | `REQ-16` | Huấn luyện/tích hợp Process Reward Model (PRM) | — | Ngoài phạm vi *(CR)* | **A** | I | — | C | — | C | *Chỉ xem xét khi RLVR lõi (`REQ-15`) vượt tiến độ* |
| **4.6** | `REQ-17` | Học tăng cường đa lượt tương tác công cụ (Multi-turn Tool RL) | `D3` | Dự phòng / Mở rộng | C | I | R | **A/R** | C | I | Mô hình tự sửa lỗi cú pháp/tính toán trong $N$ lượt |
| **4.7** | `REQ-18` | Tiền huấn luyện LLM từ đầu (Pre-training from scratch) | — | Ngoài phạm vi *(Won't)* | **A** | — | — | C | — | I | *Loại trừ do vượt giới hạn 1–2 GPU (24–80GB)* |
| **5.1** | `REQ-19` | Xây dựng pipeline đánh giá tự động đa chỉ số (`Pass@1`, `Tool Error`, tỷ lệ timeout Sandbox) | `D4` | In-Scope | I | C | C | C | **A/R** | I | Script đánh giá xuất JSON/CSV một lệnh |
| **5.2** | `REQ-20` | Thực nghiệm Ablation Study (5 cấu hình đối chứng RL & SymPy) | `D4` | In-Scope | C | I | C | R | **A/R** | C | Bảng số liệu định lượng (`Pass@1` tăng +10–15%) |
| **5.3** | `REQ-21` | Phân tích định tính lỗi và nghiên cứu tình huống (Error & Case Analysis) | `D4` | In-Scope | C | R | R | R | **A/R** | I | Phân loại lỗi & bộ ví dụ đối chiếu trước/sau RL |
| **6.1** | `REQ-22` | Đảm bảo khả năng tái lập và theo dõi thực nghiệm (Config, Seed, Log) | `D5` | In-Scope | **A/R** | R | R | R | R | I | File YAML/JSON, `requirements.txt`, log W&B/TB |
| **6.2** | `REQ-23` | Xây dựng giao diện Web Demo tương tác (Gradio / Streamlit) | — | Dự phòng / Mở rộng | C | I | C | C | **A/R** | I | Web Demo hiển thị LaTeX/KaTeX & lời gọi SymPy |
| **6.3** | `REQ-24` | Đóng gói dịch vụ REST API (FastAPI + Docker) | — | Ngoài phạm vi *(CR)* | **A** | — | C | I | C | — | *Chỉ thực hiện nếu Web Demo xong sớm và có CR* |
| **6.4** | `REQ-25` | Xây dựng nền tảng SaaS đa người dùng, phân quyền và thanh toán | — | Ngoài phạm vi *(Won't)* | **A** | — | — | — | C | I | *Loại trừ theo mục 2.3 của `02_tuyen_bo_pham_vi.md`* |
| **7.1** | `REQ-26` | Soạn thảo tài liệu kỹ thuật và hướng dẫn sử dụng mã nguồn | `D5` | In-Scope | **A/R** | R | R | R | R | I | `README.md`, sơ đồ kiến trúc & hướng dẫn chạy |
| **7.2** | `REQ-27` | Hoàn thiện báo cáo khoa học tổng kết và Slide bảo vệ đồ án | `D5`, `D6` | In-Scope | **A/R** | R | R | R | R | C | Báo cáo tổng kết (PDF/MD) & Slide thuyết trình |

> **Ghi chú ký hiệu trạng thái:**
> - **In-Scope:** Hạng mục lõi bắt buộc hoàn thành để bàn giao đầy đủ `D1`–`D6`.
> - **Dự phòng / Mở rộng:** Hạng mục có giá trị gia tăng (`REQ-04`, `REQ-17`, `REQ-23`), chỉ triển khai sau Mốc 2 khi đáp ứng điều kiện tại Scope Statement và CR Mức 2 được duyệt.
> - **Ngoài phạm vi (`CR` / `Won't`):** Không thực hiện trong baseline hiện tại; nhóm `CR` chỉ xem xét theo đúng cấp ở Phần 4; nhóm `Won't` không triển khai trong kỳ dự án.

**Đối chiếu phân công khởi tạo:** Assignee chính trên [Issue #1](https://github.com/nhuy3011/project-qldacnttt/issues/1) là Vân (`1.1`), [Issue #2](https://github.com/nhuy3011/project-qldacnttt/issues/2) là Du (`1.2`), [Issue #3](https://github.com/nhuy3011/project-qldacnttt/issues/3) là Diệu (`1.3`), [Issue #4](https://github.com/nhuy3011/project-qldacnttt/issues/4) là Hằng (`1.4`). Các Assignee chính này được ghi là `R`; PM giữ `A` cho cả 4 gói. Các `R` phối hợp đã có được giữ nguyên. PM cũng là Assignee chính của [Issue #21](https://github.com/nhuy3011/project-qldacnttt/issues/21) (`6.1`) và [Issue #23](https://github.com/nhuy3011/project-qldacnttt/issues/23) (`7.1`), nên ghi `A/R` tại hai gói này. Việc gán Issue không tự xác nhận mức đóng góp thực tế.

### 2.2. Bảng tổng hợp phân bổ tải trách nhiệm theo thành viên (Scope Load Balance)

Thống kê trên **24 gói công việc In-Scope & Dự phòng/Mở rộng** (loại trừ 7 hạng mục đang ở trạng thái Ngoài phạm vi `CR`/`Won't`):

| Thành viên (Vai trò) | Số lần giữ `A` | Số lần giữ `R` (bao gồm `A/R`) | Số lần tham vấn (`C`) | Trọng tâm trách nhiệm chính |
| :--- | :---: | :---: | :---: | :--- |
| **Nguyễn Thị Như Ý** (`PM`) | 7 | 4 | 9 | Quản trị phạm vi, tái lập, tài liệu tổng hợp, báo cáo & slide (`D5`, `D6`) |
| **Ngô Thị Thanh Vân** (`Data`) | 4 | 10 | 6 | Thu thập dữ liệu Giải tích, chuẩn hóa LaTeX & bộ sinh SymPy (`D1`) |
| **Lê Việt Du** (`SymPy`) | 4 | 14 | 8 | Parser $\text{LaTeX} \leftrightarrow \text{SymPy}$, Verifier, Tool-use & Sandbox (`D2`) |
| **Nguyễn Thị Diệu** (`ML/RL`) | 5 | 12 | 11 | Baseline LLM, Cold-start SFT, Reward Function & RLVR (`D3`) |
| **Nguyễn Thị Hằng** (`QA/Scope`) | 4 | 15 | 8 | RACI & Kiểm soát phạm vi, Pipeline đánh giá, Ablation & Phân tích lỗi (`D4`) |

---

## Phần 3. Cơ Chế Kiểm Soát Phạm Vi (Scope Control) và Ngăn Ngừa Scope Creep

Kiểm soát phạm vi (*Control Scope*) là quá trình giám sát trạng thái phạm vi của dự án trong suốt 12 tuần và quản lý chặt chẽ mọi thay đổi đối với **Đường cơ sở phạm vi (Scope Baseline)**.

### 3.1. Đường cơ sở phạm vi (Scope Baseline)

Mọi hoạt động kiểm tra, đánh giá và nghiệm thu trong dự án đều đối chiếu với bộ tài liệu gốc đã được nhóm thống nhất:
1. **Tuyên bố phạm vi (`02_tuyen_bo_pham_vi.md`):** Xác định rõ danh mục bàn giao `D1`–`D6`, tiêu chí nghiệm thu (đặc biệt mục tiêu **Pass@1 cao hơn Baseline tối thiểu +10% đến +15%**) và ranh giới In-Scope / Out-of-Scope.
2. **Cấu trúc phân rã công việc (`03_wbs_phan_ra_cong_viec.md`):** Toàn bộ các gói công việc cấp 3 được phép thực hiện.
3. **Ma trận RACI (`04_raci_va_kiem_soat_pham_vi.md`):** Xác định rõ người thực hiện (`R`) và người chịu trách nhiệm phê duyệt (`A`) cho từng gói công việc.

### 3.2. Hoạt động giám sát phạm vi định kỳ

- **Kiểm tra theo mốc tuần (Weekly Sync & Git Check):**
  - Rà soát commit/PR trên nhánh `nhom10-66httt2` và tiến độ các module thử nghiệm để đảm bảo **không có công việc làm thêm ngoài phạm vi** (*Gold Plating*) tiêu tốn tài nguyên 1–2 GPU hoặc thời gian của hạng mục lõi.
- **Nghiệm thu theo cổng mốc (Milestone Gate Review):**
  - *Mốc 0 (Tuần 1–2):* Chốt Scope Baseline v1.0 (`1.1`–`1.4`, `CR-000`) và khởi động theo dõi tái lập (`6.1`).
  - *Mốc 1 (Cuối Tuần 4):* `D1` lõi không rò rỉ dữ liệu, parse > 95%, test hợp lệ 100%; SymPy Verifier (`REQ-08`) và Sandbox (`REQ-10`) vượt unit test; có bảng điểm Baseline (`REQ-12`). Tuân thủ phụ thuộc WBS trước khi thực hiện RL (`REQ-15`).
  - *Mốc 2 (Cuối Tuần 8):* SFT tuân thủ gọi tool > 90%, RLVR đơn lượt (`REQ-15`) hội tụ và vượt Baseline (`REQ-12`), hoàn tất script đánh giá (`REQ-19`). Xem xét `REQ-04`, `REQ-17`, `REQ-23` theo điều kiện tại Scope Statement; cần CR Mức 2 được duyệt.
  - *Mốc 3 (Cuối Tuần 11):* Hoàn tất 5 cấu hình Ablation Study (`REQ-20`) và xác nhận KPI Pass@1 theo Scope Statement, phân tích lỗi (`REQ-21`), tài liệu tái lập, báo cáo và slide bản chính. Đóng băng mã nguồn (*Code Freeze*) trước hạn nộp ít nhất 1 tuần.
  - *Bảo vệ (Tuần 12):* Hoàn chỉnh hồ sơ báo cáo/slide, đối chiếu số liệu `D4`, `D5`, `D6` đồng nhất 100% và nghiệm thu.

### 3.3. Danh mục kiểm soát ranh giới dễ phát sinh Scope Creep

Đối chiếu trực tiếp với mục **Ngoài phạm vi (Out-of-Scope)** trong `02_tuyen_bo_pham_vi.md`, nhóm áp dụng quy tắc kiểm soát cứng cho các hạng mục dưới đây:

| Hạng mục dễ phát sinh | Nguy cơ nếu tự ý thêm vào | Quy tắc kiểm soát áp dụng |
| :--- | :--- | :--- |
| **`REQ-05`** (Giải tích nhiều biến nâng cao & PTVP cấp cao) | Bộ parser $\text{LaTeX} \leftrightarrow \text{SymPy}$ dễ lỗi ở ký hiệu đa biến/tích phân bội, làm sai lệch reward của RL. | Giới hạn tập dữ liệu lõi ở **Giải tích cơ sở / một biến** (Giới hạn, Đạo hàm, Tích phân, Chuỗi & PTVP cấp 1 đơn giản). |
| **`REQ-06`** (OCR / Multimodal ảnh đề bài) | Cần thêm mô hình VLM/OCR riêng, vượt giới hạn VRAM 24GB–80GB và lệch trọng tâm nghiên cứu sang *Computer Vision*. | Cấm tự ý tích hợp vào pipeline huấn luyện. Chỉ nhận đầu vào văn bản và LaTeX. |
| **`REQ-11`** (Chứng minh hình thức Lean 4) | Môi trường biên dịch nặng, khác hoàn toàn kiến trúc SymPy Verifier, gây phân tán nhân lực. | Giữ cố định ở trạng thái **Out-of-Scope (Won't)** trong kỳ đồ án 12 tuần. |
| **`REQ-16`** (Process Reward Model - PRM) | Cần gán nhãn từng bước suy luận và tốn thêm bộ nhớ GPU khi chạy RL. | Dùng Outcome + Format/Tool Reward (`REQ-14`) làm mặc định; PRM chỉ được xem xét qua CR cấp lớn. |
| **`REQ-18`** (Pre-training LLM từ đầu) | Bất khả thi về dữ liệu và hạ tầng 1–2 GPU của nhóm sinh viên. | Loại bỏ tuyệt đối (**Out-of-Scope**). Chỉ dùng LLM mã nguồn mở 3B–7B với LoRA/QLoRA (`REQ-12`). |
| **`REQ-24`, `REQ-25`** (Docker API & Nền tảng SaaS) | Biến đề tài NCKH thành sản phẩm thương mại, rút nguồn lực khỏi thực nghiệm Ablation Study (`D4`). | Chỉ dừng ở Web Demo nội bộ nhẹ (`REQ-23`) nếu còn thời gian; tuyệt đối không làm SaaS (`REQ-25`). |

---

## Phần 4. Quy Trình Quản Lý Thay Đổi Phạm Vi (Change Control Process)

Mọi đề xuất thêm mới, loại bỏ hoặc điều chỉnh đáng kể yêu cầu kỹ thuật (ví dụ: đổi kích thước mô hình nền từ 7B lên 14B+, đổi thuật toán RL, mở rộng chủ đề toán học, hoặc cắt giảm hạng mục) đều phải tuân thủ quy trình 6 bước sau:

### 4.1. Sơ đồ luồng quy trình xử lý Yêu cầu thay đổi (Change Request)

```mermaid
flowchart TD
    A["1. Phát sinh nhu cầu thay đổi<br/>(Người đề xuất điền Phiếu CR)"] --> B["2. Tiếp nhận & Phân loại CR<br/>(Nguyễn Thị Như Ý - PM ghi nhận)"]
    B --> C["3. Đánh giá tác động đa chiều<br/>(Phạm vi, 12 tuần, 1-2 GPU, SymPy Verifier)"]
    C --> D{"4. Thẩm định & Phê duyệt<br/>(CCB nhóm / Tham vấn GVHD Đỗ Oanh Cường)"}
    D -- "Từ chối (Rejected)" --> E["Ghi lý do từ chối vào Change Log<br/>& Giữ nguyên Scope Baseline"]
    D -- "Hoãn lại (Deferred)" --> F["Đưa vào danh sách dự phòng<br/>cho giai đoạn sau nếu dư thời gian"]
    D -- "Chấp thuận (Approved)" --> G["5. Cập nhật Scope Baseline<br/>(02_tuyen_bo, 03_wbs, 04_raci)"]
    G --> H["6. Triển khai, Kiểm thử & Đóng CR<br/>(Thông báo tới cả 5 thành viên)"]
```

### 4.2. Phân cấp thẩm quyền phê duyệt (Change Control Board - CCB)

| Mức độ thay đổi | Tiêu chí nhận diện | Người đánh giá tác động | Người có thẩm quyền phê duyệt |
| :--- | :--- | :--- | :--- |
| **Mức 1 — Thay đổi nhỏ (Minor)** | Không làm thay đổi mục tiêu SMART hay tiêu chí nghiệm thu `D1`–`D6`, không thêm/bớt `REQ`, trễ $\le 2$ ngày, không phát sinh thêm chi phí GPU (vd: đổi `latex2sympy2` sang `math-verify`, điều chỉnh timeout sandbox). | Người giữ `A` của gói WBS liên quan | **Nguyễn Thị Như Ý (PM)** thống nhất cùng **người giữ `A`** của gói WBS |
| **Mức 2 — Thay đổi trung bình (Moderate)** | Bổ sung hoặc hoãn hạng mục Dự phòng/Mở rộng (`REQ-04`, `REQ-17`, `REQ-23`), hoặc xem xét hạng mục ngoài phạm vi có phân loại CR Mức 2 (`REQ-24`, không phải gói dự phòng), ảnh hưởng tiến độ $3$–$7$ ngày, hoặc cần điều chuyển tải giữa các thành viên. | **Vân + Du + Diệu + Hằng** đánh giá chéo theo mảng | **Biểu quyết CCB nhóm** (PM Nguyễn Thị Như Ý + đa số thành viên đồng thuận) |
| **Mức 3 — Thay đổi lớn (Major)** | Thay đổi mục tiêu nghiên cứu cốt lõi (vd: hạ mục tiêu Pass@1), cắt bỏ hạng mục In-Scope bắt buộc (`REQ-15`, `REQ-09`), hoặc kích hoạt hạng mục Ngoài phạm vi (`REQ-05`, `REQ-06`, `REQ-16`). | Toàn bộ 5 thành viên | **CCB nhóm**, bắt buộc **tham vấn & có sự đồng ý của GVHD Đỗ Oanh Cường** |

### 4.3. Tiêu chí đánh giá tác động (Impact Assessment Criteria)

Khi đánh giá một Change Request (CR), nhóm bắt buộc phân tích đủ 4 khía cạnh:
1. **Tác động đến chất lượng mô hình & Verifier:** Thay đổi có làm giảm độ chính xác của `SymPy Verifier` (`REQ-08`), gây *false negative* hoặc *reward hacking* trong `REQ-14` hay không?
2. **Tác động đến tài nguyên GPU & VRAM:** Thời gian huấn luyện SFT/RL tăng thêm bao nhiêu giờ GPU? Có vừa giới hạn **1–2 GPU (VRAM 24GB–80GB)** của dự án không?
3. **Tác động đến tiến độ 12 tuần:** Ảnh hưởng bao nhiêu ngày tới đường găng và mốc Code Freeze trước khi nộp `D5`, `D6`? Nếu thêm hạng mục mới, cần chỉ rõ hạng mục nào sẽ được hoãn/cắt giảm để bù trừ (*Trade-off*).
4. **Tác động chéo giữa 5 thành viên:** Cần cập nhật những tệp tài liệu/mã nguồn nào và điều phối lại vai trò `R/A` ra sao?

### 4.4. Biểu mẫu Yêu cầu thay đổi phạm vi (Change Request Form)

```markdown
### PHIẾU YÊU CẦU THAY ĐỔI PHẠM VI (CHANGE REQUEST)
- **Mã CR:** CR-XXX
- **Ngày đề xuất:** YYYY-MM-DD
- **Người đề xuất:** [Họ tên thành viên - Vai trò]
- **Hạng mục / WBS / REQ / Deliverable bị ảnh hưởng:** [VD: WBS 4.6 / REQ-17 / D3]
- **Phân loại mức độ:** [Nhỏ / Trung bình / Lớn]

**1. Mô tả thay đổi đề xuất:**
(Nêu rõ trạng thái hiện tại và nội dung đề xuất thay đổi.)

**2. Lý do / Bối cảnh phát sinh:**
(Vì sao cần thay đổi? Dựa trên kết quả thực nghiệm, lỗi kỹ thuật hay giới hạn GPU/thời gian nào?)

**3. Đánh giá tác động (Impact Analysis):**
- **Phạm vi & Sản phẩm bàn giao (D1–D6):** ...
- **Tiến độ trong quỹ 12 tuần (+/- ngày):** ...
- **Hạ tầng 1–2 GPU (VRAM 24GB–80GB):** ...
- **Rủi ro đi kèm & Phương án bù trừ (Trade-off):** ...

**4. Quyết định phê duyệt:**
- **Trạng thái:** [Chấp thuận / Từ chối / Hoãn lại]
- **Người phê duyệt:** [PM / CCB nhóm / Tham vấn GVHD Đỗ Oanh Cường]
- **Ngày quyết định:** YYYY-MM-DD
- **Ghi chú / Điều kiện thực hiện:** ...
```

#### Ví dụ minh họa điền Phiếu CR thực tế cho đề tài

> - **Mã CR:** `CR-001` *(Ví dụ minh họa)*
> - **Người đề xuất:** Nguyễn Thị Diệu (`ML/RL`)
> - **Hạng mục bị ảnh hưởng:** `WBS 4.6` (`REQ-17`: Multi-turn Tool-integrated RL) & `WBS 6.3` (`REQ-24`: FastAPI + Docker)
> - **Phân loại:** Trung bình (Moderate)
> - **Mô tả & Lý do:** Sau khi hoàn thành `REQ-15` (RLVR đơn lượt), mô hình vẫn gặp khoảng 12% lỗi cú pháp SymPy ở lượt gọi đầu tiên. Đề xuất kích hoạt `REQ-17` (tối đa $N=3$ lượt tự sửa lỗi) để đảm bảo đạt mục tiêu Pass@1 vượt Baseline +10% đến +15%, đồng thời **giữ nguyên trạng thái ngoài phạm vi** đối với `REQ-24` (Docker REST API) để dồn GPU và thời gian cho Ablation Study (`REQ-20`).
> - **Tác động:** Tăng thời gian huấn luyện RL thêm ~3 ngày trên GPU hiện có nhưng vẫn nằm trong quỹ dự phòng trước Code Freeze (Tuần 11); không vượt giới hạn VRAM 24GB–80GB.
> - **Quyết định:** **Chấp thuận** bởi CCB nhóm (Nguyễn Thị Như Ý + 4 thành viên); cập nhật trạng thái `REQ-17` thành *In-Scope* và cập nhật lịch nghiệm thu `D3`, `D4`.

---

## Phần 5. Nhật Ký Theo Dõi Thay Đổi Phạm Vi (Scope Change Log)

| Mã CR | Ngày đề xuất | Người đề xuất | WBS / REQ liên quan | Tóm tắt nội dung thay đổi | Mức độ | Trạng thái | Người duyệt | Ngày cập nhật Baseline |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `CR-000` | `2026-12-05` | Nguyễn Thị Như Ý (`PM`) & Nguyễn Thị Hằng (`QA`) | Toàn bộ `REQ-01`–`REQ-27` | Chốt đường cơ sở phạm vi (Scope Baseline) phiên bản 1.0 cho Nhiệm vụ 01 | Khởi tạo | Đã duyệt | CCB Nhóm `nhom10-66httt2` | `2026-12-05` |
| [`CR-01` / #25](https://github.com/nhuy3011/project-qldacnttt/issues/25) | `2026-12-13` | Thành viên dự án (không nêu tên trong Issue) | Ngoài phạm vi WBS; đề xuất ứng dụng Android/iOS | Mô phỏng Scope Creep tại TASK 02: phát triển ứng dụng di động tích hợp LLM/SymPy; giữ nguyên WBS, Estimate, Target Date | Lớn (đề xuất làm phát sinh phạm vi sản phẩm) | Từ chối (Rejected; Issue đã đóng) | Nguyễn Thị Như Ý (PM; theo quyết định ghi trong Issue #25) | Không cập nhật phạm vi |

> `CR-001` ở mục 4.4 chỉ là ví dụ minh họa, không phải CR đã được duyệt. `CR-01` / #25 là tình huống mô phỏng đã thực hiện trên GitHub.

**Hiệu chỉnh hồ sơ (28/12/2026, [FINAL-01 / #26](https://github.com/nhuy3011/project-qldacnttt/issues/26)):** Đối chiếu mã WBS/REQ, phân loại phạm vi, vai trò R của Issue #1/#2 và A/R của #21/#23, bộ đếm RACI và cổng mốc. Đây là hiệu chỉnh tính nhất quán của tài liệu; không kích hoạt gói dự phòng, không thêm/bớt gói, không thay đổi KPI, người giữ A hay lịch baseline gốc. PM kiểm tra khi nghiệm thu FINAL-01.
