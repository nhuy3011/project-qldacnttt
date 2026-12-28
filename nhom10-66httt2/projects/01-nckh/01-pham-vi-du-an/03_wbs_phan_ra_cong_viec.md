# 03. Cấu Trúc Phân Rã Công Việc (WBS — Work Breakdown Structure)

- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Thời gian thực hiện dự kiến:** 12 tuần
- **Tài liệu tham chiếu:**
  - [danhsachnhom.md](../../../danhsachnhom.md) (Danh sách thành viên và phân công nhiệm vụ)
  - [01_tong_quan_va_muc_tieu.md](01_tong_quan_va_muc_tieu.md) (Tổng quan & Mục tiêu SMART)
  - [02_tuyen_bo_pham_vi.md](02_tuyen_bo_pham_vi.md) (Tuyên bố phạm vi dự án — Deliverables `D1`–`D6`)
  - [04_raci_va_kiem_soat_pham_vi.md](04_raci_va_kiem_soat_pham_vi.md) (Phân công trách nhiệm & Kiểm soát phạm vi)
  - Danh sách hạng mục công việc & yêu cầu (`REQ-01` đến `REQ-27`)


---

## Phần 1. Nguyên Tắc Xây Dựng WBS

### 1.1. Quy ước cấu trúc 3 cấp

| Cấp | Tên cấp | Quy ước mã | Ví dụ |
| :-: | :--- | :---: | :--- |
| **Cấp 1** | Dự án | `0` | `0` — Dự án NCKH Giải tích LLM + RLVR + SymPy |
| **Cấp 2** | Giai đoạn / Hạng mục (Work Package Group) | `X` | `3` — Cầu nối Tính toán ký hiệu & Sandbox |
| **Cấp 3** | Gói công việc (Work Package) | `X.Y` | `3.2` — Bộ kiểm chứng tương đương ký hiệu |

### 1.2. Nguyên tắc áp dụng

1. **Quy tắc 100%:** Các gói công việc cấp 3 bao phủ toàn bộ phạm vi cam kết trong `02_tuyen_bo_pham_vi.md` (đủ `D1`–`D6`), không thêm và không thiếu.
2. **Đồng bộ mã WBS – RACI:** Mã WBS (`1.1` … `7.2`) và mã `REQ-01` … `REQ-27` dùng **đúng như** `04_raci_va_kiem_soat_pham_vi.md` để truy vết hai chiều.
3. **Gói Ngoài phạm vi vẫn được liệt kê** nhưng gắn nhãn **[NGOÀI PV]**: *không* phân bổ nguồn lực thực thi; nhóm `CR` chỉ kích hoạt khi có Change Request đúng cấp được duyệt, nhóm `Won't` không triển khai trong kỳ dự án (xem mục 4 của `04_raci_va_kiem_soat_pham_vi.md`) — nhằm ngăn Scope Creep.
4. **Nhãn trạng thái phạm vi:**
   - **[LÕI]** — In-Scope, bắt buộc hoàn thành.
   - **[DỰ PHÒNG]** — Dự phòng / Mở rộng, chỉ xem xét sau Mốc 2 và thực hiện khi đủ điều kiện tại Scope Statement, có CR Mức 2 được duyệt.
   - **[NGOÀI PV]** — Ngoài phạm vi (`CR` hoặc `Won't`).

### 1.3. Ánh xạ Giai đoạn (cấp 2) – Nhóm công việc – Mốc kiểm soát

