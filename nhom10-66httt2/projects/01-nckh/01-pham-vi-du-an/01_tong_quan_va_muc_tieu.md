# 01. Tổng Quan Dự Án và Mục Tiêu (Project Overview & SMART Objectives)
- **Tên đề tài NCKH (Tiếng Việt):** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu
- **Tên đề tài NCKH (Tiếng Anh):** *Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*
- **Thời gian thực hiện dự kiến:** 12 tuần (`Mốc 0` → `Mốc 1` → `Mốc 2` → `Mốc 3 / Code Freeze` → `Bảo vệ Tuần 12`)
- **Hạ tầng tính toán mục tiêu:** 1–2 GPU nghiên cứu (VRAM 24GB–80GB)
- **Bộ tài liệu phạm vi liên quan:**
  - `danhsachnhom.md` (Danh sách thành viên và phân công nhiệm vụ)
  - `02_tuyen_bo_pham_vi.md` (Tuyên bố phạm vi dự án — Deliverables `D1`–`D6`)
  - `03_wbs_phan_ra_cong_viec.md` (Cấu trúc phân rã công việc WBS 3 cấp & Từ điển WBS)
  - `04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI & Quy trình kiểm soát phạm vi)
  - `danhsachnhom.md` (Danh sách thành viên, mã sinh viên và phân công nhiệm vụ)
  - `02_tuyen_bo_pham_vi.md` (Tuyên bố phạm vi dự án — In-Scope / Out-of-Scope, Deliverables `D1`–`D6`, Giả định & Ràng buộc)
  - `03_wbs_phan_ra_cong_viec.md` (Cấu trúc phân rã công việc WBS 3 cấp, Từ điển WBS, Phụ thuộc & Milestone Gate)
  - `04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI `REQ-01`–`REQ-27`, Kiểm soát phạm vi & Quy trình Change Control)

---

## Phần 1. Tổng Quan Dự Án và Bài Toán Nghiên Cứu

### 1.1. Bối cảnh và động lực nghiên cứu
### 1.1. Bối cảnh và phạm vi bài toán nghiên cứu

Các Mô hình ngôn ngữ lớn (LLM — *Large Language Models*) đã đạt được nhiều tiến bộ vượt bậc trong các tác vụ xử lý ngôn ngữ tự nhiên, viết mã và lập luận tổng quát. Tuy nhiên, khi giải quyết các bài toán **toán Giải tích** (như Giới hạn, Đạo hàm, Tích phân, Chuỗi số và Phương trình vi phân cấp 1), việc giải toán thuần túy bằng cơ chế sinh token tự hồi quy (autoregressive text generation) vẫn bộc lộ những hạn chế nghiêm trọng về độ chính xác toán học.
Các Mô hình ngôn ngữ lớn (LLM — *Large Language Models*) đã đạt được nhiều tiến bộ vượt bậc trong các tác vụ xử lý ngôn ngữ tự nhiên, viết mã và lập luận tổng quát. Tuy nhiên, khi giải quyết các bài toán **toán Giải tích một biến** (mức THPT nâng cao và Đại học năm nhất, gồm 4 nhóm chủ đề theo `02_tuyen_bo_pham_vi.md`: **Giới hạn & tính liên tục**, **Đạo hàm, vi phân & ứng dụng**, **Tích phân bất định/xác định & ứng dụng cơ bản**, và **Chuỗi số cơ bản & phương trình vi phân cấp 1 đơn giản**), việc giải toán thuần túy bằng cơ chế sinh token tự hồi quy (*autoregressive text generation*) vẫn bộc lộ những hạn chế nghiêm trọng về độ chính xác toán học.

Bên cạnh đó, các phương pháp tinh chỉnh có giám sát truyền thống (**SFT — Supervised Fine-Tuning**) chủ yếu giúp mô hình bắt chước văn phong và cấu trúc lời giải mẫu, nhưng chưa cung cấp cơ chế phản hồi dựa trên tính đúng đắn toán học của kết quả cuối cùng, dẫn đến khả năng tổng quát hóa và tự hiệu chỉnh chiến lược lập luận còn hạn chế.
Bên cạnh đó, các phương pháp tinh chỉnh có giám sát truyền thống (**SFT — *Supervised Fine-Tuning***) chủ yếu giúp mô hình bắt chước văn phong và cấu trúc lời giải mẫu, nhưng chưa cung cấp cơ chế phản hồi dựa trên tính đúng đắn toán học của kết quả cuối cùng, dẫn đến khả năng tổng quát hóa và tự hiệu chỉnh chiến lược lập luận còn hạn chế. Về mặt ngôn ngữ, dự án chọn **tiếng Anh học thuật** làm chuẩn chính để tương thích với các bộ dữ liệu và mô hình nền hiện có (tiếng Việt chỉ xem xét ở mức thử nghiệm mở rộng dự phòng qua `REQ-04`).

### 1.2. Phát biểu bài toán (Problem Statement)

Khi giải toán Giải tích nhiều bước bằng LLM thuần ngôn ngữ (Zero-shot / Chain-of-Thought), mô hình thường gặp hai vấn đề cốt lõi:
Khi giải toán Giải tích nhiều bước bằng LLM thuần ngôn ngữ (*Zero-shot* / *Chain-of-Thought*), mô hình thường gặp hai vấn đề cốt lõi:

