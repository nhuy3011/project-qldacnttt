# 04. Ma Trận Trách Nhiệm (RACI) và Kiểm Soát Phạm Vi Dự Án

- **Nhóm thực hiện:** `nhom10-66httt2`
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu
- **Tài liệu tham chiếu:**
  - `danhsachnhom.md` (Danh sách thành viên và vai trò thực tế)
  - `01_tong_quan_va_muc_tieu.md` (Tổng quan & Mục tiêu SMART)
  - `02_tuyen_bo_pham_vi.md` (Tuyên bố phạm vi dự án)
  - `03_wbs_phan_ra_cong_viec.md` (Cấu trúc phân rã công việc WBS)
  - Danh sách hạng mục công việc & yêu cầu (`REQ-01` đến `REQ-27`)

> **Lưu ý đồng bộ:** Do các tệp trong Nhiệm vụ 01 được các thành viên thực hiện song song, các cột thành viên trong ma trận RACI dưới đây sử dụng **Vai trò chức năng chuẩn của nhóm**. Sau khi hoàn thiện `danhsachnhom.md` và `03_wbs_phan_ra_cong_viec.md`, nhóm trưởng rà soát điền họ tên thật của từng thành viên vào bảng ánh xạ vai trò và đối chiếu lại mã WBS nếu có điều chỉnh đánh số.

---

## Phần 1. Quy Ước Vai Trò và Nguyên Tắc Lập Ma Trận RACI

### 1.1. Định nghĩa 4 mức trách nhiệm RACI

| Ký hiệu | Thuật ngữ | Ý nghĩa và phạm vi hành động |
| :-: | :--- | :--- |
| **R** | **Responsible** (Người thực hiện) | Thành viên trực tiếp thực thi công việc, viết mã nguồn, xử lý dữ liệu, chạy thực nghiệm hoặc soạn thảo tài liệu để tạo ra đầu ra (Deliverable). |
| **A** | **Accountable** (Người chịu trách nhiệm chính / Phê duyệt) | Người chịu trách nhiệm cuối cùng về chất lượng, tiến độ và kết quả nghiệm thu của gói công việc. **Mỗi gói công việc chỉ có duy nhất một chữ `A`.** |
| **C** | **Consulted** (Người được tham vấn) | Người cung cấp ý kiến chuyên môn, góp ý kỹ thuật, rà soát thiết kế hoặc phối hợp giao tiếp hai chiều trước khi chốt kết quả. |
| **I** | **Informed** (Người được thông báo) | Người được cập nhật tiến độ, quyết định hoặc kết quả đầu ra sau khi công việc hoàn thành (giao tiếp một chiều). |

### 1.2. Ánh xạ vai trò thành viên trong nhóm `nhom10-66httt2`

*(Nhóm điền họ tên và mã sinh viên tương ứng từ `danhsachnhom.md` vào cột "Thành viên phụ trách")*

| Mã vai trò | Tên vai trò trong dự án | Thành viên phụ trách (Điền từ `danhsachnhom.md`) | Phạm vi chuyên môn chính |
| :---: | :--- | :--- | :--- |
| **PM** | Nhóm trưởng / Quản lý dự án | `[Cập nhật họ tên - Nhóm trưởng]` | Điều phối tiến độ, quản lý phạm vi, kiểm soát thay đổi, rà soát tổng thể, chủ trì báo cáo & bảo vệ. |
| **DS** | Kỹ sư Dữ liệu & Tính toán ký hiệu (Data & SymPy) | `[Cập nhật họ tên - Thành viên 2]` | Thu thập/làm sạch dữ liệu Giải tích, chuẩn hóa LaTeX, xây dựng parser, SymPy Verifier, Tool-use và Sandbox. |
| **ML** | Kỹ sư Huấn luyện LLM & RL (Model & RLVR) | `[Cập nhật họ tên - Thành viên 3]` | Thiết lập Baseline LLM, Cold-start SFT (LoRA/QLoRA), thiết kế Reward Function và chạy pipeline RLVR (GRPO/PPO). |
| **QA** | Kỹ sư Đánh giá, Demo & Tài liệu (Eval, UI & Docs) | `[Cập nhật họ tên - Thành viên 4]` | Pipeline đánh giá tự động, Ablation Study, phân tích lỗi, Reproducibility, Web Demo, tài liệu kỹ thuật & slide. |
| **GVHD** | Giảng viên hướng dẫn *(Bên liên quan ngoài nhóm)* | `[Cập nhật tên GVHD]` | Định hướng khoa học, tham vấn chuyên môn nghiên cứu và duyệt các thay đổi phạm vi mức độ lớn. |