| Mã cấp 2 | Giai đoạn / Hạng mục | Nhóm (theo Milestone Gate) | Khung thời gian | Mốc kiểm soát | Sản phẩm liên quan |
| :-: | :--- | :-: | :-: | :--- | :-: |
| **1** | Khởi tạo & Quản trị phạm vi | — | Tuần 1–2 | Chốt Scope Baseline v1.0 (`CR-000`) | — |
| **2** | Dữ liệu Giải tích | **A** | Tuần 2–4 *(2.4: Tuần 9–10 nếu kích hoạt)* | **Mốc 1 — Tuần 4** | `D1` |
| **3** | Cầu nối Tính toán ký hiệu & Sandbox | **B** | Tuần 2–4 | **Mốc 1 — Tuần 4** | `D2` |
| **4** | Mô hình nền, Reward & Huấn luyện RLVR | **C** | Tuần 3–8 *(4.6: Tuần 9–10 nếu kích hoạt)* | **Mốc 2 — Tuần 8** | `D3`, `D4` |
| **5** | Đánh giá thực nghiệm & Phân tích lỗi | **D** | Tuần 6–11 | **Mốc 3 — Tuần 11** | `D4` |
| **6** | Tái lập, Theo dõi thực nghiệm & Demo | **E** | Tuần 1–11 | **Mốc 3 — Tuần 11** | `D5` |
| **7** | Tài liệu, Báo cáo & Slide bảo vệ | **F** | Tuần 9–12 | **Mốc 3 — Tuần 11** (Code Freeze) → Tuần 12 bảo vệ | `D5`, `D6` |

---

## Phần 2. Sơ Đồ Cây WBS (3 Cấp)

```text
0. DỰ ÁN NCKH: Nâng cao năng lực lập luận Giải tích của LLM qua RLVR + SymPy
│
├── 1. KHỞI TẠO & QUẢN TRỊ PHẠM VI
│   ├── 1.1 Lập Tổng quan, Mục tiêu SMART & Danh sách Stakeholders        [LÕI]
│   ├── 1.2 Xây dựng Tuyên bố phạm vi (In-Scope / Out-of-Scope)           [LÕI]
│   ├── 1.3 Phân rã WBS 3 cấp & Từ điển WBS                               [LÕI]
│   └── 1.4 Lập Ma trận RACI & Quy trình kiểm soát phạm vi                [LÕI]
│
├── 2. DỮ LIỆU GIẢI TÍCH (Nhóm A — D1)
│   ├── 2.1 Thu thập & lọc dữ liệu Giải tích một biến (train/val/test)    [LÕI]      REQ-01
│   ├── 2.2 Chuẩn hóa bài toán & đáp án LaTeX (\boxed{...})               [LÕI]      REQ-02
│   ├── 2.3 Xây dựng bộ sinh bài toán Giải tích bằng SymPy                [LÕI]      REQ-03
│   ├── 2.4 Biên soạn & hiệu đính tập test song ngữ Anh–Việt              [DỰ PHÒNG] REQ-04
│   ├── 2.5 Mở rộng Giải tích nhiều biến nâng cao & PTVP cấp cao          [NGOÀI PV] REQ-05
│   └── 2.6 Hỗ trợ đầu vào ảnh công thức toán (OCR / Multimodal)          [NGOÀI PV] REQ-06
│
├── 3. CẦU NỐI TÍNH TOÁN KÝ HIỆU & SANDBOX (Nhóm B — D2)
│   ├── 3.1 Module chuyển đổi LaTeX → biểu thức SymPy                     [LÕI]      REQ-07
│   ├── 3.2 Bộ kiểm chứng tương đương ký hiệu (Symbolic Verifier)         [LÕI]      REQ-08
│   ├── 3.3 Giao diện gọi công cụ SymPy cho LLM (Tool-use)                [LÕI]      REQ-09
│   ├── 3.4 Cơ chế cô lập Sandbox & giới hạn tài nguyên                   [LÕI]      REQ-10
│   └── 3.5 Tích hợp bộ chứng minh định lý hình thức Lean 4               [NGOÀI PV] REQ-11
│
├── 4. MÔ HÌNH NỀN, REWARD & HUẤN LUYỆN RLVR (Nhóm C — D3, D4)
│   ├── 4.1 Thiết lập Baseline LLM 3B–7B & đánh giá Zero-shot/CoT         [LÕI]      REQ-12
│   ├── 4.2 Huấn luyện Cold-start SFT (LoRA/QLoRA) định dạng gọi tool     [LÕI]      REQ-13
│   ├── 4.3 Thiết kế hàm phần thưởng đa thành phần (Outcome + Format/Tool)[LÕI]      REQ-14
│   ├── 4.4 Triển khai huấn luyện RLVR (GRPO/PPO) với SymPy Verifier      [LÕI]      REQ-15
│   ├── 4.5 Huấn luyện/tích hợp Process Reward Model (PRM)                [NGOÀI PV] REQ-16
│   ├── 4.6 Học tăng cường đa lượt tương tác công cụ (Multi-turn Tool RL) [DỰ PHÒNG] REQ-17
│   └── 4.7 Tiền huấn luyện LLM từ đầu (Pre-training from scratch)        [NGOÀI PV] REQ-18
│
├── 5. ĐÁNH GIÁ THỰC NGHIỆM & PHÂN TÍCH LỖI (Nhóm D — D4)
│   ├── 5.1 Pipeline đánh giá tự động đa chỉ số (Pass@1, Tool Error)      [LÕI]      REQ-19
│   ├── 5.2 Thực nghiệm Ablation Study (5 cấu hình đối chứng)             [LÕI]      REQ-20
│   └── 5.3 Phân tích định tính lỗi & nghiên cứu tình huống               [LÕI]      REQ-21
│
├── 6. TÁI LẬP, THEO DÕI THỰC NGHIỆM & DEMO (Nhóm E — D5)
│   ├── 6.1 Đảm bảo tái lập & theo dõi thực nghiệm (Config, Seed, Log)    [LÕI]      REQ-22
│   ├── 6.2 Giao diện Web Demo tương tác (Gradio / Streamlit)             [DỰ PHÒNG] REQ-23
│   ├── 6.3 Đóng gói dịch vụ REST API (FastAPI + Docker)                  [NGOÀI PV] REQ-24
│   └── 6.4 Nền tảng SaaS đa người dùng, phân quyền & thanh toán          [NGOÀI PV] REQ-25
│
└── 7. TÀI LIỆU, BÁO CÁO & SLIDE BẢO VỆ (Nhóm F — D5, D6)
    ├── 7.1 Soạn tài liệu kỹ thuật & hướng dẫn sử dụng mã nguồn           [LÕI]      REQ-26
    └── 7.2 Hoàn thiện báo cáo khoa học tổng kết & Slide bảo vệ           [LÕI]      REQ-27
```

