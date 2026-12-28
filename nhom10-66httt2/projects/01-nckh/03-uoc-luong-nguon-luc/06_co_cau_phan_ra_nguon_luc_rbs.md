# 06. Cơ Cấu Phân Rã Nguồn Lực (RBS — Resource Breakdown Structure)

- **Thuộc nhiệm vụ:** `TASK 03 — Ước lượng nguồn lực và Đánh giá nguồn lực dự án NCKH`
- **Nhóm thực hiện:** `nhom10-66httt2` — Lớp `66HTTT2` (5 thành viên)
- **GVHD:** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Khung thời gian:** 12 tuần — Mốc 0 → Mốc 1 (Tuần 4) → Mốc 2 (Tuần 8) → Mốc 3 / Code Freeze (Tuần 11) → Bảo vệ (Tuần 12).
- **Đầu mối quản lý nguồn lực:** Nguyễn Thị Như Ý (PM).

## 1. Mục đích và cơ sở xây dựng

RBS là cấu trúc phân cấp toàn bộ nguồn lực cần thiết để thực hiện dự án. WBS trả lời câu hỏi **cần làm những công việc gì**, còn RBS trả lời câu hỏi **cần những nguồn lực nào để thực hiện các công việc đó**.

Theo slide yêu cầu Task 03 của giảng viên, RBS gồm 4 nhóm bắt buộc: Nhân lực; Hạ tầng và thiết bị; Phần mềm, API và dữ liệu; Ngân sách và dự phòng. Mọi tài nguyên 0 VNĐ phải kèm giới hạn sử dụng và phương án thay thế khi hết quota.

Tài liệu này tổng hợp số liệu đường cơ sở từ các tệp 01–05, không mở rộng phạm vi, không thay đổi RACI và không cộng trùng giờ công, GPU-hours hay ngân sách. Các đầu mối quản lý tài nguyên dưới đây là đề xuất điều phối, không thay thế vai trò chính thức trong RACI.

## 2. Sơ đồ cây RBS (4 nhóm bắt buộc)

```mermaid
flowchart TD
    R["0. RBS — Dự án NCKH Nhóm 10"]
    R --> A["1. Nhân lực"]
    R --> B["2. Hạ tầng và thiết bị"]
    R --> C["3. Phần mềm, API và dữ liệu"]
    R --> D["4. Ngân sách và dự phòng"]
    A --> A1["1.1 Vai trò và kỹ năng"]
    A --> A2["1.2 Quỹ giờ rảnh"]
    A --> A3["1.3 Focus Factor và Capacity"]
    A --> A4["1.4 Đào tạo và backup"]
    B --> B1["2.1 Laptop cá nhân"]
    B --> B2["2.2 GPU Lab và Cloud"]
    B --> B3["2.3 Quản lý dữ liệu và lưu trữ"]
    C --> C1["3.1 IDE, GitHub và framework"]
    C --> C2["3.2 API và SymPy Tool Interface"]
    C --> C3["3.3 Dataset và mô hình nền"]
    D --> D1["4.1 Chi phí trực tiếp"]
    D --> D2["4.2 Nhân công quy đổi"]
    D --> D3["4.3 Dự phòng 15%"]
```

| Mã RBS | Nhóm nguồn lực | Chỉ tiêu chính | Đầu mối quản lý đề xuất |
| :---: | :--- | :--- | :--- |
| 1 | Nhân lực | 5 thành viên, 630 giờ khả dụng, 500 giờ cơ sở | Ý |
| 2 | Hạ tầng và thiết bị | 5 laptop Core i7, RAM 16 GB, lưu trữ 512 GB/máy; 120 GPU-hours nhu cầu; lưu trữ 50–100 GB | Diệu (GPU), Vân (dữ liệu) |
| 3 | Phần mềm, API và dữ liệu | Công cụ miễn phí/phù hợp giấy phép; mô hình 3B–7B; dữ liệu Giải tích | Du, Diệu, Vân, Hằng |
| 4 | Ngân sách và dự phòng | Tiền mặt 920.000 VNĐ; chi phí kinh tế 44.643.000 VNĐ | Ý |

## 3. Nhóm 1 — Nhân lực (Human Resources)

### 3.1. Vai trò và kỹ năng (RBS 1.1)

| Mã RBS | Thành viên | Mã SV | Vai trò hồ sơ | Vai trò kỹ thuật NCKH | WBS giữ quyền A theo tệp 01 |
| :---: | :--- | :---: | :--- | :--- | :--- |
| 1.1.1 | Nguyễn Thị Như Ý | 2451160856 | PM | Điều phối, quản lý phạm vi, tái lập và báo cáo | 1.1–1.4, 6.1, 7.1–7.2 |
| 1.1.2 | Ngô Thị Thanh Vân | 2451160849 | BA | Kỹ sư dữ liệu Giải tích (D1) | 2.1–2.3; 2.4 có điều kiện |
| 1.1.3 | Lê Việt Du | 2451160759 | Tester (TEST/QA) | Kỹ sư tính toán ký hiệu và Sandbox (D2) | 3.1–3.4 |
| 1.1.4 | Nguyễn Thị Diệu | 2451160756 | Developer (DEV) | Kỹ sư huấn luyện LLM và RLVR (D3) | 4.1–4.4; 4.6 có điều kiện |
| 1.1.5 | Nguyễn Thị Hằng | 2451160772 | UI/UX Designer | Kiểm thử, đánh giá và kiểm soát phạm vi (D4) | 5.1–5.3; 6.2 có điều kiện |