1. **Ảo giác tính toán (Calculation Hallucination):** Do bản chất dự đoán token theo phân phối xác suất, LLM dễ thực hiện sai các phép biến đổi đại số, nhầm dấu, áp dụng sai quy tắc đạo hàm/nguyên hàm hoặc biến đổi sai biểu thức ký hiệu phức tạp.
2. **Sai số tích lũy qua nhiều bước (Error Accumulation):** Giải tích đòi hỏi chuỗi suy luận dài và chặt chẽ; chỉ một sai sót nhỏ ở bước trung gian (ví dụ rút gọn phân thức hoặc tính giới hạn thành phần sai) sẽ kéo theo toàn bộ các bước sau sai lệch, làm giảm mạnh tỷ lệ giải đúng chung cuộc (**Pass@1**).
1. **Ảo giác tính toán (*Calculation Hallucination*):** Do bản chất dự đoán token theo phân phối xác suất, LLM dễ thực hiện sai các phép biến đổi đại số, nhầm dấu, áp dụng sai quy tắc đạo hàm/nguyên hàm hoặc biến đổi sai biểu thức ký hiệu phức tạp.
2. **Sai số tích lũy qua nhiều bước (*Error Accumulation*):** Giải tích đòi hỏi chuỗi suy luận dài và chặt chẽ; chỉ một sai sót nhỏ ở bước trung gian (ví dụ rút gọn phân thức hoặc tính giới hạn thành phần sai) sẽ kéo theo toàn bộ các bước sau sai lệch, làm giảm mạnh tỷ lệ giải đúng chung cuộc (**Pass@1**).

### 1.3. Định hướng giải pháp: RLVR kết hợp Tính toán ký hiệu (SymPy)

Để khắc phục hai vấn đề trên trong điều kiện tài nguyên 1–2 GPU (24GB–80GB) và khung thời gian 12 tuần, dự án đề xuất kết hợp **Học tăng cường với phần thưởng kiểm chứng được (RLVR — *Reinforcement Learning with Verifiable Rewards*)** cùng **Tính toán ký hiệu (Symbolic Computation)** thông qua thư viện Python **SymPy**.
Để khắc phục hai vấn đề trên trong ràng buộc **1–2 GPU (VRAM 24GB–80GB)** và khung thời gian **12 tuần**, dự án kết hợp **Học tăng cường với phần thưởng kiểm chứng được (RLVR — *Reinforcement Learning with Verifiable Rewards*)** cùng **Tính toán ký hiệu (*Symbolic Computation*)** thông qua thư viện Python **SymPy**.

Trong kiến trúc đề xuất, **SymPy** đóng vai trò kép:

1. **Công cụ thực thi trong lúc suy luận (*Symbolic Tool*):** Cho phép LLM mã nguồn mở cỡ vừa (**3B–7B tham số**, tinh chỉnh bằng **LoRA/QLoRA**) sinh lời gọi công cụ theo chuẩn định dạng (`<sympy>` hoặc JSON tool call) và thực thi trong môi trường **Sandbox cô lập** (có giới hạn thời gian *timeout* 2–5 giây, giới hạn bộ nhớ và chặn truy cập hệ điều hành) nhằm ủy thác các phép tính giải tích phức tạp cho bộ giải ký hiệu chính xác.
2. **Bộ kiểm chứng phần thưởng (*Symbolic Verifier*):** Sử dụng bộ chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$ (`latex2sympy2` / `math-verify`) để chuẩn hóa và kiểm tra **tương đương toán học** giữa đáp án mô hình sinh ra và đáp án chuẩn (ví dụ nhận diện `\frac{1}{2}x` $\equiv$ `\frac{x}{2}`), giảm thiểu tình trạng *false negative* và cấp tín hiệu thưởng tin cậy (**Outcome Reward + Format/Tool Reward**) cho quá trình huấn luyện **GRPO / PPO**.
1. **Công cụ thực thi trong lúc suy luận (*Symbolic Tool*):** Cho phép LLM mã nguồn mở cỡ vừa (**3B–7B tham số**, như dòng `Qwen2.5-Math` / `Llama-3`, tinh chỉnh tiết kiệm tham số bằng **LoRA/QLoRA** kèm *gradient checkpointing*) sinh lời gọi công cụ theo chuẩn định dạng (`<sympy>` hoặc JSON tool call) và thực thi mã trong môi trường **Sandbox cô lập** (có giới hạn thời gian *timeout* **2–5 giây**, giới hạn bộ nhớ và chặn truy cập hệ điều hành) nhằm ủy thác các phép tính giải tích phức tạp cho bộ giải ký hiệu chính xác.
2. **Bộ kiểm chứng phần thưởng (*Symbolic Verifier*):** Sử dụng bộ phân tích cú pháp LaTeX (`latex2sympy2` / `math-verify`) để chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$, chuẩn hóa biểu thức và kiểm tra **tương đương toán học** giữa đáp án mô hình sinh ra và đáp án chuẩn (ví dụ nhận diện `\frac{1}{2}x` $\equiv$ `\frac{x}{2}`), hạn chế tình trạng *false negative* và cấp tín hiệu thưởng tin cậy (**Outcome Reward + Format/Tool Reward**) cho quá trình huấn luyện **GRPO / PPO** (có khởi tạo **Cold-start SFT**) trên nền tảng `PyTorch` / `HuggingFace` / `TRL` / `veRL`.

```mermaid
flowchart LR
    A["Dữ liệu Giải tích chuẩn hóa<br/>(D1: LaTeX + \boxed{...})"] --> B["Cold-start SFT (LoRA/QLoRA)<br/>Làm quen định dạng Tool-use"]
    B --> C["Huấn luyện RLVR (GRPO / PPO)<br/>trên LLM 3B–7B"]
    A["Dữ liệu Giải tích chuẩn hóa<br/>(D1: LaTeX + boxed)"] --> B["Cold-start SFT (LoRA/QLoRA)<br/>Làm quen định dạng Tool-use"]
    B --> C["Huấn luyện RLVR (GRPO / PPO)<br/>trên LLM 3B–7B (1–2 GPU)"]
    C <--> D["Sandbox SymPy cô lập<br/>(Symbolic Tool, timeout 2–5s)"]
    C --> E["Symbolic Verifier<br/>(LaTeX ↔ SymPy & Tương đương)"]
    E -- "Tín hiệu thưởng<br/>(Outcome + Format/Tool)" --> C
    C --> F["Đánh giá tự động & Ablation Study<br/>(D4: Pass@1, Tool Error, Error Analysis)"]
```