> **Ghi chú ký hiệu trạng thái:**
> - **[LÕI] (In-Scope):** Hạng mục lõi bắt buộc hoàn thành để bàn giao đầy đủ `D1`–`D6`.
> - **[DỰ PHÒNG] (Dự phòng / Mở rộng):** Hạng mục có giá trị gia tăng (`REQ-04`, `REQ-17`, `REQ-23`), chỉ triển khai sau Mốc 2 khi đủ điều kiện tại Scope Statement và có CR Mức 2 được duyệt.
> - **[NGOÀI PV] (`CR` / `Won't`):** Không thực hiện trong baseline hiện tại; mọi đề xuất đưa vào triển khai bắt buộc phải đi qua quy trình Change Request ở Phần 4 của `04_raci_va_kiem_soat_pham_vi.md`.

**Thống kê:** 7 hạng mục cấp 2 · **31 gói công việc cấp 3** = 4 (Khởi tạo) + 27 (`REQ-01`–`REQ-27`), trong đó **24 gói thực thi** (21 [LÕI] + 3 [DỰ PHÒNG]) và **7 gói [NGOÀI PV]** không phân bổ nguồn lực.

---

## Phần 3. Từ Điển WBS (WBS Dictionary)

### 3.1. Hạng mục 1 — Khởi tạo & Quản trị phạm vi

