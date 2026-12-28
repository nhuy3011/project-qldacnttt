# 02. Tuyên Bố Phạm Vi Dự Án (Project Scope Statement)

- **Nhóm thực hiện:** `nhom10-66httt2` — Lớp `66HTTT2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH (Tiếng Việt):** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu
- **Tên đề tài NCKH (Tiếng Anh):** *Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*
- **Thời gian thực hiện dự kiến:** 12 tuần (`Mốc 0` → `Mốc 1` → `Mốc 2` → `Mốc 3 / Code Freeze` → `Bảo vệ Tuần 12`)
- **Hạ tầng tính toán mục tiêu:** 1–2 GPU nghiên cứu (VRAM 24GB–80GB)
- **Đường cơ sở phạm vi:** Scope Baseline v1.0 (`CR-000`)
- **Bộ tài liệu phạm vi đồng bộ:**
  - [danhsachnhom.md](../../../danhsachnhom.md) (Danh sách 5 thành viên, mã sinh viên và vai trò)
  - [01_tong_quan_va_muc_tieu.md](01_tong_quan_va_muc_tieu.md) (Tổng quan bài toán, Mục tiêu SMART `OBJ-01`–`OBJ-04` & Stakeholders)
  - [03_wbs_phan_ra_cong_viec.md](03_wbs_phan_ra_cong_viec.md) (Cây WBS 3 cấp — 31 gói công việc & Từ điển WBS)
  - [04_raci_va_kiem_soat_pham_vi.md](04_raci_va_kiem_soat_pham_vi.md) (Ma trận RACI `REQ-01`–`REQ-27` & Quy trình Change Control)

---

## Phần 1. Tóm Tắt Phạm Vi Bài Toán & Định Hướng Giải Pháp

Các Mô hình ngôn ngữ lớn (LLM) sinh lời giải thuần túy theo xác suất thường gặp hai hạn chế lớn khi giải bài toán **Giải tích một biến** nhiều bước: **ảo giác tính toán** (*Calculation Hallucination*) ở các phép biến đổi biểu thức và **sai số tích lũy** (*Error Accumulation*) qua chuỗi suy luận dài; trong khi tinh chỉnh có giám sát truyền thống (SFT) chỉ giúp mô hình bắt chước văn phong mà thiếu tín hiệu phản hồi về tính đúng đắn toán học.

Dự án giải quyết bài toán trên bằng kiến trúc kết hợp **Học tăng cường với phần thưởng kiểm chứng được (RLVR — *Reinforcement Learning with Verifiable Rewards*)** và **Tính toán ký hiệu (*Symbolic Computation*)** qua thư viện **SymPy**, trong đó SymPy đảm nhiệm vai trò kép:

1. **Công cụ thực thi trong lúc suy luận (*Symbolic Tool*):** Cho phép LLM mã nguồn mở cỡ vừa (**3B–7B tham số**, tinh chỉnh bằng **LoRA/QLoRA**) sinh lời gọi công cụ theo chuẩn định dạng (`<sympy>` / JSON tool call) và thực thi trong môi trường **Sandbox cô lập** (*timeout* 2–5 giây).
2. **Bộ kiểm chứng phần thưởng (*Symbolic Verifier*):** Sử dụng bộ chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$ (`latex2sympy2` / `math-verify`) để chuẩn hóa biểu thức, kiểm tra **tương đương toán học** và cấp tín hiệu thưởng tin cậy (**Outcome Reward + Format/Tool Reward**) cho thuật toán **GRPO / PPO**.

---

## Phần 2. Phân Định Phạm Vi Dự Án (Scope Boundary)

Theo `03_wbs_phan_ra_cong_viec.md` và `04_raci_va_kiem_soat_pham_vi.md`, phạm vi dự án được phân tách tường minh thành **3 vùng ranh giới** để phòng ngừa *Scope Creep*:

### 2.1. Trong Phạm Vi Lõi (`[LÕI]` / In-Scope — 21 gói WBS bắt buộc)

**Cấu thành 21 gói lõi:** 4 gói khởi tạo và quản trị phạm vi (`1.1`–`1.4`, không gán mã REQ kỹ thuật) + 17 gói kỹ thuật thuộc `REQ-01`–`REQ-27`. Các gói `1.1`–`1.4` bàn giao bộ tài liệu phạm vi `01`–`04`, chốt tại Mốc 0; không tính thành sản phẩm kỹ thuật bổ sung ngoài `D1`–`D6`.

1. **Phạm vi kiến thức toán Giải tích một biến (mức THPT nâng cao & Đại học năm nhất):**
   - Giới hạn hàm số và tính liên tục (*Limits & Continuity*).
   - Đạo hàm, vi phân và ứng dụng đạo hàm (cực trị, tính đơn điệu, quy tắc L'Hôpital).
   - Tích phân bất định, tích phân xác định và các ứng dụng cơ bản (diện tích, thể tích đơn giản).
   - Chuỗi số cơ bản và phương trình vi phân cấp 1 đơn giản.
2. **Ngôn ngữ và chuẩn hóa dữ liệu (`D1` — `REQ-01` đến `REQ-03`):**
   - Đầu vào dạng văn bản kết hợp công thức **LaTeX**; lấy **tiếng Anh học thuật** làm ngôn ngữ chuẩn chính để tương thích với các bộ dữ liệu và mô hình nền hiện có.
   - Bộ dữ liệu chuẩn hóa **2.000–5.000+ mẫu** (chia `train`/`val`/`test` không *data leakage*, đáp án đặt trong `\boxed{...}`, tỷ lệ parse `> 95%`, tập `test` hợp lệ **100%**) kết hợp **bộ sinh bài toán tự động bằng SymPy** ($\ge 3.000$ mẫu sạch không trùng tập `test`).
3. **Cầu nối Tính toán ký hiệu & Sandbox an toàn (`D2` — `REQ-07` đến `REQ-10`):**
   - Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$ (`latex2sympy2` / `math-verify`).
   - Bộ kiểm chứng tương đương ký hiệu (*Symbolic Verifier*) kết hợp rút gọn đại số và kiểm tra số học, hạn chế *false negative* (ví dụ nhận diện `\frac{1}{2}x \equiv \frac{x}{2}`).
   - Chuẩn giao diện Tool-use (`<sympy>` / JSON tool call) và tiến trình **Sandbox cô lập** với *timeout* **2–5 giây**, giới hạn bộ nhớ, chặn truy cập OS/mạng/file.
4. **Mô hình nền, Cold-start SFT & Huấn luyện RLVR (`D3` — `REQ-12` đến `REQ-15`):**
   - Chọn mô hình LLM mã nguồn mở **3B–7B tham số** (`Qwen2.5-Math` / `Llama-3`) đánh giá Baseline Zero-shot/CoT.
   - Thực hiện **Cold-start SFT** bằng **LoRA/QLoRA** đạt tỷ lệ tuân thủ định dạng gọi công cụ **> 90%**.
   - Thiết kế hàm phần thưởng đa thành phần (*Outcome + Format/Tool*, chống *reward hacking*) và huấn luyện **RLVR (GRPO/PPO)** trên `PyTorch` / `HuggingFace` / `TRL` / `veRL` với *gradient checkpointing* trên 1–2 GPU.
5. **Đánh giá thực nghiệm, Tái lập & Hồ sơ bảo vệ (`D4`, `D5`, `D6` — `REQ-19` đến `REQ-22`, `REQ-26`, `REQ-27`):**
   - Pipeline đánh giá tự động xuất JSON/CSV một lệnh (`Pass@1`, tỷ lệ lỗi gọi tool, tỷ lệ timeout Sandbox).
   - **Ablation Study gồm 5 cấu hình đối chứng** (Baseline, SFT, RL không tool, các biến thể RLVR + SymPy) và **Phân tích định tính lỗi & *case study*** trước/sau RL.
   - Quản trị cấu hình YAML/JSON, *random seed*, `requirements.txt`, log W&B/TensorBoard, `README.md`, Báo cáo NCKH tổng kết và Slide bảo vệ.

### 2.2. Phạm Vi Dự Phòng / Mở Rộng Có Điều Kiện (`[DỰ PHÒNG]` — 3 gói WBS)

Các hạng mục dưới đây mang tính giá trị gia tăng, **không** đưa vào đường cơ sở bắt buộc trước Mốc 2; chỉ xem xét kích hoạt sau **Mốc 2 (Tuần 8)** thông qua **Change Request Mức 2** khi RLVR đơn lượt (`REQ-15`) đã hội tụ và còn dư quỹ thời gian/GPU:

| Mã WBS | Mã REQ | Tên hạng mục dự phòng | Điều kiện kích hoạt tại Mốc 2 |
| :-: | :-: | :--- | :--- |
| `2.4` | `REQ-04` | Tập kiểm thử song ngữ Anh–Việt ($\ge 200$ bài đã hiệu đính) | Kích hoạt khi `4.4` đạt KPI sớm và còn quỹ giờ của mảng Dữ liệu & QA. |
| `4.6` | `REQ-17` | Học tăng cường đa lượt tương tác công cụ (*Multi-turn Tool RL*, tối đa $N$ lượt) | Ưu tiên kích hoạt nếu RLVR đơn lượt còn lỗi cú pháp lượt đầu khiến `Pass@1` chưa đạt ngưỡng `+10%–15%`. |
| `6.2` | `REQ-23` | Giao diện Web Demo nội bộ nhẹ (Gradio / Streamlit hiển thị LaTeX & lời gọi SymPy) | Chỉ triển khai nếu không kích hoạt đồng thời cả `REQ-04` và `REQ-17`. |

Gói `6.2` là đầu ra demo nội bộ dự phòng, không phải Deliverable bắt buộc trong `D1`–`D6`. Không thay đổi mốc nghiệm thu lõi của `D1`/`D3` khi chưa có CR được duyệt.

### 2.3. Ngoài Phạm Vi (`[NGOÀI PV]` / Out-of-Scope — 7 gói loại trừ)

Để đảm bảo tính khả thi trong 12 tuần với 5 thành viên và 1–2 GPU, dự án **loại trừ khỏi baseline hiện tại** các nội dung sau. Hạng mục `CR` chỉ được xem xét theo cấp thẩm quyền nêu trong bảng và quy trình tại mục 4.2 của `04_raci_va_kiem_soat_pham_vi.md`; hạng mục `Won't` không triển khai trong kỳ dự án 12 tuần:

| STT | Hạng mục ngoài phạm vi | Mã WBS / REQ | Phân loại kiểm soát | Lý do loại trừ |
| :-: | :--- | :---: | :---: | :--- |
| 1 | **Tiền huấn luyện LLM từ đầu** (*Pre-training from scratch*) | `4.7` / `REQ-18` | `Won't` | Bất khả thi về dữ liệu nghìn tỷ token và giới hạn 1–2 GPU (24GB–80GB). |
| 2 | **Các phân môn toán ngoài Giải tích cơ sở & Giải tích nhiều biến nâng cao / PTVP cấp cao** *(Hình học trực quan, Tổ hợp–Xác suất nâng cao, Lý thuyết số, Đại số trừu tượng, Giải tích hàm/phức)* | `2.5` / `REQ-05` | `CR` *(Mức 3)* | Dễ phát sinh lỗi parser $\text{LaTeX} \leftrightarrow \text{SymPy}$ ở ký hiệu đa biến/tích phân bội, làm nhiễu tín hiệu reward RL. |
| 3 | **Chứng minh định lý hình thức** (*Formal Theorem Proving* bằng Lean 4, Coq, Isabelle) | `3.5` / `REQ-11` | `Won't` | Khác hoàn toàn kiến trúc SymPy Verifier, môi trường biên dịch nặng và lệch trọng tâm nghiên cứu. |
| 4 | **Đầu vào đa phương thức** (*OCR / Multimodal / Audio* từ ảnh chụp, PDF scan, chữ viết tay, giọng nói) | `2.6` / `REQ-06` | `CR` *(Mức 3)* | Cần thêm mô hình VLM/OCR tốn VRAM, làm phân tán trọng tâm khỏi lập luận Giải tích. |
| 5 | **Huấn luyện/tích hợp Process Reward Model (`PRM`)** | `4.5` / `REQ-16` | `CR` *(Mức 3)* | Đòi hỏi bộ nhãn từng bước suy luận và tăng mạnh tiêu thụ VRAM khi huấn luyện RL. |
| 6 | **Đóng gói dịch vụ REST API (`FastAPI + Docker`)** | `6.3` / `REQ-24` | `CR` *(Mức 2)* | Tránh phân tán nguồn lực kỹ thuật khỏi thực nghiệm Ablation Study (`D4`). |
| 7 | **Sản phẩm thương mại quy mô lớn** *(Nền tảng SaaS đa người dùng, phân quyền lớp học, thanh toán, hạ tầng phân tán công nghiệp)* | `6.4` / `REQ-25` | `Won't` | Thuộc phạm vi thương mại hóa, nằm ngoài mục tiêu đồ án NCKH học thuật 12 tuần. |