---

## Phần 2. Mục Tiêu Dự Án Theo Tiêu Chí SMART

### 2.1. Mục tiêu tổng quát (Project Goal)

Xây dựng hoàn chỉnh quy trình nghiên cứu và thực nghiệm kết hợp **RLVR (GRPO/PPO)** và **Tính toán ký hiệu (SymPy)** trên mô hình LLM mã nguồn mở **3B–7B** nhằm cải thiện rõ rệt năng lực lập luận toán Giải tích một biến, đạt mức **Pass@1 cao hơn mô hình Baseline tối thiểu +10% đến +15%** trên tập kiểm thử chuẩn hóa, đồng thời đảm bảo tính an toàn thực thi, khả năng tái lập và hoàn thiện hồ sơ khoa học trong **12 tuần**.
Xây dựng hoàn chỉnh quy trình nghiên cứu và thực nghiệm kết hợp **RLVR (GRPO/PPO)** và **Tính toán ký hiệu (SymPy)** trên mô hình LLM mã nguồn mở **3B–7B** nhằm cải thiện rõ rệt năng lực lập luận toán Giải tích một biến, đạt mức **Pass@1 cao hơn mô hình Baseline tối thiểu +10% đến +15%** trên tập kiểm thử chuẩn hóa, đồng thời đảm bảo an toàn thực thi (*Sandbox*), tính tái lập và hoàn thiện hồ sơ khoa học bàn giao (`D1`–`D6`) trong **12 tuần**.

### 2.2. Các mục tiêu cụ thể (Specific Objectives)