| Mã WBS | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
| :--- | :--- | :--- | :--- |
| **1.1** | Tổng quan, Mục tiêu SMART & Stakeholders | Nêu bối cảnh, bài toán ảo giác tính toán/sai số tích lũy của LLM khi giải Giải tích; viết mục tiêu theo tiêu chí SMART; xác định các bên liên quan (GVHD, nhóm, cộng đồng nghiên cứu…). | `01_tong_quan_va_muc_tieu.md` |
| **1.2** | Tuyên bố phạm vi dự án | Xác định Deliverables `D1`–`D6`, tiêu chí nghiệm thu, ranh giới In-Scope / Out-of-Scope, giả định và ràng buộc (12 tuần, 5 thành viên, 1–2 GPU 24–80GB). | `02_tuyen_bo_pham_vi.md` |
| **1.3** | Phân rã WBS & Từ điển WBS | Phân rã công việc 3 cấp, mô tả từng gói, gắn mã `REQ`, sản phẩm, mốc thời gian và phụ thuộc. | `03_wbs_phan_ra_cong_viec.md` |
| **1.4** | Ma trận RACI & Quy trình kiểm soát phạm vi | Ánh xạ trách nhiệm R/A/C/I cho từng gói WBS; thiết kế quy trình Change Request, CCB, Scope Change Log. | `04_raci_va_kiem_soat_pham_vi.md` |

### 3.2. Hạng mục 2 — Dữ liệu Giải tích (Nhóm A — `D1`)

| Mã WBS | Mã REQ | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
| :--- | :---: | :--- | :--- | :--- |
| **2.1** | `REQ-01` | Thu thập & lọc dữ liệu Giải tích một biến | Thu thập bộ dữ liệu công khai về Giới hạn, Đạo hàm, Tích phân, Chuỗi số, PTVP cấp 1; lọc trùng, loại mẫu lỗi; chia `train`/`val`/`test`, kiểm tra không rò rỉ dữ liệu (*data leakage*). | Tập dữ liệu chuẩn hóa 2.000–5.000+ mẫu |
| **2.2** | `REQ-02` | Chuẩn hóa định dạng bài toán & đáp án LaTeX | Viết script chuẩn hóa đề bài và đáp án về LaTeX chuẩn, đáp án đặt trong `\boxed{...}`; kiểm tra khả năng parse qua bộ chuyển đổi ký hiệu. | Script chuẩn hóa & tỷ lệ parse > 95% |
| **2.3** | `REQ-03` | Bộ sinh bài toán Giải tích tự động bằng SymPy | Xây dựng generator tạo bài toán theo mẫu (đạo hàm, tích phân, giới hạn…) kèm đáp án chuẩn do SymPy tính; loại trùng với tập test. | Generator tạo ≥ 3.000 mẫu không trùng test |
| **2.4** | `REQ-04` | Tập kiểm thử song ngữ Anh–Việt *(dự phòng)* | Dịch và hiệu đính thủ công các bài toán test sang tiếng Việt; kiểm tra tính nhất quán đáp án LaTeX. Chỉ thực hiện sau Mốc 2 nếu đủ điều kiện và CR Mức 2 được duyệt. | Tập test tiếng Việt ≥ 200 bài đã hiệu đính |
| **2.5** | `REQ-05` | Giải tích nhiều biến nâng cao & PTVP cấp cao *(ngoài PV)* | Không thực hiện. Chỉ kích hoạt qua Change Request Mức 3 có đồng ý của GVHD. | *Không có đầu ra trong baseline* |
| **2.6** | `REQ-06` | Đầu vào ảnh công thức (OCR / Multimodal) *(ngoài PV)* | Không thực hiện. Loại trừ theo mục 2.3 của `02_tuyen_bo_pham_vi.md`; chỉ xem xét qua CR Mức 3. | *Không có đầu ra trong baseline* |

### 3.3. Hạng mục 3 — Cầu nối Tính toán ký hiệu & Sandbox (Nhóm B — `D2`)