---

## Phần 3. Danh Mục Sản Phẩm Bàn Giao & Tiêu Chí Nghiệm Thu (Deliverables & Acceptance Criteria)

| Mã SP | Sản phẩm bàn giao (*Deliverable*) | Gói WBS đóng góp & Người giữ `A` | Mô tả chi tiết đầu ra | Tiêu chí nghiệm thu (*Acceptance Criteria*) | Thời hạn nghiệm thu |
| :-: | :--- | :--- | :--- | :--- | :---: |
| **D1** | **Bộ dữ liệu Giải tích chuẩn hóa** | `2.1`, `2.2`, `2.3` *(và `2.4` nếu kích hoạt)*<br>**`A`:** Ngô Thị Thanh Vân | Tập dữ liệu huấn luyện/kiểm thử (`train`/`val`/`test`) và bộ sinh dữ liệu SymPy theo 4 chủ đề Giải tích một biến, định dạng LaTeX `\boxed{...}`. | - Đạt **2.000–5.000+ mẫu** chuẩn hóa và **$\ge 3.000$ mẫu** từ generator SymPy (không trùng `test`).<br>- Phân tách `train`/`val`/`test` không rò rỉ dữ liệu (*data leakage*).<br>- Tỷ lệ parse LaTeX đạt **> 95%** toàn tập và **100% hợp lệ** trên tập `test`. | **Mốc 1**<br>(Cuối Tuần 4, phần lõi); `2.4` nếu được duyệt thực hiện Tuần 9–10 |
| **D2** | **Cầu nối Tính toán ký hiệu & Sandbox SymPy** | `3.1`, `3.2`, `3.3`, `3.4`<br>**`A`:** Lê Việt Du | Module chuyển đổi $\text{LaTeX} \rightarrow \text{SymPy}$, *Symbolic Verifier*, chuẩn giao diện Tool-use (`<sympy>` / JSON) và Sandbox thực thi cô lập. | - Vượt qua toàn bộ *unit test* tương đương ký hiệu & số học (xử lý được các biến thể như `\frac{1}{2}x \equiv \frac{x}{2}`), hạn chế *false negative*.<br>- Sandbox khóa *timeout* **2–5 giây**, giới hạn RAM, chặn truy cập OS/mạng/file, không làm treo pipeline khi gặp vòng lặp vô hạn hoặc lỗi cú pháp. | **Mốc 1**<br>(Cuối Tuần 4) |
| **D3** | **Pipeline huấn luyện RLVR & Mô hình sau tinh chỉnh** | `4.1`, `4.2`, `4.3`, `4.4` *(và `4.6` nếu kích hoạt)*<br>**`A`:** Nguyễn Thị Diệu | Cấu hình Baseline 3B–7B, mã nguồn & checkpoint Cold-start SFT, module Reward Function đa thành phần, pipeline RLVR (GRPO/PPO) và adapter/checkpoint tối ưu. | - Cold-start SFT tuân thủ định dạng gọi công cụ **> 90%**.<br>- Reward Function chạy ổn định theo batch, có kiểm soát chống *reward hacking*.<br>- Pipeline RLVR chạy hoàn tất trên **1–2 GPU** không tràn VRAM (OOM), hội tụ ổn định, lưu đủ checkpoint/adapter, cấu hình siêu tham số và *reward logs*. | **Mốc 2**<br>(Cuối Tuần 8, phần lõi); `4.6` nếu được duyệt thực hiện Tuần 9–10 |
| **D4** | **Bộ đánh giá tự động & Kết quả thực nghiệm** | `4.1` (`A`: Diệu), `5.1`, `5.2`, `5.3`<br>**`A`:** Nguyễn Thị Hằng | Script đánh giá tự động đa chỉ số, bảng số liệu Ablation Study (5 cấu hình) và báo cáo phân tích lỗi định tính / *case study*. | - Script chạy bằng một lệnh xuất JSON/CSV cho chỉ số **Pass@1**, tỷ lệ lỗi gọi tool và tỷ lệ timeout Sandbox.<br>- Đủ **5 cấu hình Ablation Study** theo từng chủ đề Giải tích kèm phân tích lỗi trước/sau RL.<br>- Mô hình **RL + Tính toán ký hiệu** đạt **Pass@1 cao hơn Baseline tối thiểu +10% đến +15%** trên tập kiểm thử Giải tích. | **Mốc 3**<br>(Cuối Tuần 11) |
| **D5** | **Báo cáo NCKH & Tài liệu hướng dẫn tái lập** | `6.1`, `7.1`, `7.2`<br>**`A`:** Nguyễn Thị Như Ý | Hệ thống cấu hình tái lập (YAML/JSON, seed, `requirements.txt`, log W&B/TB), `README.md`, sơ đồ kiến trúc và Báo cáo tổng kết NCKH (PDF/MD). | - Báo cáo trình bày đầy đủ cơ sở lý thuyết, kiến trúc RLVR + SymPy, kết quả thực nghiệm và hạn chế.<br>- Người đánh giá có thể cài đặt môi trường và chạy tái lập quy trình đánh giá dựa trên `README.md` và cấu hình đi kèm.<br>- Đóng băng mã nguồn (**Code Freeze**) tại cuối Tuần 11. | **Mốc 3**<br>(Tuần 11) → Hoàn chỉnh **Tuần 12** |
| **D6** | **Slide bảo vệ đồ án** | `7.2`<br>**`A`:** Nguyễn Thị Như Ý | Bộ slide thuyết trình tóm tắt bài toán, kiến trúc giải pháp, thực nghiệm Ablation, phân tích lỗi và hướng phát triển. | - Cấu trúc khoa học mạch lạc, sẵn sàng trình bày và phản biện.<br>- Mọi bảng biểu, số liệu trên Slide **đồng nhất 100%** với Kết quả thực nghiệm (`D4`) và Báo cáo (`D5`). | **Tuần 12**<br>(Bảo vệ) |