| Mã mục tiêu | Hạng mục liên quan | Nội dung mục tiêu cụ thể | Chỉ số đo lường (KPI) & Ngưỡng đạt | Thời hạn hoàn thành |
| :---: | :--- | :--- | :--- | :---: |
| **`OBJ-01`** | Dữ liệu Giải tích (`D1`, WBS `2.1`–`2.3`) | Thu thập, làm sạch, chuẩn hóa dữ liệu Giải tích một biến (Giới hạn, Đạo hàm, Tích phân, Chuỗi số, PTVP cấp 1) và xây dựng bộ sinh bài toán bằng SymPy. | - Tập dữ liệu chuẩn hóa **2.000–5.000+ mẫu** và **$\ge 3.000$ mẫu** từ generator SymPy.<br>- Tỷ lệ parse LaTeX (`\boxed{...}`) đạt **> 95%**; **100%** tập test parse hợp lệ và không rò rỉ dữ liệu (*data leakage*). | **Mốc 1** (Cuối Tuần 4) |
| **`OBJ-02`** | Cầu nối SymPy & Sandbox (`D2`, WBS `3.1`–`3.4`) | Xây dựng module chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$, bộ kiểm chứng tương đương toán học (*Symbolic Verifier*), giao diện Tool-use và môi trường Sandbox cô lập. | - Verifier kiểm tra chính xác các biểu thức tương đương toán học và số học qua bộ unit test.<br>- Sandbox áp dụng *timeout* **2–5 giây**, giới hạn bộ nhớ, chặn truy cập OS, không treo pipeline khi gặp lỗi cú pháp hoặc vòng lặp vô hạn. | **Mốc 1** (Cuối Tuần 4) |
| **`OBJ-03`** | Mô hình nền & Huấn luyện RLVR (`D3`, WBS `4.1`–`4.4`) | Thiết lập Baseline LLM (3B–7B), huấn luyện Cold-start SFT (LoRA/QLoRA), thiết kế hàm thưởng đa thành phần và huấn luyện RLVR (GRPO/PPO) trên 1–2 GPU (24GB–80GB). | - Cold-start SFT đạt tỷ lệ tuân thủ định dạng gọi công cụ **> 90%**.<br>- Pipeline RLVR hội tụ ổn định, không tràn VRAM.<br>- Mô hình RL + SymPy đạt **Pass@1 cao hơn Baseline tối thiểu +10% đến +15%** trên tập kiểm thử. | **Mốc 2** (Cuối Tuần 8) |
| **`OBJ-04`** | Đánh giá, Tái lập & Báo cáo (`D4`–`D6`, WBS `5`–`7`) | Xây dựng pipeline đánh giá tự động, thực hiện Ablation Study (5 cấu hình đối chứng), phân tích lỗi định tính, quản lý cấu hình tái lập và hoàn thiện báo cáo/slide bảo vệ. | - Script đánh giá tự động xuất JSON/CSV một lệnh (`Pass@1`, tỷ lệ lỗi công cụ).<br>- Hoàn thành **5 cấu hình Ablation Study** & phân tích lỗi định tính.<br>- Số liệu giữa `D4`, Báo cáo (`D5`) và Slide (`D6`) **đồng nhất 100%**. | **Mốc 3** (Code Freeze Tuần 11; Bảo vệ Tuần 12) |
| **`OBJ-01`** | Dữ liệu Giải tích (`D1`, WBS `2.1`–`2.3`) | Thu thập, lọc trùng, chuẩn hóa dữ liệu Giải tích một biến theo 4 nhóm chủ đề In-Scope và xây dựng bộ sinh bài toán tự động bằng SymPy. | - Tập dữ liệu chuẩn hóa **2.000–5.000+ mẫu** và **$\ge 3.000$ mẫu** từ generator SymPy (không trùng tập test).<br>- Chuẩn hóa đáp án LaTeX (`\boxed{...}`) đạt tỷ lệ parse **> 95%**.<br>- Phân tách `train`/`val`/`test` không rò rỉ dữ liệu (*data leakage*); **100%** mẫu tập `test` parse hợp lệ. | **Mốc 1** (Cuối Tuần 4) |
| **`OBJ-02`** | Cầu nối SymPy & Sandbox (`D2`, WBS `3.1`–`3.4`) | Xây dựng module $\text{LaTeX} \rightarrow \text{SymPy}$, bộ kiểm chứng tương đương toán học (*Symbolic Verifier*), chuẩn giao diện Tool-use và môi trường Sandbox cô lập. | - Verifier xử lý đúng biểu thức tương đương ký hiệu & số học qua bộ unit test, giảm *false negative*.<br>- Giao diện chuẩn `<sympy>` / JSON tool call hoạt động ổn định.<br>- Sandbox có *timeout* **2–5 giây**, giới hạn bộ nhớ, chặn truy cập OS, không treo pipeline khi gặp vòng lặp vô hạn/lỗi cú pháp. | **Mốc 1** (Cuối Tuần 4) |
| **`OBJ-03`** | Mô hình nền & Huấn luyện RLVR (`D3`, WBS `4.1`–`4.4`) | Thiết lập Baseline LLM 3B–7B (Zero-shot/CoT), huấn luyện Cold-start SFT (LoRA/QLoRA), thiết kế hàm phần thưởng đa thành phần (Outcome + Format/Tool) và huấn luyện RLVR (GRPO/PPO) trên 1–2 GPU (24GB–80GB). | - Thiết lập xong Baseline (`4.1`) tại cuối Tuần 4; Cold-start SFT (`4.2`) đạt tỷ lệ tuân thủ gọi công cụ **> 90%**.<br>- Hàm thưởng chạy ổn định theo batch, chống *reward hacking*; pipeline RLVR (`4.4`) hội tụ ổn định, không tràn VRAM, lưu đủ checkpoint/adapter & reward logs.<br>- Mô hình RL + SymPy vượt Baseline rõ rệt tại Mốc 2 và được xác nhận đạt **Pass@1 cao hơn Baseline tối thiểu +10% đến +15%** qua đối chứng (`5.2`). | **Mốc 2** (Cuối Tuần 8)<br>*(Đối chứng cuối tại Tuần 10)* |
| **`OBJ-04`** | Đánh giá, Tái lập & Báo cáo (`D4`–`D6`, WBS `5.1`–`5.3`, `6.1`, `7.1`–`7.2`) | Xây dựng pipeline đánh giá tự động đa chỉ số, thực hiện Ablation Study (5 cấu hình đối chứng), phân tích lỗi định tính, duy trì cấu hình tái lập xuyên suốt và hoàn thiện tài liệu, báo cáo, slide bảo vệ. | - Script đánh giá tự động (`5.1`) xuất JSON/CSV một lệnh (`Pass@1`, tỷ lệ lỗi gọi công cụ).<br>- Hoàn tất **5 cấu hình Ablation Study** & bộ ví dụ phân tích lỗi trước/sau RL.<br>- Đủ config YAML/JSON, seed, `requirements.txt`, log W&B/TensorBoard (`6.1`), `README.md` tái lập được quy trình đánh giá (`7.1`); số liệu giữa `D4`, Báo cáo (`D5`) và Slide (`D6`) **đồng nhất 100%**. | **Mốc 3 / Code Freeze** (Cuối Tuần 11) → **Bảo vệ** (Tuần 12) |

### 2.3. Đối chiếu tổng thể theo 5 tiêu chí SMART