### 1.3. Nguyên tắc kiểm tra tính hợp lệ của Ma trận RACI

1. **Quy tắc duy nhất `A`:** Mọi gói công việc đang thực thi (In-Scope) bắt buộc có **đúng 01 vai trò giữ `A`**.
2. **Quy tắc tối thiểu `R`:** Mọi gói công việc đang thực thi bắt buộc có **ít nhất 01 vai trò giữ `R`** (một người có thể vừa là `A` vừa là `R`, ký hiệu `A/R`, nếu tự thực hiện và chịu trách nhiệm nghiệm thu bước đó, nhưng vẫn ưu tiên tách người rà soát nếu là hạng mục trọng yếu).
3. **Tránh quá tải `A` tập trung:** Phân bổ quyền `A` theo đúng thế mạnh chuyên môn ở từng nhóm WBS, riêng các gói kiểm soát phạm vi và nghiệm thu tổng thể do **PM** giữ `A`.
4. **Phân tách In-Scope và Ngoài phạm vi/Mở rộng:** Các hạng mục thuộc danh sách tiềm năng nhưng được xếp ngoài phạm vi thực hiện hiện tại (như `REQ-18`, `REQ-25`) hoặc thuộc diện dự phòng mở rộng (`REQ-05`, `REQ-06`, `REQ-11`, `REQ-16`, `REQ-24`) được đánh dấu trạng thái rõ ràng để tránh hiểu nhầm và ngăn ngừa *Scope Creep*.

---

## Phần 2. Ma Trận Trách Nhiệm RACI Theo Cấu Trúc WBS & Danh Mục Yêu Cầu (`REQ-01` – `REQ-27`)

### 2.1. Bảng Ma trận RACI chi tiết