GVHD Đỗ Oanh Cường tham vấn chuyên môn theo RACI và quy trình kiểm soát thay đổi; không tính vào quỹ giờ của 5 thành viên.

**Thang kỹ năng 1–5:** 1 — mới tiếp cận; 2 — cơ bản, cần hỗ trợ; 3 — tự thực hiện tác vụ thông thường; 4 — thành thạo, hỗ trợ được người khác; 5 — chuyên sâu, dẫn dắt kỹ thuật.

| Kỹ năng | Ý | Vân | Du | Diệu | Hằng | Mức yêu cầu |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: |
| K1 — QLDA, Git/GitHub Projects, Scope | 4 | 3 | 3 | 3 | 4 | ≥ 3 |
| K2 — Python, JSON, Unit Test | 3 | 3 | 4 | 4 | 3 | ≥ 3 |
| K3 — Giải tích và LaTeX | 3 | 4 | 3 | 3 | 3 | ≥ 3 |
| K4 — SymPy, Parser, Sandbox | 2 | 3 | 4 | 2 | 3 | ≥ 4 |
| K5 — LoRA/QLoRA, Reward, RLVR | 2 | 2 | 2 | 4 | 2 | ≥ 4 |
| K6 — Pass@1, Ablation, phân tích lỗi | 3 | 3 | 3 | 3 | 4 | ≥ 3 |
| K7 — Tài liệu, tái lập, slide/demo | 4 | 3 | 3 | 3 | 4 | ≥ 3 |
| **Điểm trung bình** | **3.00** | **3.00** | **3.14** | **3.14** | **3.29** | — |

Nguồn: Skill Matrix của tệp 01. Điểm kỹ năng là đánh giá kế hoạch nội bộ, không phải chứng chỉ; không dùng điểm trung bình để thay thế mức yêu cầu riêng của K4/K5.

### 3.2. Quỹ giờ rảnh và Focus Factor (RBS 1.2–1.3)

Giờ rảnh danh nghĩa (Gross) đã trừ lịch học, thi, bài tập học phần khác và sinh hoạt cá nhân. Áp dụng **Focus Factor = 0.75**, trong khoảng 0.70–0.80 của giảng viên, để tính giờ khả dụng (Capacity).

- Capacity của từng giai đoạn = Giờ rảnh/tuần × 4 tuần × 0.75.
- Utilization = Demand / Capacity × 100%.
- GĐ1: Tuần 1–4; GĐ2: Tuần 5–8; GĐ3: Tuần 9–12.

| Thành viên | GĐ1 (h/tuần) | GĐ2 (h/tuần) | GĐ3 (h/tuần) | Gross (h) | Capacity (h) | Demand sau cân bằng (h) | Utilization |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ý | 14 | 11 | 15 | 160 | 120 | 95 | 79.17% |
| Vân | 16 | 11 | 11 | 152 | 114 | 94 | 82.46% |
| Du | 16 | 14 | 11 | 164 | 123 | 100.5 | 81.71% |
| Diệu | 16 | 16 | 13 | 180 | 135 | 106.5 | 78.89% |
| Hằng | 16 | 14 | 16 | 184 | 138 | 104 | 75.36% |
| **Tổng** | **78** | **66** | **66** | **840** | **630** | **500** | **79.37%** |

**Bảng kiểm soát Demand/Capacity sau cân bằng theo tệp 03 (giờ công):**

| Thành viên | GĐ1 | GĐ2 | GĐ3 |
| :--- | ---: | ---: | ---: |
| Ý | 34.5 / 42 | 23.5 / 33 | 37 / 45 |
| Vân | 47 / 48 | 22.5 / 33 | 24.5 / 33 |
| Du | 45 / 48 | 32 / 42 | 23.5 / 33 |
| Diệu | 41 / 48 | 39 / 48 | 26.5 / 39 |
| Hằng | 40 / 48 | 29 / 42 | 35 / 48 |
| **Tổng** | **207.5 / 234** | **146 / 198** | **146.5 / 198** |

Kết quả kiểm tra:

- 21 gói lõi: **390 h**; 4 nhóm công việc ẩn: **97 h**; xử lý SPOF: **13 h**. Tổng Demand cơ sở = **500 h**.
- Dự phòng giờ công = 500 × 15% = **75 h**; tổng kế hoạch = **575 h**; đệm còn lại = 630 − 575 = **55 h**.
- Tỷ lệ sử dụng cơ sở 79.37%; kể cả dự phòng là 91.27%.
- Chênh lệch Utilization cao nhất và thấp nhất: 7.10 điểm phần trăm; chênh lệch giờ công: (106.5 − 94)/94 = 13.30%, đạt ngưỡng ≤ 20%.
- Không ai vượt Capacity theo từng giai đoạn trong bảng cơ sở; Vân ở GĐ1 đạt 97.9%, chỉ còn 1 h nên cần theo dõi sát. Quỹ dự phòng 75 h quản lý tập trung, chỉ phân bổ khi kiểm tra lại tải và kỹ năng của cá nhân.
- Ba gói dự phòng có điều kiện 2.4, 4.6, 6.2 có tổng PERT 35 h theo tệp 02, **không cộng vào 500 h**; chỉ kích hoạt theo quy trình phê duyệt và kiểm tra nguồn lực còn lại. Các gói ngoài phạm vi không tính vào đường cơ sở.

### 3.3. Xử lý Skill Gap và SPOF (RBS 1.4)

| Điểm nghẽn | Nhân sự chính | Backup | Biện pháp và thời điểm |
| :--- | :--- | :--- | :--- |
| K4 — SymPy/Sandbox | Du (mức 4) | Vân, Hằng (mức 3) | Pair Work GĐ1, kiểm thử Parser/Verifier, tài liệu hóa Sandbox; kiểm tra năng lực trước bàn giao |
| K5 — RLVR/Reward | Diệu (mức 4) | Du (mức 2 ban đầu) | Tự học có hướng dẫn, chạy thử Reward và pipeline huấn luyện trước lượt RLVR; lưu cấu hình/checkpoint |

Tổng quỹ xử lý SPOF là 13 h (Du 5.5 h, Vân 2.5 h, Diệu 2.5 h, Hằng 2.5 h), đã được tính trong 500 h. Backup chỉ được xác nhận đủ năng lực khi hoàn thành bài thực hành/kiểm thử; không mặc định đã nâng điểm kỹ năng.

## 4. Nhóm 2 — Hạ tầng và thiết bị (Infrastructure & Equipment)

### 4.1. Danh mục và trạng thái nguồn lực

| Mã RBS | Tài nguyên | Quy mô/cấu hình kế hoạch | Mục đích | Trạng thái và đầu mối |
| :---: | :--- | :--- | :--- | :--- |
| 2.1 | Laptop cá nhân | 5 máy, mỗi máy Intel Core i7, RAM 16 GB, dung lượng lưu trữ 512 GB theo xác nhận của PM; mã CPU, loại ổ, GPU/VRAM chưa kiểm kê | Code, dữ liệu, Unit Test, tài liệu; không bố trí fine-tune LLM lõi trên máy cá nhân | Tận dụng máy sẵn có; chi phí mua mới 0 VNĐ; kiểm kê chi tiết — cả nhóm |
| 2.2.1 | GPU Lab/Server | Mục tiêu 1–2 GPU, VRAM 24–80 GB/GPU tùy tài nguyên, ưu tiên đáp ứng nhu cầu 120 GPU-hours | Baseline, SFT, RLVR, Ablation | Chưa xác nhận cấp phát/lịch GPU — Diệu |
| 2.2.2 | Kaggle Notebooks | Giả định kế hoạch tối đa 30 GPU-hours/tuần/tài khoản, loại GPU theo phiên | Chạy thử và bù thiếu GPU | Quota động, cần kiểm tra — Diệu |
| 2.2.3 | Google Colab Free | GPU, VRAM, thời lượng phiên, quota theo cấp phát thực tế | Kiểm tra pipeline, batch nhỏ | Không bảo đảm cấp GPU — Diệu, Du |
| 2.2.4 | Cloud GPU/VPS có GPU | Tối đa 20 GPU-hours, đơn giá giả định 30.000 VNĐ/GPU-hour | Bù thiếu hụt GPU, ưu tiên RLVR | Chỉ thuê khi cần và được PM duyệt — Ý, Diệu |
| 2.3.1 | Google Drive/Hugging Face Hub, lưu trữ Lab | Nhu cầu tổng 50–100 GB cho dữ liệu, model cache, adapter, checkpoint và log | Lưu trữ, sao lưu, tái lập | Nhu cầu ước lượng, không phải quota miễn phí được cấp — Vân, Diệu |
| 2.3.2 | Quản trị dữ liệu hướng tệp | JSON/JSONL, CSV/Parquet, YAML, .safetensors; GitHub cho code/config; W&B/TensorBoard cho log | Quản lý phiên bản, dữ liệu, kết quả nghiên cứu | Không triển khai DBMS quan hệ hay SaaS đa người dùng trong lõi — Vân, Ý |

PM đã xác nhận cả 5 laptop Core i7, RAM 16 GB, lưu trữ 512 GB/máy. Cần kiểm kê thêm mã CPU, loại ổ, dung lượng trống và GPU/VRAM từng máy; không mặc định đủ khả năng fine-tune. Dung lượng lưu trữ 50–100 GB là tổng nhu cầu dự kiến, có thể phân bổ giữa lưu trữ cục bộ/Lab và cloud; không mặc định một tài khoản miễn phí có đủ dung lượng.