| Tiêu chí | Giải trình đáp ứng của dự án `nhom10-66httt2` |
| :--- | :--- |
| **S — Specific (Cụ thể)** | Xác định rõ bài toán (Giải tích một biến gồm 4 nhóm chủ đề chính), kiến trúc giải pháp (LLM 3B–7B + Cold-start SFT + RLVR GRPO/PPO + SymPy Verifier & Sandbox) và 6 sản phẩm bàn giao cụ thể (`D1`–`D6`) gắn với 21 gói công việc lõi. |
| **M — Measurable (Đo lường được)** | Định lượng rõ qua các chỉ số: **Pass@1 tăng +10% đến +15%** so với Baseline, tỷ lệ parse LaTeX **> 95%**, tuân thủ định dạng gọi tool SFT **> 90%**, kích thước dữ liệu **2.000–5.000+ mẫu** (kèm $\ge 3.000$ mẫu sinh tự động), *timeout* Sandbox **2–5 giây** và **5 cấu hình Ablation Study**. |
| **A — Achievable (Khả thi)** | Giới hạn phạm vi hợp lý với nhóm 5 thành viên và hạ tầng 1–2 GPU (24GB–80GB) nhờ chọn mô hình 3B–7B kết hợp LoRA/QLoRA; chủ động loại trừ các hạng mục quá tải (Pre-training từ đầu, OCR/Multimodal, Lean 4, PRM, SaaS) và đặt các hạng mục mở rộng (`REQ-04`, `REQ-17`, `REQ-23`) ở trạng thái dự phòng. |
| **R — Relevant (Phù hợp / Thực tế)** | Giải quyết trực tiếp điểm yếu ảo giác tính toán và sai số tích lũy của LLM trong toán học; phù hợp định hướng nghiên cứu khoa học (NCKH) về AI/LLM và đáp ứng yêu cầu chuẩn mực của học phần Quản lý Dự án CNTT. |
| **T — Time-bound (Giới hạn thời gian)** | Lộ trình đóng khung chặt chẽ trong **12 tuần** với 3 cổng kiểm soát (**Mốc 1** cuối Tuần 4, **Mốc 2** cuối Tuần 8, **Mốc 3 / Code Freeze** cuối Tuần 11 và bảo vệ vào Tuần 12). |
| **S — Specific (Cụ thể)** | Xác định rõ phạm vi kiến thức (Giải tích một biến gồm 4 nhóm chủ đề chính, đầu vào văn bản + LaTeX tiếng Anh), kiến trúc giải pháp (LLM 3B–7B + Cold-start SFT + RLVR GRPO/PPO + SymPy Verifier & Sandbox) và 6 sản phẩm bàn giao (`D1`–`D6`) phân rã thành 31 gói WBS cấp 3 (**21 gói `[LÕI]`**, **3 gói `[DỰ PHÒNG]`**, **7 gói `[NGOÀI PV]`**). |
| **M — Measurable (Đo lường được)** | Định lượng rõ qua các KPI: **Pass@1 tăng +10% đến +15%** so với Baseline, tập dữ liệu **2.000–5.000+ mẫu** kèm **$\ge 3.000$ mẫu** sinh SymPy, tỷ lệ parse LaTeX **> 95%** (tập test **100%**), tuân thủ gọi tool SFT **> 90%**, *timeout* Sandbox **2–5 giây**, và **5 cấu hình Ablation Study**. |
| **A — Achievable (Khả thi)** | Phù hợp với năng lực nhóm 5 thành viên và giới hạn **1–2 GPU (VRAM 24GB–80GB)** nhờ chọn mô hình 3B–7B + LoRA/QLoRA; loại trừ triệt để các hạng mục quá tải (Pre-training từ đầu, OCR/Multimodal, Lean 4, PRM, SaaS) và tách 3 hạng mục mở rộng (`REQ-04`, `REQ-17`, `REQ-23`) sang nhóm dự phòng sau Mốc 2. |
| **R — Relevant (Phù hợp / Thực tế)** | Giải quyết trực tiếp hai điểm nghẽn thực chất của LLM khi giải Giải tích (ảo giác tính toán và sai số tích lũy); bám sát hướng nghiên cứu NCKH về AI/LLM và đáp ứng đầy đủ chuẩn mực quản lý dự án của học phần *Quản lý dự án CNTT*. |
| **T — Time-bound (Giới hạn thời gian)** | Lộ trình đóng khung chặt chẽ trong **12 tuần** gắn với **4 mốc kiểm soát** (**Mốc 0** Tuần 1–2, **Mốc 1** cuối Tuần 4, **Mốc 2** cuối Tuần 8, **Mốc 3 / Code Freeze** cuối Tuần 11) và bảo vệ đồ án vào **Tuần 12**. |

---

## Phần 3. Phân Tích Các Bên Liên Quan (Stakeholders)

### 3.1. Danh sách các bên liên quan và vai trò

#### A. Nhóm thực hiện nội bộ (`nhom10-66httt2`)
#### A. Nhóm thực hiện nội bộ (`nhom10-66httt2` — Lớp `66HTTT2`)