| Mã WBS | Mã REQ | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
| :--- | :---: | :--- | :--- | :--- |
| **3.1** | `REQ-07` | Module chuyển đổi LaTeX → SymPy | Tích hợp `latex2sympy2` / `math-verify`, xử lý các biến thể ký hiệu LaTeX thường gặp trong Giải tích; viết unit test. | Parser + bộ unit test |
| **3.2** | `REQ-08` | Bộ kiểm chứng tương đương ký hiệu (Symbolic Verifier) | Chuẩn hóa biểu thức, kiểm tra tương đương toán học (ví dụ `\frac{1}{2}x` ≡ `\frac{x}{2}`) và so sánh số học; giảm *false negative* khi chấm thưởng. | Verifier xử lý biểu thức tương đương & số học |
| **3.3** | `REQ-09` | Giao diện gọi công cụ SymPy cho LLM (Tool-use) | Quy định định dạng lời gọi công cụ (thẻ `<sympy>` hoặc JSON tool call), viết parser trích xuất và thực thi lời gọi, trả kết quả về cho mô hình. | Chuẩn `<sympy>` / JSON tool call & parser gọi hàm |
| **3.4** | `REQ-10` | Cô lập Sandbox & giới hạn tài nguyên | Chạy mã Python/SymPy do LLM sinh trong tiến trình cô lập, có *timeout* (2–5 giây), giới hạn bộ nhớ, chặn truy cập OS/mạng/file; xử lý vòng lặp vô hạn và lỗi cú pháp. | Tiến trình sandbox có timeout & chặn OS |
| **3.5** | `REQ-11` | Chứng minh định lý hình thức Lean 4 *(ngoài PV)* | Không thực hiện (`Won't`). Loại trừ theo mục 2.3 của `02_tuyen_bo_pham_vi.md`. | *Không có đầu ra trong baseline* |

### 3.4. Hạng mục 4 — Mô hình nền, Reward & Huấn luyện RLVR (Nhóm C — `D3`, `D4`)

| Mã WBS | Mã REQ | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
| :--- | :---: | :--- | :--- | :--- |
| **4.1** | `REQ-12` | Baseline LLM 3B–7B & đánh giá Zero-shot/CoT | Chọn mô hình nền (ví dụ dòng `Qwen2.5-Math` / `Llama-3`), thiết lập inference, đo điểm Baseline trên tập test. | Cấu hình inference & bảng điểm Baseline |
| **4.2** | `REQ-13` | Cold-start SFT (LoRA/QLoRA) định dạng gọi công cụ | Tinh chỉnh có giám sát để mô hình quen định dạng lập luận + gọi tool trước khi RL. | Checkpoint SFT tuân thủ gọi tool > 90% |
| **4.3** | `REQ-14` | Hàm phần thưởng đa thành phần | Thiết kế reward gồm Outcome (đáp án đúng qua Verifier) + Format/Tool; kiểm tra chống *reward hacking*; chạy ổn định theo batch. | Module Reward Function chạy ổn định theo batch |
| **4.4** | `REQ-15` | Huấn luyện RLVR (GRPO/PPO) với SymPy Verifier | Chạy RL trên 1–2 GPU với LoRA/QLoRA, gradient checkpointing; theo dõi đường hội tụ reward, lưu checkpoint tốt nhất. | Pipeline RL hội tụ ổn định & checkpoint tốt nhất |
| **4.5** | `REQ-16` | Process Reward Model (PRM) *(ngoài PV)* | Không thực hiện. Chỉ xem xét qua CR Mức 3 khi `REQ-15` vượt tiến độ. | *Không có đầu ra trong baseline* |
| **4.6** | `REQ-17` | RL đa lượt tương tác công cụ *(dự phòng)* | Cho phép mô hình tự sửa lỗi cú pháp/tính toán trong tối đa $N$ lượt. Chỉ xem xét sau Mốc 2 khi RLVR đơn lượt đã hội tụ; cần CR Mức 2 được duyệt. | Mô hình tự sửa lỗi trong $N$ lượt |
| **4.7** | `REQ-18` | Pre-training LLM từ đầu *(ngoài PV)* | Không thực hiện (`Won't`). Vượt giới hạn 1–2 GPU (24–80GB). | *Không có đầu ra trong baseline* |

### 3.5. Hạng mục 5 — Đánh giá thực nghiệm & Phân tích lỗi (Nhóm D — `D4`)