### 4.2. Nhu cầu GPU theo WBS (kế thừa tệp 05)

| WBS | Nhiệm vụ | GPU-hours dự kiến |
| :---: | :--- | ---: |
| 4.1 | Baseline LLM — Zero-shot/CoT | 12 |
| 4.2 | Cold-start SFT | 24 |
| 4.4 | Huấn luyện RLVR | 48 |
| 5.2 | Ablation Study — 5 cấu hình | 36 |
| | **Tổng nhu cầu cơ sở** | **120** |

- GPU-hours đo thời gian sử dụng GPU, khác person-hours của nhân lực. Hai GPU chạy đồng thời một giờ tương ứng hai GPU-hours.
- Nhu cầu 120 GPU-hours không phải số đã chạy hoặc đã được Lab cam kết. 20 GPU-hours cloud thuê ngoài là phương án **bù vào phần thiếu hụt**, không mặc định cộng thành 140 GPU-hours.
- Ưu tiên mô hình 3B–7B, LoRA/QLoRA, gradient checkpointing khi phù hợp. Cần pilot để đo VRAM, tốc độ rollout, thời gian inference/training và khả năng hoàn thành trong định mức 120 GPU-hours; không cam kết trước khi đo.
- Nếu thiếu nguồn lực miễn phí, cần đảm bảo ít nhất 100 GPU-hours từ nguồn không mất phí để không vượt trần thuê 20 GPU-hours, hoặc trình PM/GVHD phương án điều chỉnh có kiểm soát, bảo toàn mục tiêu lõi.

## 5. Nhóm 3 — Phần mềm, API và dữ liệu (Software, APIs & Data)

### 5.1. IDE, GitHub, thư viện và framework (RBS 3.1)

| Mã RBS | Công cụ | Mục đích / WBS | Hình thức và kiểm soát |
| :---: | :--- | :--- | :--- |
| 3.1.1 | VS Code, Git, GitHub Projects, Markdown, Mermaid | Quản lý 24 nhiệm vụ T-01–T-24, tiến độ, code, tài liệu | Dùng miễn phí theo điều kiện từng công cụ/dịch vụ; xác minh giấy phép riêng |
| 3.1.2 | Python ≥ 3.10, PyTorch, transformers, PEFT, bitsandbytes | Môi trường ML, LoRA/QLoRA; 4.1–4.4 | Ưu tiên thư viện mã nguồn mở tương thích; khóa phiên bản |
| 3.1.3 | TRL hoặc veRL; vLLM nếu phù hợp | Trainer/rollout RLVR; 4.4 | Chọn framework theo pilot, tránh cài nhiều công cụ trùng chức năng |
| 3.1.4 | SymPy, latex2sympy2 hoặc math-verify, Unit Test | Bộ sinh, Parser, Verifier, Reward; 2.3, 3.1–3.4, 4.3 | Kiểm tra giấy phép của phiên bản được chọn |
| 3.1.5 | W&B hoặc TensorBoard | Reward/loss, tool-error, log; 4.x, 5.x, 6.1 | Ưu tiên gói miễn phí; TensorBoard offline làm fallback |
| 3.1.6 | Gradio/Streamlit | Demo tùy chọn 6.2 | Chỉ khi kích hoạt gói dự phòng; không phải yêu cầu lõi |

Chi phí phần mềm dự kiến **0 VNĐ**. Miễn phí sử dụng không đồng nghĩa mã nguồn mở. Sau pilot, khóa phiên bản bằng requirements/config, lưu tên công cụ, nguồn chính thức, license và phiên bản đã sử dụng để tái lập.

### 5.2. API, hạn mức request/token và tốc độ gọi (RBS 3.2)

| API/giao diện | Mục đích | Hạn mức, tốc độ và chi phí kế hoạch | Phương án thay thế |
| :--- | :--- | :--- | :--- |
| API LLM thương mại | Không sử dụng cho lõi huấn luyện/đánh giá | 0 request, 0 token, 0 VNĐ theo phạm vi | Mô hình trọng số công khai tự chạy |
| Hugging Face Hub API | Tải mô hình/dataset, đồng bộ adapter | 0 VNĐ trong quota miễn phí; request/rate-limit phụ thuộc endpoint, gói và token; ngưỡng tự kiểm soát đề xuất ≤ 100 request/5 phút, giảm tiếp nếu quota tài khoản thấp hơn | Cache local, retry theo hướng dẫn nhà cung cấp, lưu trữ Lab |
| W&B API | Ghi metrics và cấu hình | 0 VNĐ nếu gói miễn phí/học thuật đủ điều kiện; dung lượng, số lượt gửi và rate-limit cần xác minh; đề xuất gửi log mỗi 10–50 step thay vì mỗi step | TensorBoard và xuất CSV/JSON; giảm tần suất log |
| GitHub API | Issues, bảng dự án, truy vết | 0 VNĐ trong quota; giới hạn request/giờ hoặc điểm GraphQL tùy cách xác thực và endpoint; đề xuất ≤ 100 REST request/giờ khi tự động hóa, giảm nếu quota thực tế thấp hơn | Thao tác UI, Git local, đồng bộ theo đợt |
| Symbolic Tool Interface (thẻ `<sympy>`/JSON) | Gọi SymPy cục bộ | 0 VNĐ, không có quota token từ nhà cung cấp; lõi 4.4 tối đa 1 lượt tool theo kế hoạch; timeout mục tiêu 2–5 giây/lượt | Xử lý lỗi/timeout có kiểm soát, ghi log tool-error; nhiều lượt chỉ khi duyệt 4.6 |

