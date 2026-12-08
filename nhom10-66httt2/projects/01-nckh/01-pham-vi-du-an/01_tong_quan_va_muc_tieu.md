# 01. Tổng Quan Dự Án và Mục Tiêu (Project Overview & SMART Objectives)

- **Tên đề tài NCKH (Tiếng Việt):** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu
- **Tên đề tài NCKH (Tiếng Anh):** *Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*
- **Thời gian thực hiện dự kiến:** 12 tuần
- **Hạ tầng tính toán mục tiêu:** 1–2 GPU nghiên cứu (VRAM 24GB–80GB)
- **Bộ tài liệu phạm vi liên quan:**
  - `danhsachnhom.md` (Danh sách thành viên và phân công nhiệm vụ)
  - `02_tuyen_bo_pham_vi.md` (Tuyên bố phạm vi dự án — Deliverables `D1`–`D6`)
  - `03_wbs_phan_ra_cong_viec.md` (Cấu trúc phân rã công việc WBS 3 cấp & Từ điển WBS)
  - `04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI & Quy trình kiểm soát phạm vi)

---

## Phần 1. Tổng Quan Dự Án và Bài Toán Nghiên Cứu

### 1.1. Bối cảnh và động lực nghiên cứu

Các Mô hình ngôn ngữ lớn (LLM — *Large Language Models*) đã đạt được nhiều tiến bộ vượt bậc trong các tác vụ xử lý ngôn ngữ tự nhiên, viết mã và lập luận tổng quát. Tuy nhiên, khi giải quyết các bài toán **toán Giải tích** (như Giới hạn, Đạo hàm, Tích phân, Chuỗi số và Phương trình vi phân cấp 1), việc giải toán thuần túy bằng cơ chế sinh token tự hồi quy (autoregressive text generation) vẫn bộc lộ những hạn chế nghiêm trọng về độ chính xác toán học.

Bên cạnh đó, các phương pháp tinh chỉnh có giám sát truyền thống (**SFT — Supervised Fine-Tuning**) chủ yếu giúp mô hình bắt chước văn phong và cấu trúc lời giải mẫu, nhưng chưa cung cấp cơ chế phản hồi dựa trên tính đúng đắn toán học của kết quả cuối cùng, dẫn đến khả năng tổng quát hóa và tự hiệu chỉnh chiến lược lập luận còn hạn chế.

### 1.2. Phát biểu bài toán (Problem Statement)

Khi giải toán Giải tích nhiều bước bằng LLM thuần ngôn ngữ (Zero-shot / Chain-of-Thought), mô hình thường gặp hai vấn đề cốt lõi:

1. **Ảo giác tính toán (Calculation Hallucination):** Do bản chất dự đoán token theo phân phối xác suất, LLM dễ thực hiện sai các phép biến đổi đại số, nhầm dấu, áp dụng sai quy tắc đạo hàm/nguyên hàm hoặc biến đổi sai biểu thức ký hiệu phức tạp.
2. **Sai số tích lũy qua nhiều bước (Error Accumulation):** Giải tích đòi hỏi chuỗi suy luận dài và chặt chẽ; chỉ một sai sót nhỏ ở bước trung gian (ví dụ rút gọn phân thức hoặc tính giới hạn thành phần sai) sẽ kéo theo toàn bộ các bước sau sai lệch, làm giảm mạnh tỷ lệ giải đúng chung cuộc (**Pass@1**).

### 1.3. Định hướng giải pháp: RLVR kết hợp Tính toán ký hiệu (SymPy)

Để khắc phục hai vấn đề trên trong điều kiện tài nguyên 1–2 GPU (24GB–80GB) và khung thời gian 12 tuần, dự án đề xuất kết hợp **Học tăng cường với phần thưởng kiểm chứng được (RLVR — *Reinforcement Learning with Verifiable Rewards*)** cùng **Tính toán ký hiệu (Symbolic Computation)** thông qua thư viện Python **SymPy**.

Trong kiến trúc đề xuất, **SymPy** đóng vai trò kép:

1. **Công cụ thực thi trong lúc suy luận (*Symbolic Tool*):** Cho phép LLM mã nguồn mở cỡ vừa (**3B–7B tham số**, tinh chỉnh bằng **LoRA/QLoRA**) sinh lời gọi công cụ theo chuẩn định dạng (`<sympy>` hoặc JSON tool call) và thực thi trong môi trường **Sandbox cô lập** (có giới hạn thời gian *timeout* 2–5 giây, giới hạn bộ nhớ và chặn truy cập hệ điều hành) nhằm ủy thác các phép tính giải tích phức tạp cho bộ giải ký hiệu chính xác.
2. **Bộ kiểm chứng phần thưởng (*Symbolic Verifier*):** Sử dụng bộ chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$ (`latex2sympy2` / `math-verify`) để chuẩn hóa và kiểm tra **tương đương toán học** giữa đáp án mô hình sinh ra và đáp án chuẩn (ví dụ nhận diện `\frac{1}{2}x` $\equiv$ `\frac{x}{2}`), giảm thiểu tình trạng *false negative* và cấp tín hiệu thưởng tin cậy (**Outcome Reward + Format/Tool Reward**) cho quá trình huấn luyện **GRPO / PPO**.

```mermaid
flowchart LR
    A["Dữ liệu Giải tích chuẩn hóa<br/>(D1: LaTeX + \boxed{...})"] --> B["Cold-start SFT (LoRA/QLoRA)<br/>Làm quen định dạng Tool-use"]
    B --> C["Huấn luyện RLVR (GRPO / PPO)<br/>trên LLM 3B–7B"]
    C <--> D["Sandbox SymPy cô lập<br/>(Symbolic Tool, timeout 2–5s)"]
    C --> E["Symbolic Verifier<br/>(LaTeX ↔ SymPy & Tương đương)"]
    E -- "Tín hiệu thưởng<br/>(Outcome + Format/Tool)" --> C
    C --> F["Đánh giá tự động & Ablation Study<br/>(D4: Pass@1, Tool Error, Error Analysis)"]