| Mã WBS | Mã REQ | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
| :--- | :---: | :--- | :--- | :--- |
| **5.1** | `REQ-19` | Pipeline đánh giá tự động đa chỉ số | Viết script đánh giá tự động tính `Pass@1`, tỷ lệ lỗi gọi công cụ và tỷ lệ timeout Sandbox cho Baseline / SFT / RL + SymPy. | Script đánh giá xuất JSON/CSV một lệnh |
| **5.2** | `REQ-20` | Ablation Study (5 cấu hình đối chứng) | Chạy các cấu hình đối chứng về RL và SymPy; tổng hợp số liệu; kiểm tra mục tiêu `Pass@1` cao hơn Baseline +10% đến +15%. | Bảng số liệu định lượng (`Pass@1` tăng +10–15%) |
| **5.3** | `REQ-21` | Phân tích định tính lỗi & nghiên cứu tình huống | Phân loại lỗi điển hình, chọn các ví dụ trước/sau RL để đối chiếu. | Phân loại lỗi & bộ ví dụ đối chiếu trước/sau RL |

### 3.6. Hạng mục 6 — Tái lập, Theo dõi thực nghiệm & Demo (Nhóm E — `D5`)

| Mã WBS | Mã REQ | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
| :--- | :---: | :--- | :--- | :--- |
| **6.1** | `REQ-22` | Tái lập & theo dõi thực nghiệm | Quản lý cấu hình, seed, nhật ký huấn luyện; ghim phiên bản thư viện; theo dõi bằng W&B/TensorBoard. | File YAML/JSON, `requirements.txt`, log W&B/TB |
| **6.2** | `REQ-23` | Web Demo tương tác *(dự phòng)* | Xây giao diện Gradio/Streamlit nhập đề bài, hiển thị LaTeX/KaTeX và lời gọi SymPy. Chỉ thực hiện sau Mốc 2 nếu đủ điều kiện tại Scope Statement và có CR Mức 2 được duyệt. | Web Demo nội bộ nhẹ |
| **6.3** | `REQ-24` | REST API (FastAPI + Docker) *(ngoài PV)* | Không thực hiện; chỉ làm nếu Web Demo xong sớm và có CR Mức 2 được duyệt. | *Không có đầu ra trong baseline* |
| **6.4** | `REQ-25` | Nền tảng SaaS đa người dùng *(ngoài PV)* | Không thực hiện (`Won't`). Loại trừ theo mục 2.3 của `02_tuyen_bo_pham_vi.md`. | *Không có đầu ra trong baseline* |

### 3.7. Hạng mục 7 — Tài liệu, Báo cáo & Slide bảo vệ (Nhóm F — `D5`, `D6`)

| Mã WBS | Mã REQ | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
| :--- | :---: | :--- | :--- | :--- |
| **7.1** | `REQ-26` | Tài liệu kỹ thuật & hướng dẫn sử dụng mã nguồn | Soạn `README.md`, sơ đồ kiến trúc, hướng dẫn cài đặt và chạy huấn luyện/đánh giá để người khác tái lập được. | `README.md`, sơ đồ kiến trúc & hướng dẫn chạy |
| **7.2** | `REQ-27` | Báo cáo khoa học tổng kết & Slide bảo vệ | Tổng hợp cơ sở lý thuyết, kiến trúc, kết quả, hạn chế; làm slide với số liệu đồng nhất 100% với `D4`, `D5`. | Báo cáo tổng kết (PDF/MD) & Slide thuyết trình |

---

## Phần 4. Phân Công Chịu Trách Nhiệm & Lịch Thực Hiện Theo Gói Công Việc

*(Người giữ `A` lấy đúng theo ma trận RACI trong `04_raci_va_kiem_soat_pham_vi.md`.)*