| STT | Họ và tên | Mã sinh viên | Vai trò trong dự án | Trách nhiệm cốt lõi & Sản phẩm phụ trách chính |
| :-: | :--- | :---: | :--- | :--- |
| 1 | **Nguyễn Thị Như Ý** | `2451160856` | **Nhóm trưởng / PM** | Điều phối tiến độ 12 tuần, chủ trì quản lý phạm vi & Change Control Board (CCB), đảm bảo tái lập thực nghiệm (`REQ-22`), tổng hợp tài liệu kỹ thuật, báo cáo & slide bảo vệ (`D5`, `D6`). |
| 2 | **Ngô Thị Thanh Vân** | `2451160849` | **Kỹ sư Dữ liệu Giải tích** | Thu thập, làm sạch dữ liệu Giải tích một biến (`train`/`val`/`test`), chuẩn hóa định dạng LaTeX (`\boxed{...}`), xây dựng bộ sinh bài toán bằng SymPy (`D1`). |
| 3 | **Lê Việt Du** | `2451160759` | **Kỹ sư Tính toán ký hiệu & Sandbox** | Xây dựng module chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$, bộ kiểm chứng tương đương toán học (*Symbolic Verifier*), giao diện Tool-use và môi trường Sandbox cô lập (`D2`). |
| 4 | **Nguyễn Thị Diệu** | `2451160756` | **Kỹ sư Huấn luyện LLM & RLVR** | Thiết lập Baseline LLM (3B–7B), thực hiện Cold-start SFT (LoRA/QLoRA), thiết kế hàm phần thưởng đa thành phần và vận hành pipeline huấn luyện RLVR (GRPO/PPO) (`D3`). |
| 5 | **Nguyễn Thị Hằng** | `2451160772` | **Kiểm thử, Đánh giá & Kiểm soát phạm vi** | Xây dựng ma trận RACI & quy trình kiểm soát phạm vi, phát triển pipeline đánh giá tự động (`Pass@1`, Tool Error), thực nghiệm Ablation Study và phân tích lỗi định tính (`D4`). |
| STT | Họ và tên | Mã sinh viên | Vai trò hồ sơ nhóm / Kỹ thuật NCKH | Nhóm WBS giữ `A` (theo `04_raci`) | Trách nhiệm cốt lõi & Sản phẩm bàn giao phụ trách |
| :-: | :--- | :---: | :--- | :---: | :--- |
| 1 | **Nguyễn Thị Như Ý** | `2451160856` | **Nhóm trưởng (`PM`)** / Quản lý dự án & Kiểm soát phạm vi | `1.1`–`1.4`, `6.1`, `7.1`, `7.2` *(7 gói)* | Điều phối tiến độ 12 tuần, chủ trì Change Control Board (CCB), quản trị khả năng tái lập (`REQ-22`), tổng hợp tài liệu kỹ thuật, báo cáo khoa học & slide bảo vệ (`D5`, `D6`). |
| 2 | **Ngô Thị Thanh Vân** | `2451160849` | **Business Analyst (`BA`)** / Kỹ sư Dữ liệu Giải tích | `2.1`–`2.3`, `2.4` *(dự phòng)* *(4 gói)* | Thu thập, lọc trùng dữ liệu Giải tích một biến (`train`/`val`/`test`), chuẩn hóa LaTeX (`\boxed{...}`), xây dựng bộ sinh SymPy (`D1`); phối hợp viết Tuyên bố phạm vi (`1.2`), phân tích lỗi (`5.3`) & tài liệu (`7.1`, `7.2`). |
| 3 | **Lê Việt Du** | `2451160759` | **Tester (`TEST/QA`)** / Kỹ sư Tính toán ký hiệu & Sandbox | `3.1`–`3.4` *(4 gói)* | Xây dựng cầu nối $\text{LaTeX} \leftrightarrow \text{SymPy}$, *Symbolic Verifier*, giao diện Tool-use và Sandbox cô lập (`D2`); tham gia `R` ở WBS (`1.3`), chuẩn hóa/sinh dữ liệu (`2.2`, `2.3`), hàm thưởng (`4.3`), phân tích lỗi (`5.3`) & tài liệu. |
| 4 | **Nguyễn Thị Diệu** | `2451160756` | **Developer (`DEV`)** / Kỹ sư Huấn luyện LLM & RLVR | `4.1`–`4.4`, `4.6` *(dự phòng)* *(5 gói)* | Thiết lập Baseline LLM 3B–7B (`4.1`), Cold-start SFT (`4.2`), thiết kế hàm phần thưởng (`4.3`) và chạy pipeline RLVR (`4.4`) (`D3`); tham gia `R` ở WBS (`1.3`), Tool-use (`3.3`), Ablation (`5.2`), phân tích lỗi (`5.3`) & tài liệu. |
| 5 | **Nguyễn Thị Hằng** | `2451160772` | **UI/UX Designer** / Kiểm thử, Đánh giá & Kiểm soát phạm vi | `5.1`–`5.3`, `6.2` *(dự phòng)* *(4 gói)* | Lập Ma trận RACI & kiểm soát phạm vi (`1.4`), phát triển pipeline đánh giá tự động (`Pass@1`, Tool Error), thực nghiệm Ablation Study và phân tích lỗi định tính (`D4`); tham gia `R` ở `1.1`, `2.2`, `3.1`, `3.2`, `3.4`, `4.1`, `6.1`, `7.1`, `7.2`. |

#### B. Các bên liên quan bên ngoài (External Stakeholders)