Các ngưỡng request và tần suất log đề xuất là giới hạn vận hành nội bộ, không phải quota chính thức của nhà cung cấp; nhóm phải xác nhận quota trước khi chạy.

**Kiểm soát Sandbox:** Ưu tiên định dạng biểu thức/JSON có danh sách toán tử, hàm SymPy được cho phép; không thực thi Python tùy ý hoặc dùng eval/exec cho đầu vào chưa tin cậy. Nếu cần chạy mã, phải có môi trường cô lập thực sự, quyền tối thiểu, chặn truy cập mạng/tệp ngoài phạm vi, giới hạn CPU/RAM/thời gian và tiến trình con; timeout hoặc chặn os/sys riêng lẻ không đủ bảo đảm an toàn. Du chịu trách nhiệm thiết kế/kiểm thử theo 3.4; Hằng hỗ trợ kiểm thử lỗi và điều kiện giới hạn. Không đưa token thật vào Git.

### 5.3. Dataset và mô hình nền (RBS 3.3)

| Mã RBS | Tài nguyên | Quy mô / dung lượng dự kiến | Giấy phép và kiểm soát | WBS |
| :---: | :--- | :--- | :--- | :--- |
| 3.3.1 | MATH (trích phần phù hợp) | Ước lượng 50–100 MB; không có mục Calculus riêng | Kiểm tra LICENSE, nguồn phân phối và điều kiện tái sử dụng phiên bản được tải | 2.1, 2.2 |
| 3.3.2 | DeepMind Mathematics | Ước lượng 1–2 GB khi tải phần dữ liệu liên quan; đo lại sau lọc | Kiểm tra LICENSE dữ liệu/module; ưu tiên phần đạo hàm và dạng phù hợp | 2.1, 2.2 |
| 3.3.3 | Bộ sinh SymPy (REQ-03) | ≥ 3.000 mẫu; ước lượng 20–50 MB JSONL | Dữ liệu do nhóm sinh; lưu script, seed, nguồn template và kiểm tra quyền sử dụng đầu vào | 2.3 |
| 3.3.4 | Tập D1 chuẩn hóa train/val/test | Mục tiêu 2.000–5.000+ mẫu thu thập/chuẩn hóa theo tệp 02 và ≥ 3.000 mẫu sinh; ước lượng dưới 150 MB sau lọc | Ghi metadata nguồn, khử trùng, loại nhiễm tập test; kiểm kê số mẫu cuối cùng để tránh tính trùng | 2.1–2.3, 4.2, 4.4, 5.1–5.3 |
| 3.3.5 | Mô hình nền 3B–7B | Ưu tiên ứng viên Qwen2.5-Math 7B; chỉ chọn checkpoint nằm trong phạm vi đã duyệt. Ước lượng 6–15 GB trọng số BF16/FP16, adapter 50–200 MB tùy cấu hình | Kiểm tra model card/LICENSE đúng checkpoint; không mặc định mọi mô hình trọng số công khai đều mã nguồn mở | 4.1–4.4, 5.1–5.2 |

Llama-3 trong hồ sơ là họ mô hình ứng viên; không tự động chọn kích thước ngoài 3B–7B. Việc lựa chọn checkpoint chính thức phải qua kiểm tra giấy phép, tài nguyên và ràng buộc phạm vi. Không coi nguồn công khai mặc nhiên được phép tái phân phối.

Dung lượng trong bảng là **ước lượng lập kế hoạch**, chưa phải đo thực tế; tổng dung lượng lưu trữ còn bao gồm cache, môi trường, checkpoint và log. Vân kiểm tra giấy phép/dung lượng dataset, Diệu kiểm tra model card và khả năng chạy, Hằng kiểm tra data leakage. Chi phí mua dữ liệu/mô hình dự kiến 0 VNĐ nếu thỏa điều kiện sử dụng.

## 6. Nhóm 4 — Ngân sách và dự phòng (Budget & Contingency)

Đơn vị thống nhất: VNĐ. Đơn giá là giả định quy đổi phục vụ môn QLDA, theo tệp 05; không phải báo giá hoặc lương thực trả. Không sử dụng hosting thương mại hay API LLM trả phí trong phạm vi lõi.