---

## Phần 4. Các Giả Định (Assumptions) và Ràng Buộc (Constraints)

### 4.1. Các Giả Định (Assumptions)

1. **Khả dụng hạ tầng tính toán:** Cụm **1–2 GPU nghiên cứu (VRAM 24GB–80GB)** duy trì hoạt động ổn định trong các giai đoạn cao điểm (Tuần 3–10); trong trường hợp máy Lab quá tải, nhóm có thể tận dụng tài nguyên dự phòng miễn phí (**Kaggle GPU ~30 giờ/tuần/tài khoản**, Google Colab) kết hợp đồng bộ checkpoint qua Google Drive / HuggingFace Hub.
2. **Tương thích hệ sinh thái mã nguồn mở:** Các mô hình nền (`Qwen2.5-Math` / `Llama-3` 3B–7B) và thư viện lõi (`PyTorch`, `transformers`, `peft`, `trl`/`veRL`, `vllm`, `SymPy`, `latex2sympy2` / `math-verify`) tương thích phiên bản và được cấp phép sử dụng miễn phí cho mục đích NCKH.
3. **Khả năng bổ trợ dữ liệu Giải tích:** Khảo sát ban đầu cho thấy các bộ dữ liệu công khai thiếu chủ đề Giải tích tách biệt đầy đủ (ví dụ `MATH` chỉ có *Precalculus*, `DeepMind Mathematics` thiên về đạo hàm); do đó giả định rằng việc kết hợp dữ liệu công khai đã lọc với **bộ sinh SymPy (`REQ-03`, $\ge 3.000$ mẫu)** đủ độ phủ cho 4 nhóm chủ đề lõi.
4. **Tính ổn định phối hợp nhân sự:** Cả **5 thành viên** duy trì đủ quỹ giờ rảnh cam kết (đã trừ lịch học chính khóa và lịch thi giữa kỳ/cuối kỳ), tham gia họp tuần đều đặn và thực hiện quy trình kiểm soát thay đổi trên nhánh `nhom10-66httt2`.