| Mã WBS | Gói công việc | Trạng thái | Sản phẩm | Người giữ `A` | Thời gian |
| :--- | :--- | :---: | :---: | :--- | :---: |
| 1.1 | Tổng quan, Mục tiêu SMART & Stakeholders | LÕI | — | Nguyễn Thị Như Ý | Tuần 1–2 |
| 1.2 | Tuyên bố phạm vi | LÕI | — | Nguyễn Thị Như Ý | Tuần 1–2 |
| 1.3 | WBS & Từ điển WBS | LÕI | — | Nguyễn Thị Như Ý | Tuần 1–2 |
| 1.4 | RACI & Kiểm soát phạm vi | LÕI | — | Nguyễn Thị Như Ý | Tuần 1–2 |
| 2.1 | Thu thập & lọc dữ liệu | LÕI | `D1` | Ngô Thị Thanh Vân | Tuần 2–3 |
| 2.2 | Chuẩn hóa LaTeX | LÕI | `D1` | Ngô Thị Thanh Vân | Tuần 2–4 |
| 2.3 | Bộ sinh bài toán SymPy | LÕI | `D1` | Ngô Thị Thanh Vân | Tuần 3–4 |
| 2.4 | Test song ngữ Anh–Việt | DỰ PHÒNG | `D1` | Ngô Thị Thanh Vân | Tuần 9–10 *(nếu kích hoạt)* |
| 3.1 | LaTeX → SymPy | LÕI | `D2` | Lê Việt Du | Tuần 2–3 |
| 3.2 | Symbolic Verifier | LÕI | `D2` | Lê Việt Du | Tuần 2–4 |
| 3.3 | Giao diện Tool-use | LÕI | `D2` | Lê Việt Du | Tuần 3–4 |
| 3.4 | Sandbox & giới hạn tài nguyên | LÕI | `D2` | Lê Việt Du | Tuần 3–4 |
| 4.1 | Baseline LLM & Zero-shot/CoT | LÕI | `D3`, `D4` | Nguyễn Thị Diệu | Tuần 3–4 |
| 4.2 | Cold-start SFT | LÕI | `D3` | Nguyễn Thị Diệu | Tuần 4–5 |
| 4.3 | Hàm phần thưởng | LÕI | `D3` | Nguyễn Thị Diệu | Tuần 4–5 |
| 4.4 | Huấn luyện RLVR (GRPO/PPO) | LÕI | `D3` | Nguyễn Thị Diệu | Tuần 5–8 |
| 4.6 | RL đa lượt | DỰ PHÒNG | `D3` | Nguyễn Thị Diệu | Tuần 9–10 *(nếu kích hoạt)* |
| 5.1 | Pipeline đánh giá tự động | LÕI | `D4` | Nguyễn Thị Hằng | Tuần 6–8 |
| 5.2 | Ablation Study | LÕI | `D4` | Nguyễn Thị Hằng | Tuần 8–10 |
| 5.3 | Phân tích lỗi & case study | LÕI | `D4` | Nguyễn Thị Hằng | Tuần 10–11 |
| 6.1 | Tái lập & theo dõi thực nghiệm | LÕI | `D5` | Nguyễn Thị Như Ý | Tuần 1–11 *(xuyên suốt)* |
| 6.2 | Web Demo | DỰ PHÒNG | — | Nguyễn Thị Hằng | Tuần 9–10 *(nếu kích hoạt)* |
| 7.1 | Tài liệu kỹ thuật & README | LÕI | `D5` | Nguyễn Thị Như Ý | Tuần 10–11 |
| 7.2 | Báo cáo tổng kết & Slide | LÕI | `D5`, `D6` | Nguyễn Thị Như Ý | Tuần 9–12 |

> Các gói `2.5`, `2.6`, `3.5`, `4.5`, `4.7`, `6.3`, `6.4` là **Ngoài phạm vi** nên không có lịch thực hiện và không phân bổ `R`.

---

## Phần 5. Phụ Thuộc Giữa Các Gói & Mốc Kiểm Soát (Milestone Gate)

### 5.1. Quan hệ phụ thuộc chính