### 6.1. Chi phí trực tiếp và nhân công quy đổi (RBS 4.1–4.2)

| Mã RBS | Khoản mục | Cơ sở tính | Chi phí cơ sở (VNĐ) |
| :---: | :--- | :--- | ---: |
| 4.1.1 | Cloud GPU bổ sung | 20 GPU-hours × 30.000 | 600.000 |
| 4.1.2 | In ấn, báo cáo, phụ lục | Theo tệp 05 | 200.000 |
| 4.1.3 | Phần mềm, API, dữ liệu, hosting/lưu trữ | Gói miễn phí phù hợp, không hosting thương mại | 0 |
| | **Tổng chi phí trực tiếp cơ sở** | | **800.000** |
| 4.2.1 | Ý — PM | 95 h × 80.000 | 7.600.000 |
| 4.2.2 | Vân — Data | 94 h × 70.000 | 6.580.000 |
| 4.2.3 | Du — SymPy | 100.5 h × 80.000 | 8.040.000 |
| 4.2.4 | Diệu — ML/RL | 106.5 h × 80.000 | 8.520.000 |
| 4.2.5 | Hằng — QA/Scope | 104 h × 70.000 | 7.280.000 |
| | **Tổng nhân công cơ sở** | **500 h** | **38.020.000** |
| | **Tổng chi phí kinh tế cơ sở** | | **38.820.000** |

### 6.2. Quỹ dự phòng 15% (RBS 4.3)

| Khoản mục | Chi phí cơ sở (VNĐ) | Dự phòng 15% (VNĐ) | Tổng cộng (VNĐ) |
| :--- | ---: | ---: | ---: |
| Nhân công quy đổi (4.3.1) | 38.020.000 | 5.703.000 | 43.723.000 |
| Cloud GPU | 600.000 | 90.000 | 690.000 |
| In ấn, tài liệu | 200.000 | 30.000 | 230.000 |
| Phần mềm, API, dữ liệu, hosting | 0 | 0 | 0 |
| **Tổng tiền mặt (4.3.2: dự phòng 120.000)** | **800.000** | **120.000** | **920.000** |
| **Tổng chi phí kinh tế** | **38.820.000** | **5.823.000** | **44.643.000** |

- Ngân sách tiền mặt kế hoạch **Task 03** theo tệp 05 là **920.000 VNĐ**, không bao gồm nhân công quy đổi. BAC cuối kỳ theo đề CSE392 khác đơn giá/tỷ lệ dự phòng: 110.880.000 VNĐ (500 h × 200.000 VNĐ/h + 800.000 VNĐ, cộng 10%); xem tệp FINAL-03 và mục 6.4 tệp 05. Không cộng hai ngân sách.
- 600.000 VNĐ thuê Cloud là khoản chi có điều kiện đã nằm trong chi phí trực tiếp cơ sở; chỉ phát sinh nếu thiếu GPU miễn phí. Khoản dự phòng 15% tách riêng, không cộng lại lần nữa khi tổng hợp.
- Dự phòng nhân công 75 h và chi phí quy đổi 5.703.000 VNĐ tương ứng giả định tỷ lệ 15% trên cơ cấu đơn giá hiện tại; phải tính lại nếu phân bổ dự phòng thực tế khác cơ cấu này.
- PM theo dõi chi thực tế, dự kiến chi đến hoàn thành và phần dự phòng còn lại; phát sinh vượt hạn mức/ảnh hưởng phạm vi phải trình Change Request.

## 7. Kiểm soát tài nguyên 0 VNĐ — Quota và phương án thay thế

**Quy định bắt buộc theo slide GVHD:** Tài nguyên miễn phí vẫn phải có hạn mức và phương án thay thế khi không đáp ứng. Các quota dưới đây là giả định/thông tin tham khảo phục vụ kế hoạch, chưa được xác nhận trên tài khoản và chính sách hiện hành. Không coi quota là cam kết của nhà cung cấp.