### 4.2. Các Ràng Buộc (Constraints)

| Nhóm ràng buộc | Nội dung ràng buộc cụ thể | Tác động & Yêu cầu tuân thủ bắt buộc |
| :--- | :--- | :--- |
| **Thời gian (*Time*)** | Đóng khung trong **12 tuần** gắn với 4 cổng kiểm soát (`Mốc 0` Tuần 2, `Mốc 1` Tuần 4, `Mốc 2` Tuần 8, `Mốc 3 / Code Freeze` Tuần 11, Bảo vệ Tuần 12). | Bắt buộc khóa mã nguồn trước hạn nộp $\ge 1$ tuần; mọi thay đổi phạm vi phải qua quy trình Change Request 6 bước (`04_raci`). |
| **Nhân lực (*Resources*)** | Quy mô **5 thành viên** sinh viên (`Ý`, `Vân`, `Du`, `Diệu`, `Hằng`), có sự cố vấn của GVHD Đỗ Oanh Cường. | Phải phân tách luồng làm việc song song (Dữ liệu ↔ SymPy ↔ RLVR ↔ Eval) và có người *backup* cho 2 điểm nghẽn kỹ năng (`SymPy/Sandbox` và `RLVR`). |
| **Phần cứng (*Hardware*)** | Giới hạn **1–2 GPU (VRAM 24GB–80GB)**; 5 laptop cá nhân (RAM 8–16GB) không đủ khả năng fine-tune LLM. | Laptop chỉ dùng cho xử lý dữ liệu, unit test và tài liệu; huấn luyện LLM bắt buộc giới hạn cỡ **3B–7B**, áp dụng **LoRA/QLoRA**, *gradient checkpointing* và *quantization* khi cần. |
| **Công nghệ & An toàn (*Tech & Safety*)** | - Mã Python/SymPy do LLM sinh ra có thể chứa lỗi cú pháp hoặc vòng lặp vô hạn.<br>- Công thức LaTeX có nhiều cách viết tương đương toán học. | - Bắt buộc cô lập thực thi trong **Sandbox** với *timeout* **2–5 giây**, giới hạn bộ nhớ và chặn truy cập OS.<br>- Bắt buộc qua bước chuẩn hóa & kiểm tra tương đương ký hiệu/số học trước khi cấp thưởng RL để tránh *false negative*. |
| **Ngân sách & Bản quyền (*Cost*)** | Dự án NCKH sinh viên không sử dụng ngân sách mua API LLM thương mại trả phí. | Sử dụng 100% mô hình nền, thư viện và bộ công cụ theo dõi mã nguồn mở/miễn phí học thuật (0 VNĐ bản quyền). |
| **Quy chuẩn Git & Học phần** | Thực hiện trên kho Fork và nhánh nhóm `nhom10-66httt2`. | Không commit vào `main`, không sửa tệp gốc ngoài thư mục nhóm, không đẩy tệp trọng số mô hình (`.safetensors`, `.bin`) hay tệp rác lên Git. |