| Mã WBS | Mã REQ | Gói công việc (Work Package) / Hạng mục | Trạng thái phạm vi | PM | DS | ML | QA | GVHD | Đầu ra nghiệm thu (Deliverable) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1.1** | — | Lập Tổng quan, Mục tiêu SMART & Danh sách Stakeholders | In-Scope | **A/R** | C | C | R | I | `01_tong_quan_va_muc_tieu.md` |
| **1.2** | — | Xây dựng Tuyên bố phạm vi (In-Scope / Out-of-Scope) | In-Scope | **A** | R | R | C | C | `02_tuyen_bo_pham_vi.md` |
| **1.3** | — | Phân rã WBS 3 cấp & Từ điển WBS | In-Scope | **A** | C | C | R | I | `03_wbs_phan_ra_cong_viec.md` |
| **1.4** | — | Lập Ma trận RACI & Quy trình kiểm soát phạm vi | In-Scope | **A/R** | C | C | C | I | `04_raci_va_kiem_soat_pham_vi.md` |
| **2.1** | `REQ-01` | Thu thập và lọc dữ liệu Giải tích một biến (`train`/`val`/`test`) | In-Scope | I | **A/R** | C | C | I | Tập dữ liệu chuẩn hóa 2.000–5.000+ mẫu |
| **2.2** | `REQ-02` | Chuẩn hóa định dạng bài toán và đáp án LaTeX (`\boxed{...}`) | In-Scope | I | **A/R** | C | R | — | Script chuẩn hóa & tỷ lệ parse > 95% |
| **2.3** | `REQ-03` | Xây dựng bộ sinh bài toán Giải tích tự động bằng SymPy | In-Scope | I | **A/R** | C | C | — | Generator tạo $\ge 3.000$ mẫu không trùng test |
| **2.4** | `REQ-04` | Biên soạn & hiệu đính tập kiểm thử song ngữ Anh–Việt | Dự phòng / Mở rộng | C | **A/R** | I | R | C | Tập test tiếng Việt $\ge 200$ bài đã hiệu đính |
| **2.5** | `REQ-05` | Mở rộng dữ liệu Giải tích nhiều biến nâng cao & PTVP cấp cao | Ngoài phạm vi *(CR)* | **A** | C | I | — | C | *Chỉ kích hoạt nếu có Change Request được duyệt* |
| **2.6** | `REQ-06` | Hỗ trợ đầu vào hình ảnh công thức toán (OCR / Multimodal) | Ngoài phạm vi *(CR)* | **A** | C | I | C | — | *Chỉ kích hoạt nếu có Change Request được duyệt* |
| **3.1** | `REQ-07` | Xây dựng module chuyển đổi LaTeX sang biểu thức SymPy | In-Scope | I | **A/R** | C | R | — | Parser `latex2sympy` + bộ unit test đạt chuẩn |
| **3.2** | `REQ-08` | Xây dựng bộ kiểm chứng tương đương ký hiệu (Symbolic Verifier) | In-Scope | C | **A/R** | C | R | I | Verifier xử lý biểu thức tương đương & số học |
| **3.3** | `REQ-09` | Thiết kế giao diện gọi công cụ SymPy cho LLM (Tool-use) | In-Scope | I | R | **A/R** | C | — | Chuẩn `<sympy>` / JSON tool call & parser gọi hàm |
| **3.4** | `REQ-10` | Triển khai cơ chế cô lập Sandbox và giới hạn tài nguyên | In-Scope | C | **A/R** | C | R | — | Tiến trình sandbox có timeout (2–5s) & chặn OS |
| **3.5** | `REQ-11` | Tích hợp bộ chứng minh định lý hình thức Lean 4 | Ngoài phạm vi *(Won't)* | **A** | C | C | — | I | *Không thực hiện trong phạm vi đồ án hiện tại* |
| **4.1** | `REQ-12` | Thiết lập mô hình nền (Baseline LLM 3B–7B) & đánh giá Zero-shot/CoT | In-Scope | I | I | **A/R** | R | I | Cấu hình inference & bảng điểm Baseline |
| **4.2** | `REQ-13` | Huấn luyện Cold-start SFT (LoRA/QLoRA) định dạng gọi công cụ | In-Scope | I | C | **A/R** | C | — | Checkpoint SFT tuân thủ gọi tool > 90% |
| **4.3** | `REQ-14` | Thiết kế hàm phần thưởng đa thành phần (Outcome + Format/Tool) | In-Scope | C | R | **A/R** | C | C | Module Reward Function chạy ổn định theo batch |
| **4.4** | `REQ-15` | Triển khai quy trình huấn luyện RLVR (GRPO/PPO) với SymPy Verifier | In-Scope | C | C | **A/R** | I | C | Pipeline RL hội tụ ổn định & checkpoint tốt nhất |
| **4.5** | `REQ-16` | Huấn luyện/tích hợp Process Reward Model (PRM) | Ngoài phạm vi *(CR)* | **A** | I | C | — | C | *Chỉ xem xét khi RLVR lõi (`REQ-15`) vượt tiến độ* |
| **4.6** | `REQ-17` | Học tăng cường đa lượt tương tác công cụ (Multi-turn Tool RL) | Dự phòng / Mở rộng | C | R | **A/R** | C | I | Mô hình tự sửa lỗi cú pháp/tính toán trong $N$ lượt |
| **4.7** | `REQ-18` | Tiền huấn luyện LLM từ đầu (Pre-training from scratch) | Ngoài phạm vi *(Won't)* | **A** | — | C | — | I | *Loại trừ do vượt giới hạn hạ tầng GPU và thời gian* |
| **5.1** | `REQ-19` | Xây dựng pipeline đánh giá tự động đa chỉ số (`Pass@1`, `Tool Error`) | In-Scope | I | C | C | **A/R** | I | Script đánh giá xuất JSON/CSV một lệnh |
| **5.2** | `REQ-20` | Thực nghiệm Ablation Study (5 cấu hình đối chứng RL & SymPy) | In-Scope | C | C | R | **A/R** | C | Bảng số liệu định lượng chứng minh hiệu quả |
| **5.3** | `REQ-21` | Phân tích định tính lỗi và nghiên cứu tình huống (Error & Case Analysis) | In-Scope | C | R | R | **A/R** | I | Phân loại lỗi & bộ ví dụ đối chiếu trước/sau RL |
| **6.1** | `REQ-22` | Đảm bảo khả năng tái lập và theo dõi thực nghiệm (Config, Seed, Log) | In-Scope | **A** | R | R | R | I | File YAML/JSON, `requirements.txt`, log W&B/TB |
| **6.2** | `REQ-23` | Xây dựng giao diện Web Demo tương tác (Gradio / Streamlit) | Dự phòng / Mở rộng | C | C | C | **A/R** | I | Web Demo hiển thị LaTeX/KaTeX & lời gọi SymPy |
| **6.3** | `REQ-24` | Đóng gói dịch vụ REST API (FastAPI + Docker) | Ngoài phạm vi *(CR)* | **A** | C | I | C | — | *Chỉ thực hiện nếu Web Demo xong sớm* |
| **6.4** | `REQ-25` | Xây dựng nền tảng SaaS đa người dùng, phân quyền và thanh toán | Ngoài phạm vi *(Won't)* | **A** | — | — | C | I | *Loại trừ khỏi phạm vi nghiên cứu khoa học* |
| **7.1** | `REQ-26` | Soạn thảo tài liệu kỹ thuật và hướng dẫn sử dụng mã nguồn | In-Scope | **A** | R | R | R | I | `README.md`, sơ đồ kiến trúc & hướng dẫn chạy |
| **7.2** | `REQ-27` | Hoàn thiện báo cáo khoa học tổng kết và Slide bảo vệ đồ án | In-Scope | **A/R** | R | R | R | C | Báo cáo tổng kết (PDF/MD) & Slide thuyết trình |

> **Ghi chú ký hiệu trạng thái:**
> - **In-Scope:** Hạng mục lõi bắt buộc hoàn thành để đạt mục tiêu đề tài.
> - **Dự phòng / Mở rộng:** Hạng mục có giá trị gia tăng (như `REQ-04`, `REQ-17`, `REQ-23`), thực hiện sau khi các hạng mục lõi ổn định hoặc theo quyết định tại mốc Milestone Review.
> - **Ngoài phạm vi (CR / Won't):** Không thực hiện trong baseline hiện tại; mọi đề xuất đưa vào triển khai bắt buộc phải đi qua quy trình Change Request ở Phần 4.

### 2.2. Bảng tổng hợp phân bổ tải trách nhiệm theo vai trò (Scope Load Balance)

Thống kê trên **24 gói công việc In-Scope & Dự phòng/Mở rộng** (loại trừ 7 hạng mục đang ở trạng thái Ngoài phạm vi `CR`/`Won't`):

| Vai trò | Số lần giữ `A` | Số lần giữ `R` (bao gồm `A/R`) | Số lần tham vấn (`C`) | Trọng tâm trách nhiệm chính |
| :--- | :---: | :---: | :---: | :--- |
| **PM** (Nhóm trưởng) | 7 | 3 | 9 | Quản trị phạm vi, tái lập, tài liệu tổng hợp & báo cáo cuối kỳ |
| **DS** (Dữ liệu & SymPy) | 7 | 15 | 8 | Dữ liệu Giải tích, chuẩn hóa LaTeX, Verifier & Sandbox |
| **ML** (LLM & RLVR) | 6 | 12 | 11 | Baseline, SFT, Reward Function & huấn luyện RL (GRPO/PPO) |
| **QA** (Đánh giá & Demo) | 4 | 15 | 8 | Đánh giá tự động, Ablation, phân tích lỗi & Web Demo |

---

## Phần 3. Cơ Chế Kiểm Soát Phạm Vi (Scope Control) và Ngăn Ngừa Scope Creep

Kiểm soát phạm vi (Control Scope) là quá trình giám sát trạng thái phạm vi của dự án và quản lý các thay đổi đối với **Đường cơ sở phạm vi (Scope Baseline)**.

### 3.1. Đường cơ sở phạm vi (Scope Baseline)

Mọi hoạt động kiểm tra, đánh giá và nghiệm thu trong dự án đều đối chiếu với bộ 3 tài liệu gốc đã được nhóm thống nhất:
1. **Tuyên bố phạm vi (`02_tuyen_bo_pham_vi.md`):** Xác định rõ danh mục bàn giao, tiêu chí nghiệm thu và ranh giới In-Scope / Out-of-Scope.
2. **Cấu trúc phân rã công việc (`03_wbs_phan_ra_cong_viec.md`):** Toàn bộ các gói công việc cấp 3 được phép thực hiện.
3. **Ma trận RACI (`04_raci_va_kiem_soat_pham_vi.md`):** Xác định rõ người thực hiện (`R`) và người duyệt (`A`) cho từng gói công việc.

### 3.2. Hoạt động giám sát phạm vi định kỳ

- **Kiểm tra theo mốc tuần (Weekly Sync & Git Check):**
  - Rà soát các commit/PR trên nhánh `nhom10-66httt2` và các module mã nguồn thử nghiệm để đảm bảo **không có công việc "làm thêm không phép"** (Gold Plating) tiêu tốn tài nguyên GPU hoặc thời gian của hạng mục lõi.
- **Nghiệm thu theo cổng mốc (Milestone Gate Review):**
  - *Mốc 1 (Kết thúc Nhóm A & B):* Chỉ chuyển sang huấn luyện RL (`REQ-15`) khi bộ kiểm chứng SymPy (`REQ-08`) và Sandbox (`REQ-10`) đã vượt qua unit test, tránh trường hợp lỗi verifier làm hỏng toàn bộ quá trình RL.
  - *Mốc 2 (Kết thúc Nhóm C):* Chỉ mở rộng sang `REQ-17` (Multi-turn RL) hoặc `REQ-04` (Test tiếng Việt) khi mô hình RLVR đơn lượt (`REQ-15`) đã hội tụ và cho kết quả vượt Baseline (`REQ-12`).
  - *Mốc 3 (Kết thúc Nhóm D, E, F):* Đóng băng mã nguồn (Code Freeze) trước hạn nộp ít nhất 1 tuần để hoàn thiện Ablation Study (`REQ-20`), phân tích lỗi (`REQ-21`) và báo cáo (`REQ-27`).

### 3.3. Danh mục kiểm soát ranh giới dễ phát sinh Scope Creep

Với đặc thù đề tài nghiên cứu AI/LLM, nhóm thiết lập quy tắc kiểm soát cứng đối với các hạng mục dễ gây phình phạm vi dưới đây:

| Hạng mục dễ phát sinh | Nguy cơ nếu tự ý thêm vào | Quy tắc kiểm soát áp dụng |
| :--- | :--- | :--- |
| **`REQ-05`** (Giải tích nhiều biến nâng cao & PTVP cấp cao) | Bộ parser LaTeX–SymPy hiện tại dễ lỗi ở ký hiệu đa biến/tích phân bội, làm sai lệch reward của RL. | Giới hạn tập dữ liệu lõi ở **Giải tích một biến** (`REQ-01`). Chỉ mở rộng nếu tạo được verifier riêng đạt độ chính xác > 95%. |
| **`REQ-06`** (OCR / Multimodal ảnh đề bài) | Cần thêm mô hình VLM/OCR riêng, tốn VRAM và lệch trọng tâm nghiên cứu từ *RL + Symbolic Reasoning* sang *Computer Vision*. | Cấm tự ý tích hợp vào pipeline huấn luyện. Chỉ giữ đầu vào văn bản/LaTeX. |
| **`REQ-11`** (Tích hợp Lean 4) | Đường cong học tập cao, môi trường biên dịch nặng, không tương thích trực tiếp với quy trình SymPy Verifier. | Giữ cố định ở trạng thái **Out-of-Scope (Won't)** trong kỳ đồ án này. |
| **`REQ-16`** (Process Reward Model - PRM) | Cần gán nhãn từng bước suy luận (rất tốn công) và tốn gấp đôi bộ nhớ GPU khi huấn luyện RL. | Chỉ sử dụng Outcome + Format/Tool Reward (`REQ-14`) làm mặc định; PRM phải qua Change Request cấp lớn. |
| **`REQ-18`** (Pre-training LLM từ đầu) | Bất khả thi về tài nguyên tính toán và dữ liệu đối với nhóm sinh viên. | Loại bỏ tuyệt đối (**Out-of-Scope**). Sử dụng LLM mã nguồn mở 3B–7B làm nền (`REQ-12`). |
| **`REQ-24`, `REQ-25`** (Docker API & Nền tảng SaaS) | Biến đề tài NCKH thành dự án phát triển phần mềm thương mại, phân tán nhân lực khỏi thực nghiệm Ablation Study. | Chỉ dừng ở mức Web Demo nội bộ nhẹ (`REQ-23`) nếu còn thời gian; tuyệt đối không làm SaaS (`REQ-25`). |

---

## Phần 4. Quy Trình Quản Lý Thay Đổi Phạm Vi (Change Control Process)

Mọi đề xuất thêm mới, loại bỏ hoặc điều chỉnh đáng kể yêu cầu kỹ thuật (ví dụ: đổi kích thước mô hình nền từ 7B lên 14B+, thay đổi thuật toán RL, mở rộng dữ liệu sang mảng mới, hoặc cắt giảm hạng mục) đều phải tuân thủ quy trình 6 bước dưới đây.

### 4.1. Sơ đồ luồng quy trình xử lý Yêu cầu thay đổi (Change Request)

```mermaid
flowchart TD
    A["1. Phát sinh nhu cầu thay đổi<br/>(Người đề xuất điền Phiếu CR)"] --> B["2. Tiếp nhận & Phân loại CR<br/>(PM ghi nhận vào Change Log)"]
    B --> C["3. Đánh giá tác động đa chiều<br/>(Phạm vi, Tiến độ, GPU/VRAM, Verifier)"]
    C --> D{"4. Thẩm định & Phê duyệt<br/>(Hội đồng CCB nhóm / GVHD)"}
    D -- "Từ chối (Rejected)" --> E["Ghi lý do từ chối vào Change Log<br/>& Giữ nguyên Scope Baseline"]
    D -- "Hoãn lại (Deferred)" --> F["Đưa vào danh sách dự phòng<br/>cho giai đoạn sau nếu dư thời gian"]
    D -- "Chấp thuận (Approved)" --> G["5. Cập nhật Scope Baseline<br/>(02_tuyen_bo, 03_wbs, 04_raci)"]
    G --> H["6. Triển khai, Kiểm thử & Đóng CR<br/>(Thông báo tới toàn bộ thành viên)"]
```

### 4.2. Phân cấp thẩm quyền phê duyệt (Change Control Board - CCB)

| Mức độ thay đổi | Tiêu chí nhận diện | Người đánh giá | Người có thẩm quyền phê duyệt |
| :--- | :--- | :--- | :--- |
| **Mức 1 — Thay đổi nhỏ (Minor)** | Không làm thay đổi mục tiêu SMART, không thêm/bớt `REQ`, thời gian trễ $\le 2$ ngày, không phát sinh thêm chi phí GPU/hạ tầng (vd: đổi thư viện parser `latex2sympy2` sang `math-verify`, điều chỉnh ngưỡng timeout sandbox). | Vai trò `A` của gói WBS liên quan | **PM** thống nhất cùng **Vai trò `A`** của gói WBS |
| **Mức 2 — Thay đổi trung bình (Moderate)** | Bổ sung hoặc hoãn hạng mục Dự phòng/Mở rộng (`REQ-04`, `REQ-17`, `REQ-23`, `REQ-24`), hoặc ảnh hưởng tiến độ từ $3$–$7$ ngày, cần điều chuyển nhân lực giữa các thành viên. | **DS + ML + QA** cùng đánh giá tác động | **Biểu quyết CCB nhóm** (PM + đa số thành viên đồng thuận) |
| **Mức 3 — Thay đổi lớn (Major)** | Thay đổi mục tiêu nghiên cứu cốt lõi, cắt bỏ hạng mục In-Scope bắt buộc (như bỏ RLVR `REQ-15` hoặc bỏ SymPy `REQ-09`), hoặc kích hoạt hạng mục Ngoài phạm vi (`REQ-05`, `REQ-06`, `REQ-16`). | Toàn bộ nhóm | **PM + CCB nhóm**, bắt buộc **tham vấn & có sự đồng ý của GVHD** |

### 4.3. Tiêu chí đánh giá tác động (Impact Assessment Criteria)

Khi đánh giá một Change Request (CR), nhóm bắt buộc trả lời đủ 4 khía cạnh sau:
1. **Tác động đến chất lượng mô hình & Verifier:** Thay đổi có làm giảm độ tin cậy của bộ kiểm chứng SymPy (`REQ-08`) hoặc gây ra *reward hacking* trong `REQ-14` hay không?
2. **Tác động đến tài nguyên tính toán (Compute/VRAM):** Thời gian huấn luyện SFT/RL tăng thêm bao nhiêu giờ GPU? Có vượt quá giới hạn VRAM/hạn mức Colab/Kaggle/Server hiện có không?
3. **Tác động đến tiến độ (Schedule):** Ảnh hưởng bao nhiêu ngày tới đường găng (Critical Path) và mốc báo cáo `REQ-27`? Nếu thêm hạng mục mới, cần chỉ rõ hạng mục nào sẽ được cắt giảm/hoãn lại để bù trừ (*Trade-off*).
4. **Tác động chéo giữa các thành viên:** Cần cập nhật những tệp tài liệu hay module mã nguồn nào? Thành viên nào phải điều chỉnh kế hoạch làm việc?

### 4.4. Biểu mẫu Yêu cầu thay đổi phạm vi (Change Request Form)

Mỗi đề xuất thay đổi cần được lập theo mẫu chuẩn sau (lưu trong thư mục tài liệu quản lý dự án hoặc Issue trên GitHub):

```markdown
### PHIẾU YÊU CẦU THAY ĐỔI PHẠM VI (CHANGE REQUEST)
- **Mã CR:** CR-XXX
- **Ngày đề xuất:** YYYY-MM-DD
- **Người đề xuất:** [Họ tên - Vai trò]
- **Hạng mục / WBS / REQ bị ảnh hưởng:** [VD: WBS 4.6 / REQ-17]
- **Phân loại mức độ:** [Nhỏ / Trung bình / Lớn]

**1. Mô tả thay đổi đề xuất:**
(Nêu rõ trạng thái hiện tại và nội dung đề xuất thay đổi.)

**2. Lý do / Bối cảnh phát sinh:**
(Vì sao cần thay đổi? Dựa trên kết quả thực nghiệm, lỗi kỹ thuật hay giới hạn tài nguyên nào?)

**3. Đánh giá tác động (Impact Analysis):**
- **Phạm vi & Sản phẩm bàn giao:** ...
- **Tiến độ dự kiến (+/- ngày):** ...
- **Hạ tầng / Tài nguyên GPU:** ...
- **Rủi ro đi kèm & Phương án bù trừ (Trade-off):** ...

**4. Quyết định phê duyệt:**
- **Trạng thái:** [Chấp thuận / Từ chối / Hoãn lại]
- **Người phê duyệt:** [PM / CCB / Tham vấn GVHD]
- **Ngày quyết định:** YYYY-MM-DD
- **Ghi chú / Điều kiện thực hiện:** ...
```

#### Ví dụ minh họa điền Phiếu CR thực tế cho đề tài

> - **Mã CR:** `CR-001` *(Ví dụ minh họa)*
> - **Người đề xuất:** Thành viên 3 (`ML`)
> - **Hạng mục bị ảnh hưởng:** `WBS 4.6` (`REQ-17`: Multi-turn Tool-integrated RL) & `WBS 6.3` (`REQ-24`: FastAPI + Docker)
> - **Phân loại:** Trung bình (Moderate)
> - **Mô tả & Lý do:** Sau khi hoàn thành `REQ-15` (RLVR đơn lượt), mô hình vẫn gặp khoảng 12% lỗi cú pháp SymPy ở lượt gọi đầu tiên. Đề xuất kích hoạt `REQ-17` (tối đa $N=3$ lượt tự sửa lỗi) để cải thiện `Pass@1`, đồng thời **giữ nguyên trạng thái hoãn** đối với `REQ-24` (Docker REST API) để dồn toàn bộ GPU và thời gian cho thực nghiệm Ablation Study (`REQ-20`).
> - **Tác động:** Tăng thời gian huấn luyện RL thêm ~3 ngày nhưng nằm trong quỹ thời gian dự phòng trước Code Freeze; không phát sinh thêm chi phí phần cứng vì tái sử dụng pipeline GRPO hiện có.
> - **Quyết định:** **Chấp thuận** bởi CCB nhóm; cập nhật trạng thái `REQ-17` thành *In-Scope* và cập nhật lịch chạy `REQ-20`.

---

## Phần 5. Nhật Ký Theo Dõi Thay Đổi Phạm Vi (Scope Change Log)

Bảng dưới đây ghi nhận toàn bộ các yêu cầu thay đổi phạm vi phát sinh trong suốt vòng đời dự án:

| Mã CR | Ngày đề xuất | Người đề xuất | WBS / REQ liên quan | Tóm tắt nội dung thay đổi | Mức độ | Trạng thái | Người duyệt | Ngày cập nhật Baseline |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| `CR-000` | `YYYY-MM-DD` | PM | Toàn bộ `REQ-01`–`REQ-27` | Chốt đường cơ sở phạm vi (Scope Baseline) phiên bản 1.0 cho Nhiệm vụ 01 | Khởi tạo | Đã duyệt | CCB Nhóm | `YYYY-MM-DD` |
| `CR-001` | — | — | — | *(Ghi nhận khi có yêu cầu thay đổi thực tế phát sinh)* | — | — | — | — |