| Tài nguyên | Giới hạn / ngưỡng kiểm soát kế hoạch | Phương án khi không đáp ứng | Đầu mối |
| :--- | :--- | :--- | :--- |
| Laptop và GPU Lab | Laptop theo cấu hình thực; GPU Lab theo lịch cấp phát, nhu cầu 120 GPU-hours | Đặt lịch trước, chạy pilot, chuyển phần phù hợp sang Kaggle/Colab; thuê tối đa 20 GPU-hours | Diệu, Ý |
| Kaggle Free | Giả định 30 GPU-hours/tuần/tài khoản từ tệp 05; loại GPU, thời lượng phiên và ổ đĩa cần kiểm tra | Checkpoint định kỳ; chuyển Lab, Colab hoặc thuê Cloud trong ngân sách; không lách hạn mức | Diệu |
| Colab Free | GPU không được bảo đảm; quota, thời lượng phiên và VRAM thay đổi | Batch nhỏ, lưu checkpoint; chuyển Lab/Kaggle hoặc Cloud | Diệu |
| Drive/Hugging Face Hub | Drive: tham khảo 15 GB/tài khoản cá nhân, dùng chung dung lượng với dịch vụ khác; HF theo hạn mức lưu trữ/băng thông của gói | Chỉ giữ best checkpoint/adapter, dùng cache và lưu trữ Lab; sao lưu có chọn lọc | Vân, Diệu |
| W&B Free/Academic | Quota log/artifact và rate-limit tùy gói; không mặc định được cấp gói học thuật | Chỉ ghi metrics/config, log thưa; TensorBoard offline và CSV/JSON | Diệu, Hằng |
| GitHub Free | Ngưỡng nội bộ: không commit file dữ liệu/trọng số lớn; kiểm tra file từ 50 MB trở lên; quota API/lưu trữ theo gói | Git local, đồng bộ code/config; lưu dữ liệu nặng ở Lab/HF/Drive phù hợp quyền truy cập | Ý |
| Thư viện, IDE, mô hình công khai | Giấy phép, tương thích phiên bản, khả năng tải và tài nguyên chạy | Chọn thư viện/checkpoint tương thích trong phạm vi; khóa môi trường, cache gói đã chọn | Du, Diệu |
| Dataset công khai | Nguồn dữ liệu có thể thiếu bài Giải tích, trùng mẫu hoặc hạn chế giấy phép | Tăng dữ liệu tự sinh có kiểm soát; dùng nguồn được phép và hiệu đính tập test | Vân, Hằng |
| SymPy cục bộ | CPU, RAM máy chạy, timeout 2–5 giây mục tiêu/lượt | Giới hạn độ phức tạp biểu thức, ghi lỗi, chạy lại có kiểm soát trên tài nguyên phù hợp | Du |

Trước khi sử dụng từng dịch vụ, ghi nhận loại tài khoản, ngày kiểm tra, đường dẫn chính sách chính thức, quota request/token/GPU-hours/GB (tùy tài nguyên), số dư hạn mức và phương án thay thế. Nếu không đủ nguồn lực trong phạm vi và ngân sách hiện tại, báo PM để đánh giá tác động, không tự ý mở rộng phạm vi hoặc chi vượt trần.

## 8. Bảng truy vết RBS sang WBS và Deliverables

Các mã T-xx dưới đây là mã nhiệm vụ nội bộ theo tệp 02; số Issue GitHub thực tế phải lấy từ bảng ánh xạ Task 02. Một nguồn lực có thể phục vụ nhiều gói WBS; bảng truy vết không phải bảng cộng chi phí/giờ công.

| Mã RBS | Nguồn lực | WBS / mã nhiệm vụ sử dụng chính | Deliverable / đầu ra | Đầu mối quản lý đề xuất |
| :--- | :--- | :--- | :--- | :--- |
| 1.1.1, 1.2–1.3 | PM và quỹ giờ nhóm | 1.1–1.4 (T-01–T-04), 6.1 (T-21), 7.1–7.2 (T-23–T-24) | Hồ sơ QLDA, tái lập, báo cáo và slide D5–D6 | Ý |
| 1.1.2, 3.3.1–3.3.4 | Data và tập dữ liệu | 2.1–2.3 (T-05–T-07) | D1 | Vân |
| 1.1.3, 3.1.4, 3.2 | SymPy, Parser, Verifier, Sandbox | 3.1–3.4 (T-09–T-12), 4.3 (T-15) | D2, hỗ trợ D3 | Du |
| 1.1.4, 2.2, 3.1.2–3.1.3, 3.3.5 | GPU, ML framework, mô hình | 4.1–4.4 (T-13–T-16), 5.2 (T-19) | D3, hỗ trợ D4 | Diệu |
| 1.1.5, 3.1.5 | QA, Eval và log | 5.1–5.3 (T-18–T-20) | D4 | Hằng |
| 1.4 | Pair Work và backup K4/K5 | 3.1–3.4, 4.2–4.4; SPOF-K4/K5 | D2–D3 | Du, Diệu, Ý |
| 2.1, 2.3, 3.1.1 | Máy cá nhân, lưu trữ, GitHub | Toàn bộ gói lõi, đặc biệt 2.x, 6.1, 7.1 | D1–D6 | Cả nhóm, Ý điều phối |
| 4.1.1, 4.3 | Ngân sách GPU và dự phòng | 4.1, 4.2, 4.4, 5.2; rủi ro đã nhận diện | D3–D4 | Ý, Diệu |
| 4.1.2, 4.2 | In ấn và nhân công quy đổi | 7.1–7.2; nhân công cho toàn bộ gói lõi và công việc ẩn | Báo cáo/slide; D1–D6 | Ý |
| 3.1.6 | Công cụ demo tùy chọn | 6.2 (T-22) — chỉ khi duyệt | Demo dự phòng | Hằng |

Các gói 2.4/4.6/6.2 không nằm trong đường cơ sở thực hiện; quyền A và vai trò R/C/I cuối cùng tuân theo RACI. Người quản lý nguồn lực không mặc nhiên là Assignee của mọi Issue liên quan.