```

---

## Phần 2. Mục Tiêu Dự Án Theo Tiêu Chí SMART

### 2.1. Mục tiêu tổng quát (Project Goal)

Xây dựng hoàn chỉnh quy trình nghiên cứu và thực nghiệm kết hợp **RLVR (GRPO/PPO)** và **Tính toán ký hiệu (SymPy)** trên mô hình LLM mã nguồn mở **3B–7B** nhằm cải thiện rõ rệt năng lực lập luận toán Giải tích một biến, đạt mức **Pass@1 cao hơn mô hình Baseline tối thiểu +10% đến +15%** trên tập kiểm thử chuẩn hóa, đồng thời đảm bảo tính an toàn thực thi, khả năng tái lập và hoàn thiện hồ sơ khoa học trong **12 tuần**.

### 2.2. Các mục tiêu cụ thể (Specific Objectives)

| Mã mục tiêu | Hạng mục liên quan | Nội dung mục tiêu cụ thể | Chỉ số đo lường (KPI) & Ngưỡng đạt | Thời hạn hoàn thành |
| :---: | :--- | :--- | :--- | :---: |
| **`OBJ-01`** | Dữ liệu Giải tích (`D1`, WBS `2.1`–`2.3`) | Thu thập, làm sạch, chuẩn hóa dữ liệu Giải tích một biến (Giới hạn, Đạo hàm, Tích phân, Chuỗi số, PTVP cấp 1) và xây dựng bộ sinh bài toán bằng SymPy. | - Tập dữ liệu chuẩn hóa **2.000–5.000+ mẫu** và **$\ge 3.000$ mẫu** từ generator SymPy.<br>- Tỷ lệ parse LaTeX (`\boxed{...}`) đạt **> 95%**; **100%** tập test parse hợp lệ và không rò rỉ dữ liệu (*data leakage*). | **Mốc 1** (Cuối Tuần 4) |
| **`OBJ-02`** | Cầu nối SymPy & Sandbox (`D2`, WBS `3.1`–`3.4`) | Xây dựng module chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$, bộ kiểm chứng tương đương toán học (*Symbolic Verifier*), giao diện Tool-use và môi trường Sandbox cô lập. | - Verifier kiểm tra chính xác các biểu thức tương đương toán học và số học qua bộ unit test.<br>- Sandbox áp dụng *timeout* **2–5 giây**, giới hạn bộ nhớ, chặn truy cập OS, không treo pipeline khi gặp lỗi cú pháp hoặc vòng lặp vô hạn. | **Mốc 1** (Cuối Tuần 4) |
| **`OBJ-03`** | Mô hình nền & Huấn luyện RLVR (`D3`, WBS `4.1`–`4.4`) | Thiết lập Baseline LLM (3B–7B), huấn luyện Cold-start SFT (LoRA/QLoRA), thiết kế hàm thưởng đa thành phần và huấn luyện RLVR (GRPO/PPO) trên 1–2 GPU (24GB–80GB). | - Cold-start SFT đạt tỷ lệ tuân thủ định dạng gọi công cụ **> 90%**.<br>- Pipeline RLVR hội tụ ổn định, không tràn VRAM.<br>- Mô hình RL + SymPy đạt **Pass@1 cao hơn Baseline tối thiểu +10% đến +15%** trên tập kiểm thử. | **Mốc 2** (Cuối Tuần 8) |
| **`OBJ-04`** | Đánh giá, Tái lập & Báo cáo (`D4`–`D6`, WBS `5`–`7`) | Xây dựng pipeline đánh giá tự động, thực hiện Ablation Study (5 cấu hình đối chứng), phân tích lỗi định tính, quản lý cấu hình tái lập và hoàn thiện báo cáo/slide bảo vệ. | - Script đánh giá tự động xuất JSON/CSV một lệnh (`Pass@1`, tỷ lệ lỗi công cụ).<br>- Hoàn thành **5 cấu hình Ablation Study** & phân tích lỗi định tính.<br>- Số liệu giữa `D4`, Báo cáo (`D5`) và Slide (`D6`) **đồng nhất 100%**. | **Mốc 3** (Code Freeze Tuần 11; Bảo vệ Tuần 12) |

### 2.3. Đối chiếu tổng thể theo 5 tiêu chí SMART

| Tiêu chí | Giải trình đáp ứng của dự án `nhom10-66httt2` |
| :--- | :--- |
| **S — Specific (Cụ thể)** | Xác định rõ bài toán (Giải tích một biến gồm 4 nhóm chủ đề chính), kiến trúc giải pháp (LLM 3B–7B + Cold-start SFT + RLVR GRPO/PPO + SymPy Verifier & Sandbox) và 6 sản phẩm bàn giao cụ thể (`D1`–`D6`) gắn với 21 gói công việc lõi. |
| **M — Measurable (Đo lường được)** | Định lượng rõ qua các chỉ số: **Pass@1 tăng +10% đến +15%** so với Baseline, tỷ lệ parse LaTeX **> 95%**, tuân thủ định dạng gọi tool SFT **> 90%**, kích thước dữ liệu **2.000–5.000+ mẫu** (kèm $\ge 3.000$ mẫu sinh tự động), *timeout* Sandbox **2–5 giây** và **5 cấu hình Ablation Study**. |
| **A — Achievable (Khả thi)** | Giới hạn phạm vi hợp lý với nhóm 5 thành viên và hạ tầng 1–2 GPU (24GB–80GB) nhờ chọn mô hình 3B–7B kết hợp LoRA/QLoRA; chủ động loại trừ các hạng mục quá tải (Pre-training từ đầu, OCR/Multimodal, Lean 4, PRM, SaaS) và đặt các hạng mục mở rộng (`REQ-04`, `REQ-17`, `REQ-23`) ở trạng thái dự phòng. |
| **R — Relevant (Phù hợp / Thực tế)** | Giải quyết trực tiếp điểm yếu ảo giác tính toán và sai số tích lũy của LLM trong toán học; phù hợp định hướng nghiên cứu khoa học (NCKH) về AI/LLM và đáp ứng yêu cầu chuẩn mực của học phần Quản lý Dự án CNTT. |
| **T — Time-bound (Giới hạn thời gian)** | Lộ trình đóng khung chặt chẽ trong **12 tuần** với 3 cổng kiểm soát (**Mốc 1** cuối Tuần 4, **Mốc 2** cuối Tuần 8, **Mốc 3 / Code Freeze** cuối Tuần 11 và bảo vệ vào Tuần 12). |

---

## Phần 3. Phân Tích Các Bên Liên Quan (Stakeholders)

### 3.1. Danh sách các bên liên quan và vai trò

#### A. Nhóm thực hiện nội bộ (`nhom10-66httt2`)

| STT | Họ và tên | Mã sinh viên | Vai trò trong dự án | Trách nhiệm cốt lõi & Sản phẩm phụ trách chính |
| :-: | :--- | :---: | :--- | :--- |
| 1 | **Nguyễn Thị Như Ý** | `2451160856` | **Nhóm trưởng / PM** | Điều phối tiến độ 12 tuần, chủ trì quản lý phạm vi & Change Control Board (CCB), đảm bảo tái lập thực nghiệm (`REQ-22`), tổng hợp tài liệu kỹ thuật, báo cáo & slide bảo vệ (`D5`, `D6`). |
| 2 | **Ngô Thị Thanh Vân** | `2451160849` | **Kỹ sư Dữ liệu Giải tích** | Thu thập, làm sạch dữ liệu Giải tích một biến (`train`/`val`/`test`), chuẩn hóa định dạng LaTeX (`\boxed{...}`), xây dựng bộ sinh bài toán bằng SymPy (`D1`). |
| 3 | **Lê Việt Du** | `2451160759` | **Kỹ sư Tính toán ký hiệu & Sandbox** | Xây dựng module chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$, bộ kiểm chứng tương đương toán học (*Symbolic Verifier*), giao diện Tool-use và môi trường Sandbox cô lập (`D2`). |
| 4 | **Nguyễn Thị Diệu** | `2451160756` | **Kỹ sư Huấn luyện LLM & RLVR** | Thiết lập Baseline LLM (3B–7B), thực hiện Cold-start SFT (LoRA/QLoRA), thiết kế hàm phần thưởng đa thành phần và vận hành pipeline huấn luyện RLVR (GRPO/PPO) (`D3`). |
| 5 | **Nguyễn Thị Hằng** | `2451160772` | **Kiểm thử, Đánh giá & Kiểm soát phạm vi** | Xây dựng ma trận RACI & quy trình kiểm soát phạm vi, phát triển pipeline đánh giá tự động (`Pass@1`, Tool Error), thực nghiệm Ablation Study và phân tích lỗi định tính (`D4`). |

#### B. Các bên liên quan bên ngoài (External Stakeholders)

| Bên liên quan | Vai trò / Mối quan hệ với dự án | Mối quan tâm & Kỳ vọng chính | Tác động đến dự án |
| :--- | :--- | :--- | :--- |
| **Giảng viên hướng dẫn: Đỗ Oanh Cường** | Định hướng khoa học, cố vấn chuyên môn NCKH và thẩm định các thay đổi lớn. | Đề tài có tính khoa học rõ ràng, phương pháp RLVR + SymPy chặt chẽ, thực nghiệm trung thực, đảm bảo tiến độ 12 tuần và chất lượng báo cáo/slide. | Tham vấn chuyên môn ở các mốc quan trọng; bắt buộc tham vấn và có sự đồng thuận đối với **Change Request Mức 3** (`04_raci_va_kiem_soat_pham_vi.md`). |
| **Hội đồng đánh giá / Bộ môn QLDA CNTT** | Đơn vị nghiệm thu hồ sơ quản lý dự án và kết quả bảo vệ đồ án cuối kỳ. | Bộ hồ sơ phạm vi, WBS, RACI, kiểm soát thay đổi đầy đủ và nhất quán; sản phẩm `D1`–`D6` đáp ứng đúng tiêu chí nghiệm thu. | Quyết định kết quả đánh giá đồ án tại **Tuần 12**. |
| **Đơn vị quản trị hạ tầng GPU** *(Phòng Lab / Nhà cung cấp Cloud GPU)* | Cung cấp tài nguyên **1–2 GPU (VRAM 24GB–80GB)** phục vụ SFT, RLVR và đánh giá. | Nhóm sử dụng tài nguyên đúng hạn mức, không chạy mã không an toàn hoặc tiến trình treo gây chiếm dụng GPU kéo dài. | Ảnh hưởng trực tiếp đến tiến độ huấn luyện **Nhóm C (Tuần 3–8)** và **Ablation Study (Tuần 8–10)**. |
| **Cộng đồng nghiên cứu & Người học Giải tích** *(Người dùng gián tiếp)* | Đối tượng tham khảo mã nguồn mở, quy trình tái lập và bản demo tương tác (nếu kích hoạt `REQ-23`). | Hướng dẫn cài đặt rõ ràng (`README.md`), cấu hình/seed minh bạch để tái lập kết quả và phân tích trung thực giới hạn mô hình. | Định hướng tiêu chuẩn chất lượng cho tài liệu tái lập (`D5`). |

### 3.2. Ma trận phân loại & Chiến lược phối hợp (Power / Interest Grid)

| Nhóm mức độ | Các bên liên quan | Chiến lược quản lý & Kênh giao tiếp |
| :--- | :--- | :--- |
| **Quyền lực cao — Quan tâm cao** (*Manage Closely*) | - **GVHD Đỗ Oanh Cường**<br>- **5 thành viên nhóm `nhom10-66httt2`** | - Họp đồng bộ hàng tuần (**Weekly Sync**) và kiểm tra Git trên nhánh `nhom10-66httt2`.<br>- Báo cáo tiến độ và xin phản hồi tại **3 Milestone Gate** (Tuần 4, Tuần 8, Tuần 11); kích hoạt quy trình CCB/tham vấn GVHD khi có Change Request Mức 3. |
| **Quyền lực cao — Quan tâm trung bình** (*Keep Satisfied*) | - **Hội đồng đánh giá / Bộ môn**<br>- **Đơn vị quản trị hạ tầng GPU** | - Tuân thủ đúng cấu trúc thư mục, chuẩn hồ sơ đồ án và hạn mức GPU (1–2 GPU, tối ưu bằng LoRA/QLoRA, có Sandbox timeout 2–5s).<br>- Hoàn tất **Code Freeze** cuối Tuần 11 để chuẩn bị bảo vệ Tuần 12. |
| **Quyền lực thấp — Quan tâm trung bình** (*Keep Informed*) | - **Cộng đồng nghiên cứu & Người học Giải tích** | - Công bố `README.md`, tệp cấu hình YAML/JSON, `requirements.txt` và kết quả Ablation Study minh bạch trong gói bàn giao `D5`. |

---

## Phần 4. Tóm Tắt Lộ Trình Thực Hiện và Cổng Kiểm Soát (Milestones)

Để đảm bảo hoàn thành đầy đủ các mục tiêu `OBJ-01`–`OBJ-04` trong quỹ thời gian **12 tuần**, dự án được tổ chức thành các giai đoạn nối tiếp và song song gắn với **3 cổng kiểm soát (Milestone Gate Review)** đồng bộ với `03_wbs_phan_ra_cong_viec.md` và `04_raci_va_kiem_soat_pham_vi.md`:

| Mốc kiểm soát | Thời điểm | Nhóm công việc & Sản phẩm trọng tâm | Điều kiện qua cổng (Gate Criteria) |
| :---: | :---: | :--- | :--- |
| **Mốc 0** | **Tuần 1–2** | Khởi tạo & Quản trị phạm vi (`1.1`–`1.4`) | Chốt **Scope Baseline v1.0** (`01`–`04`), thống nhất WBS, RACI và quy trình CR. |
| **Mốc 1** | **Cuối Tuần 4** | Nhóm A (`D1`: Dữ liệu Giải tích) & Nhóm B (`D2`: SymPy Verifier & Sandbox) | Tập dữ liệu chia `train`/`val`/`test` không rò rỉ; Verifier (`3.2`) và Sandbox (`3.4`) vượt unit test — đủ điều kiện an toàn để chạy RL. |
| **Mốc 2** | **Cuối Tuần 8** | Nhóm C (`D3`: Baseline, Cold-start SFT, Reward Function, RLVR) | RLVR đơn lượt (`4.4`) hội tụ ổn định và vượt Baseline (`4.1`); xem xét có kích hoạt hạng mục dự phòng (`4.6` Multi-turn RL hoặc `2.4` Test tiếng Việt) hay không. |
| **Mốc 3** | **Cuối Tuần 11** | Nhóm D (`D4`: Đánh giá & Ablation), Nhóm E (`D5`: Tái lập) & Nhóm F (`D5`, `D6`) | Hoàn tất 5 cấu hình Ablation Study, phân tích lỗi định tính, báo cáo & slide bản chính; thực hiện **Code Freeze** trước hạn nộp $\ge 1$ tuần. |
| **Bảo vệ** | **Tuần 12** | Nghiệm thu & Bảo vệ đồ án | Hoàn chỉnh, rà soát đồng nhất số liệu 100% giữa `D4`–`D6` và trình bày trước Hội đồng / GVHD. |