| Gói công việc | Phụ thuộc vào | Lý do |
| :--- | :--- | :--- |
| `3.2` Verifier | `3.1` Parser LaTeX → SymPy | Verifier cần parse biểu thức trước khi so sánh tương đương. |
| `3.4` Sandbox | `3.3` Giao diện Tool-use | Sandbox thực thi mã sinh ra từ lời gọi công cụ. |
| `4.3` Reward Function | `3.2` Verifier | Reward Outcome dựa trên kết quả kiểm chứng. |
| `4.2` Cold-start SFT | `2.2` Dữ liệu chuẩn hóa, `3.3` Chuẩn Tool-use | Cần dữ liệu và định dạng gọi công cụ để SFT. |
| `4.4` Huấn luyện RLVR | `4.2`, `4.3`, `3.2`, `3.4` + **Mốc 1** | Verifier/Sandbox sai sẽ làm hỏng tín hiệu thưởng RL. |
| `5.1` Pipeline đánh giá | `4.1`, `2.1`–`2.2`, `3.2` | Cần Baseline, tập test và Verifier để chấm. |
| `5.2` Ablation Study | `4.4`, `5.1` | Cần mô hình đã huấn luyện và script đánh giá. |
| `5.3` Phân tích lỗi | `5.2` | Phân tích dựa trên kết quả thực nghiệm. |
| `7.2` Báo cáo & Slide | `5.2`, `5.3`, `7.1` | Số liệu phải đồng nhất với `D4`, `D5`. |

### 5.2. Milestone Gate Review (đồng bộ với `04_raci_va_kiem_soat_pham_vi.md`)

| Mốc | Thời điểm | Điều kiện đạt | Quyết định tại cổng |
| :-: | :-: | :--- | :--- |
| **Mốc 0** | Tuần 1–2 | Hoàn tất `1.1`–`1.4`, thống nhất Scope Baseline v1.0 (`CR-000`); khởi động `6.1`. | Chốt đường cơ sở phạm vi. |
| **Mốc 1** | Cuối Tuần 4 | `D1` lõi đạt parse > 95%, test hợp lệ 100%, không rò rỉ; Verifier (`3.2`) và Sandbox (`3.4`) vượt unit test; có bảng điểm Baseline (`4.1`). | Đủ điều kiện chuyển sang SFT/RLVR, tuân thủ các phụ thuộc ở mục 5.1. |
| **Mốc 2** | Cuối Tuần 8 | SFT tuân thủ gọi tool > 90%; RLVR đơn lượt (`4.4`) hội tụ và vượt Baseline (`4.1`); hoàn tất script đánh giá (`5.1`). | Xem xét `2.4`, `4.6`, `6.2` theo điều kiện tại Scope Statement; CR Mức 2 phải được duyệt trước khi triển khai. |
| **Mốc 3** | Cuối Tuần 11 | Hoàn tất 5 cấu hình Ablation (`5.2`), xác nhận KPI Pass@1 theo Scope Statement, phân tích lỗi (`5.3`), tài liệu tái lập (`6.1`, `7.1`), báo cáo & slide bản chính (`7.2`). | **Code Freeze** trước hạn nộp ≥ 1 tuần. |
| **Bảo vệ** | Tuần 12 | Hoàn chỉnh `7.2`; số liệu `D4`, `D5`, `D6` đồng nhất 100%. | Nghiệm thu, bảo vệ. |

---

## Phần 6. Bảng Truy Vết Sản Phẩm Bàn Giao → Gói Công Việc WBS

| Mã SP | Sản phẩm bàn giao (theo `02_tuyen_bo_pham_vi.md`) | Gói WBS đóng góp |
| :-: | :--- | :--- |
| **D1** | Bộ dữ liệu Giải tích chuẩn hóa | `2.1`, `2.2`, `2.3`, `2.4` *(dự phòng)* |
| **D2** | Cầu nối Tính toán ký hiệu & Sandbox SymPy | `3.1`, `3.2`, `3.3`, `3.4` |
| **D3** | Pipeline huấn luyện RLVR & Mô hình sau tinh chỉnh | `4.1`, `4.2`, `4.3`, `4.4`, `4.6` *(dự phòng)* |
| **D4** | Bộ đánh giá tự động & Kết quả thực nghiệm | `4.1`, `5.1`, `5.2`, `5.3` |
| **D5** | Báo cáo NCKH & Tài liệu hướng dẫn tái lập | `6.1`, `7.1`, `7.2` |
| **D6** | Slide bảo vệ đồ án | `7.2` |

---