## 9. Kết luận đánh giá và kiểm soát cập nhật

| Chỉ tiêu | Đường cơ sở đã đối chiếu | Nguồn |
| :--- | :--- | :--- |
| Capacity | 840 h Gross × 0.75 = 630 h | 01 |
| Demand | 390 h lõi + 97 h ẩn + 13 h SPOF = 500 h | 02, 03 |
| Dự phòng / đệm còn lại | 75 h / 55 h | 02, 03 |
| Utilization | 79.37% cơ sở; 91.27% gồm dự phòng | 03 |
| GPU | 120 GPU-hours; thuê tối đa 20 GPU-hours | 05 |
| Lưu trữ | Nhu cầu 50–100 GB | 05 |
| Tiền mặt | 920.000 VNĐ gồm dự phòng | 05 |
| Chi phí kinh tế | 44.643.000 VNĐ gồm dự phòng | 05 |

**Đánh giá:** Về kế hoạch nhân lực và ngân sách, dự án khả thi có điều kiện: tổng nhu cầu 575 h đã gồm dự phòng thấp hơn 630 h khả dụng, bảng phân bổ cơ sở không quá tải theo giai đoạn, và dự toán phân biệt rõ tiền mặt với nhân công quy đổi. Tính khả thi kỹ thuật còn phụ thuộc quyền cấp GPU, hiệu suất pilot, chất lượng dữ liệu, năng lực backup và quota thực tế; không thể kết luận chắc chắn hoàn thành đúng tiến độ chỉ từ tổng giờ công.

**Danh sách điều kiện cần xác nhận trước triển khai** (PM cập nhật theo kỳ review):

- [ ] Kiểm kê CPU/RAM/SSD/GPU và VRAM của 5 laptop; xác nhận lịch cấp GPU Lab.
- [ ] Ghi quota thực tế và nguồn chính thức của tài khoản Kaggle, Colab, HF, W&B, GitHub và nơi lưu trữ; xác nhận chi phí GPU nếu cần thuê.
- [ ] Đo pilot thời gian chạy/VRAM; chốt checkpoint đúng phạm vi, phiên bản thư viện và license.
- [ ] Kiểm kê dung lượng và số mẫu dataset thực tế, quyền sử dụng, khử trùng và tách train/val/test.
- [ ] Kiểm thử Sandbox, quy trình backup K4/K5 và khả năng tái lập; ghi minh chứng vào tài liệu/Issue.
- [ ] Đối chiếu lại đường dẫn tài liệu, mã Issue và RACI trên nhánh nhóm; ghi nhận thay đổi nguồn lực theo Change Request nếu có.

PM rà soát Demand/Capacity, GPU-hours, GB lưu trữ, quota và ngân sách hàng tuần; cập nhật theo mốc 4/8/11/12. Mọi thay đổi vượt đường cơ sở phải được phân tích tác động và phê duyệt, không tự động sử dụng phần đệm để mở rộng phạm vi.

## 10. Tài liệu tham chiếu nội bộ và truy vết Checklist

| Nhóm RBS | Tài liệu chi tiết | Checklist liên quan |
| :--- | :--- | :--- |
| Nhân lực | [01 — Cơ cấu và năng lực nguồn lực](01_co_cau_va_nang_luc_nguon_luc.md); [03 — Đánh giá và cân bằng nguồn lực](03_danh_gia_va_can_bang_nguon_luc.md) | C04, C08, C09, C10, C11 |
| Hạ tầng | [01 — Cơ cấu và năng lực nguồn lực](01_co_cau_va_nang_luc_nguon_luc.md); [05 — Dự toán chi phí và hạ tầng](05_du_toan_chi_phi_va_ha_tang.md) | C04, C12 |
| Phần mềm, API, dữ liệu | [05 — Dự toán chi phí và hạ tầng](05_du_toan_chi_phi_va_ha_tang.md); [02 — Tuyên bố phạm vi](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md) | C04, C12, C15 |
| Ngân sách | [02 — Ước lượng PERT và WBS](02_bang_uoc_luong_pert_wbs.md); [05 — Dự toán chi phí và hạ tầng](05_du_toan_chi_phi_va_ha_tang.md) | C04, C08, C12 |

Tài liệu bổ sung:

- [04 — Checklist kiểm tra ước lượng](04_checklist_kiem_tra_uoc_luong.md).
- [Danh sách nhóm](../../../danhsachnhom.md).
- [WBS](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md) và [RACI](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md).
- [Bảng ánh xạ WBS–Issues](../02-anh-xa-github-projects/02_bang_anh_xa_wbs_issues.md) và [Phân công và cân bằng tải](../02-anh-xa-github-projects/03_phan_cong_va_can_bang_tai.md).
- Slide giảng viên: **Cơ Cấu Phân Rã Nguồn Lực (RBS — 4 Nhóm Bắt Buộc)**.

Các đường dẫn tương đối được thiết lập cho vị trí `nhom10-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/`. Kiểm tra trên repository thực tế trước khi nộp.