| Bên liên quan | Vai trò / Mối quan hệ với dự án | Mối quan tâm & Kỳ vọng chính | Tác động đến dự án |
| Bên liên quan | Vai trò / Mối quan hệ với dự án | Mối quan tâm & Kỳ vọng chính | Điểm chạm & Tác động đến dự án |
| :--- | :--- | :--- | :--- |
| **Giảng viên hướng dẫn: Đỗ Oanh Cường** | Định hướng khoa học, cố vấn chuyên môn NCKH và thẩm định các thay đổi lớn. | Đề tài có tính khoa học rõ ràng, phương pháp RLVR + SymPy chặt chẽ, thực nghiệm trung thực, đảm bảo tiến độ 12 tuần và chất lượng báo cáo/slide. | Tham vấn chuyên môn ở các mốc quan trọng; bắt buộc tham vấn và có sự đồng thuận đối với **Change Request Mức 3** (`04_raci_va_kiem_soat_pham_vi.md`). |
| **Hội đồng đánh giá / Bộ môn QLDA CNTT** | Đơn vị nghiệm thu hồ sơ quản lý dự án và kết quả bảo vệ đồ án cuối kỳ. | Bộ hồ sơ phạm vi, WBS, RACI, kiểm soát thay đổi đầy đủ và nhất quán; sản phẩm `D1`–`D6` đáp ứng đúng tiêu chí nghiệm thu. | Quyết định kết quả đánh giá đồ án tại **Tuần 12**. |
| **Đơn vị quản trị hạ tầng GPU** *(Phòng Lab / Nhà cung cấp Cloud GPU)* | Cung cấp tài nguyên **1–2 GPU (VRAM 24GB–80GB)** phục vụ SFT, RLVR và đánh giá. | Nhóm sử dụng tài nguyên đúng hạn mức, không chạy mã không an toàn hoặc tiến trình treo gây chiếm dụng GPU kéo dài. | Ảnh hưởng trực tiếp đến tiến độ huấn luyện **Nhóm C (Tuần 3–8)** và **Ablation Study (Tuần 8–10)**. |
| **Cộng đồng nghiên cứu & Người học Giải tích** *(Người dùng gián tiếp)* | Đối tượng tham khảo mã nguồn mở, quy trình tái lập và bản demo tương tác (nếu kích hoạt `REQ-23`). | Hướng dẫn cài đặt rõ ràng (`README.md`), cấu hình/seed minh bạch để tái lập kết quả và phân tích trung thực giới hạn mô hình. | Định hướng tiêu chuẩn chất lượng cho tài liệu tái lập (`D5`). |
| **Giảng viên hướng dẫn: Đỗ Oanh Cường** | Định hướng khoa học, cố vấn chuyên môn NCKH và thẩm định các thay đổi lớn. | Đề tài có cơ sở khoa học rõ ràng, thiết kế RLVR + SymPy chặt chẽ, thực nghiệm trung thực, đảm bảo tiến độ 12 tuần và chất lượng báo cáo/slide. | Được tham vấn (`C`) tại `1.2`, `2.4` *(dp)*, `4.3`, `4.4`, `5.2`, `7.2`; được cập nhật (`I`) tại các gói lõi còn lại; bắt buộc tham vấn & có sự đồng thuận đối với **Change Request Mức 3** (`04_raci`). |
| **Hội đồng đánh giá / Bộ môn *Quản lý dự án CNTT*** | Đơn vị nghiệm thu bộ hồ sơ quản lý dự án và kết quả bảo vệ đồ án cuối kỳ. | Bộ hồ sơ phạm vi (`01`–`04`), WBS, RACI, kiểm soát thay đổi nhất quán; sản phẩm `D1`–`D6` đáp ứng đầy đủ tiêu chí nghiệm thu. | Quyết định kết quả đánh giá đồ án tại **Tuần 12**. |
| **Đơn vị quản trị hạ tầng GPU** *(Phòng Lab / Nhà cung cấp Cloud GPU)* | Cung cấp tài nguyên **1–2 GPU (VRAM 24GB–80GB)** phục vụ Baseline, SFT, RLVR và Ablation Study. | Nhóm sử dụng tài nguyên đúng hạn mức, không chạy mã không an toàn hoặc tiến trình treo gây chiếm dụng GPU kéo dài. | Ảnh hưởng trực tiếp đến tiến độ huấn luyện **Nhóm C (Tuần 3–8)** và **Ablation Study (Tuần 8–10)**; bắt buộc chạy mã LLM qua Sandbox (`timeout` 2–5s). |
| **Cộng đồng nghiên cứu & Người học Giải tích** *(Người dùng gián tiếp)* | Đối tượng tham khảo mã nguồn mở, quy trình tái lập và bản demo tương tác (nếu kích hoạt `REQ-23`). | Hướng dẫn cài đặt rõ ràng (`README.md`), cấu hình/seed minh bạch để tái lập kết quả và phân tích trung thực giới hạn mô hình. | Định hướng tiêu chuẩn chất lượng, tính minh bạch và khả năng tái lập cho gói bàn giao `D5`. |

### 3.2. Ma trận phân loại & Chiến lược phối hợp (Power / Interest Grid)

| Nhóm mức độ | Các bên liên quan | Chiến lược quản lý & Kênh giao tiếp |
| :--- | :--- | :--- |
| **Quyền lực cao — Quan tâm cao** (*Manage Closely*) | - **GVHD Đỗ Oanh Cường**<br>- **5 thành viên nhóm `nhom10-66httt2`** | - Họp đồng bộ hàng tuần (**Weekly Sync**) và kiểm tra Git trên nhánh `nhom10-66httt2`.<br>- Báo cáo tiến độ và xin phản hồi tại **3 Milestone Gate** (Tuần 4, Tuần 8, Tuần 11); kích hoạt quy trình CCB/tham vấn GVHD khi có Change Request Mức 3. |
| **Quyền lực cao — Quan tâm trung bình** (*Keep Satisfied*) | - **Hội đồng đánh giá / Bộ môn**<br>- **Đơn vị quản trị hạ tầng GPU** | - Tuân thủ đúng cấu trúc thư mục, chuẩn hồ sơ đồ án và hạn mức GPU (1–2 GPU, tối ưu bằng LoRA/QLoRA, có Sandbox timeout 2–5s).<br>- Hoàn tất **Code Freeze** cuối Tuần 11 để chuẩn bị bảo vệ Tuần 12. |
| **Quyền lực thấp — Quan tâm trung bình** (*Keep Informed*) | - **Cộng đồng nghiên cứu & Người học Giải tích** | - Công bố `README.md`, tệp cấu hình YAML/JSON, `requirements.txt` và kết quả Ablation Study minh bạch trong gói bàn giao `D5`. |
| **Quyền lực cao — Quan tâm cao** (*Manage Closely*) | - **GVHD Đỗ Oanh Cường**<br>- **5 thành viên nhóm `nhom10-66httt2`** | - Họp đồng bộ hàng tuần (**Weekly Sync**) và rà soát commit/PR trên nhánh `nhom10-66httt2`.<br>- Báo cáo tiến độ và xin phản hồi chuyên môn tại các **Milestone Gate** (Tuần 4, Tuần 8, Tuần 11); kích hoạt quy trình CCB và tham vấn GVHD khi phát sinh Change Request Mức 3. |
| **Quyền lực cao — Quan tâm trung bình** (*Keep Satisfied*) | - **Hội đồng đánh giá / Bộ môn QLDA CNTT**<br>- **Đơn vị quản trị hạ tầng GPU** | - Tuân thủ chuẩn cấu trúc thư mục, bộ hồ sơ quản trị dự án và hạn mức 1–2 GPU (tối ưu bằng LoRA/QLoRA, có Sandbox *timeout* 2–5s).<br>- Thực hiện **Code Freeze** cuối Tuần 11 để hoàn thiện hồ sơ bảo vệ Tuần 12. |
| **Quyền lực thấp — Quan tâm trung bình** (*Keep Informed*) | - **Cộng đồng nghiên cứu & Người học Giải tích** | - Công bố `README.md`, cấu hình YAML/JSON, `requirements.txt` và kết quả Ablation Study minh bạch trong gói bàn giao `D5`. |