---

## Phần 5. Tiêu Chí Thành Công Tổng Thể (Overall Success Criteria)

Dự án được xác nhận hoàn thành đúng phạm vi khi đạt đồng thời **4 tiêu chí cốt lõi** sau:

1. **Hoàn thiện dữ liệu & Cầu nối ký hiệu tin cậy (`Mốc 1`):** Tập dữ liệu `D1` chia `train`/`val`/`test` không rò rỉ dữ liệu (tỷ lệ parse `> 95%`, tập `test` 100%); Bộ kiểm chứng SymPy và Sandbox (`D2`) vượt qua *unit test*, xử lý đúng biểu thức tương đương và không gây treo pipeline huấn luyện nhờ cơ chế *timeout* 2–5 giây.
2. **Nâng cao rõ rệt năng lực lập luận Giải tích (`Mốc 2` & `Mốc 3`):** Mô hình huấn luyện bằng **RLVR + Tính toán ký hiệu** (`D3`) được chứng minh qua 5 cấu hình Ablation Study (`D4`) đạt độ chính xác **Pass@1 cao hơn mô hình Baseline tối thiểu +10% đến +15%** trên tập kiểm thử Giải tích.
3. **Tính tái lập, minh bạch và toàn vẹn hồ sơ (`Mốc 3` & `Tuần 12`):** Toàn bộ cấu hình, *seed*, nhật ký thực nghiệm, tài liệu hướng dẫn (`D5`) và slide bảo vệ (`D6`) đồng nhất 100% về số liệu, có thể cài đặt và chạy lại quy trình đánh giá để kiểm chứng.
4. **Kiểm soát phạm vi chặt chẽ:** Không phát sinh *Scope Creep* ngoài danh sách đã duyệt trên `Scope Change Log` (`04_raci_va_kiem_soat_pham_vi.md`).