---

## Phần 4. Tóm Tắt Lộ Trình Thực Hiện và Cổng Kiểm Soát (Milestones)

Để đảm bảo hoàn thành đầy đủ các mục tiêu `OBJ-01`–`OBJ-04` trong quỹ thời gian **12 tuần**, dự án được tổ chức thành các giai đoạn nối tiếp và song song gắn với **3 cổng kiểm soát (Milestone Gate Review)** đồng bộ với `03_wbs_phan_ra_cong_viec.md` và `04_raci_va_kiem_soat_pham_vi.md`:
Để đảm bảo hoàn thành đầy đủ các mục tiêu `OBJ-01`–`OBJ-04` trong quỹ thời gian **12 tuần**, lộ trình thực hiện được đồng bộ hoàn toàn với `03_wbs_phan_ra_cong_viec.md` và `04_raci_va_kiem_soat_pham_vi.md`:

| Mốc kiểm soát | Thời điểm | Nhóm công việc & Sản phẩm trọng tâm | Điều kiện qua cổng (Gate Criteria) |
| Mốc kiểm soát | Thời điểm | Nhóm công việc & Sản phẩm trọng tâm | Điều kiện đạt qua cổng (Gate Criteria) |
| :---: | :---: | :--- | :--- |
| **Mốc 0** | **Tuần 1–2** | Khởi tạo & Quản trị phạm vi (`1.1`–`1.4`) | Chốt **Scope Baseline v1.0** (`01`–`04`), thống nhất WBS, RACI và quy trình CR. |
| **Mốc 1** | **Cuối Tuần 4** | Nhóm A (`D1`: Dữ liệu Giải tích) & Nhóm B (`D2`: SymPy Verifier & Sandbox) | Tập dữ liệu chia `train`/`val`/`test` không rò rỉ; Verifier (`3.2`) và Sandbox (`3.4`) vượt unit test — đủ điều kiện an toàn để chạy RL. |
| **Mốc 2** | **Cuối Tuần 8** | Nhóm C (`D3`: Baseline, Cold-start SFT, Reward Function, RLVR) | RLVR đơn lượt (`4.4`) hội tụ ổn định và vượt Baseline (`4.1`); xem xét có kích hoạt hạng mục dự phòng (`4.6` Multi-turn RL hoặc `2.4` Test tiếng Việt) hay không. |
| **Mốc 3** | **Cuối Tuần 11** | Nhóm D (`D4`: Đánh giá & Ablation), Nhóm E (`D5`: Tái lập) & Nhóm F (`D5`, `D6`) | Hoàn tất 5 cấu hình Ablation Study, phân tích lỗi định tính, báo cáo & slide bản chính; thực hiện **Code Freeze** trước hạn nộp $\ge 1$ tuần. |
| **Bảo vệ** | **Tuần 12** | Nghiệm thu & Bảo vệ đồ án | Hoàn chỉnh, rà soát đồng nhất số liệu 100% giữa `D4`–`D6` và trình bày trước Hội đồng / GVHD. |
| **Mốc 0** | **Tuần 1–2** | Khởi tạo & Quản trị phạm vi (`1.1`–`1.4`); khởi động theo dõi tái lập (`6.1`: Tuần 1–11) | Chốt **Scope Baseline v1.0** (`01`–`04`), thống nhất WBS, RACI và quy trình CR (`CR-000`). |
| **Mốc 1** | **Cuối Tuần 4** | Nhóm A (`2.1`–`2.3` → `D1`), Nhóm B (`3.1`–`3.4` → `D2`) và Baseline (`4.1`: Tuần 3–4 → `D3`, `D4`) | `D1` chia `train`/`val`/`test` không rò rỉ dữ liệu (parse > 95%, test 100%); Verifier (`3.2`) và Sandbox (`3.4`) vượt unit test; có bảng điểm Baseline (`4.1`) — đủ điều kiện an toàn để chuyển sang SFT/RLVR. |
| **Mốc 2** | **Cuối Tuần 8** | Nhóm C (`4.2` Cold-start SFT, `4.3` Reward Function, `4.4` RLVR → `D3`) và Pipeline đánh giá tự động (`5.1`: Tuần 6–8 → `D4`) | SFT tuân thủ gọi tool > 90%; RLVR đơn lượt (`4.4`) hội tụ ổn định và vượt Baseline (`4.1`); hoàn tất script đánh giá tự động (`5.1`). Quyết định tại cổng: xem xét kích hoạt gói dự phòng (`4.6` Multi-turn RL, `2.4` Test tiếng Việt hoặc `6.2` Web Demo) qua CR Mức 2. |
| **Mốc 3** | **Cuối Tuần 11** | Nhóm D (`5.2` Tuần 8–10, `5.3` Tuần 10–11 → `D4`), Nhóm E (`6.1` hoàn tất → `D5`), Nhóm F (`7.1` Tuần 10–11, bản chính `7.2` → `D5`, `D6`) *(cùng gói dự phòng Tuần 9–10 nếu kích hoạt)* | Hoàn tất 5 cấu hình Ablation Study (xác nhận **Pass@1 tăng +10% đến +15%**), phân tích lỗi định tính, tài liệu tái lập, báo cáo & slide bản chính; thực hiện **Code Freeze** trước hạn nộp $\ge 1$ tuần. |
| **Bảo vệ** | **Tuần 12** | Hoàn chỉnh `7.2` (`D5`, `D6`) & Nghiệm thu | Rà soát đồng nhất số liệu **100%** giữa `D4`, `D5`, `D6` và trình bày bảo vệ trước Hội đồng / GVHD. |
