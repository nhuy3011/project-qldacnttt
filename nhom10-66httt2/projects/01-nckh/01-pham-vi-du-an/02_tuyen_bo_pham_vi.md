# 02. Tuyên Bố Phạm Vi Dự Án (Project Scope Statement)

## 1. Thông Tin Chung Dự Án

- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 4–5 thành viên)
- **Tên đề tài (Tiếng Việt):** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu
- **Tên đề tài (Tiếng Anh):** *Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*
- **Thời gian thực hiện dự kiến:** 12 tuần
- **Tóm tắt định hướng bài toán:** Khắc phục tình trạng ảo giác tính toán và sai số tích lũy qua nhiều bước của Mô hình ngôn ngữ lớn (LLM) khi giải toán Giải tích bằng cách kết hợp **Học tăng cường với phần thưởng kiểm chứng được (RLVR — Reinforcement Learning with Verifiable Rewards)** và **Tính toán ký hiệu (SymPy)**. Trong đó, **SymPy** đóng vai trò kép: vừa là *Công cụ thực thi (Symbolic Tool)* hỗ trợ tính toán chính xác trong lúc suy luận, vừa là *Bộ kiểm chứng phần thưởng (Symbolic Verifier)* để cấp tín hiệu thưởng tin cậy cho quá trình huấn luyện GRPO/PPO.

---

## 2. Phân Định Phạm Vi Dự Án (Scope Boundary)

### 2.1. Trong Phạm Vi (In-Scope)

Các hạng mục sau thuộc phạm vi cam kết thực hiện của nhóm trong dự án:

1. **Phạm vi kiến thức toán Giải tích (mức THPT nâng cao & Đại học năm nhất):**
   - Giới hạn hàm số và tính liên tục (*Limits & Continuity*).
   - Đạo hàm, vi phân và ứng dụng đạo hàm (cực trị, tính đơn điệu, quy tắc L'Hôpital).
   - Tích phân bất định, tích phân xác định và các ứng dụng cơ bản (tính diện tích, thể tích đơn giản).
   - Chuỗi số cơ bản và phương trình vi phân cấp 1 đơn giản.
2. **Ngôn ngữ và định dạng dữ liệu bài toán:**
   - Bài toán dạng văn bản kết hợp công thức toán học biểu diễn bằng **LaTeX** chuẩn hóa.
   - Sử dụng **tiếng Anh học thuật** làm ngôn ngữ chuẩn chính để đảm bảo tương thích với các bộ dữ liệu và mô hình nền hiện có; bài toán **tiếng Việt** được xem xét ở mức thử nghiệm mở rộng nếu đủ nguồn lực.
3. **Công nghệ và quy trình kỹ thuật cốt lõi:**
   - **Mô hình nền (Backbone LLM):** LLM mã nguồn mở chuyên toán hoặc đa dụng cỡ vừa **3B–7B tham số** (ví dụ dòng `Qwen2.5-Math` / `Llama-3`), áp dụng kỹ thuật tinh chỉnh tiết kiệm tham số (**LoRA / QLoRA**).
   - **Cầu nối Tính toán ký hiệu & Sandbox:** Python, thư viện **SymPy** cùng bộ phân tích cú pháp LaTeX (`latex2sympy2` / `math-verify`) để chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$, chuẩn hóa biểu thức, kiểm tra tương đương toán học và thực thi mã sinh ra trong môi trường **sandbox** cô lập có giới hạn thời gian (*timeout*) và bộ nhớ.
   - **Huấn luyện mô hình:** Áp dụng Học tăng cường với phần thưởng kiểm chứng được (**GRPO / PPO**, có thể kết hợp khởi tạo **SFT**) trên nền tảng PyTorch / HuggingFace / TRL / veRL hoặc tương đương.
   - **Đánh giá thực nghiệm:** So sánh định lượng (chỉ số **Pass@1**, tỷ lệ lỗi gọi công cụ) và phân tích định tính các dạng sai sót giữa mô hình **Baseline**, **SFT** (nếu có) và **RL + Symbolic Computation**.
4. **Sản phẩm bàn giao (Deliverables):**
   - Dữ liệu Giải tích đã chuẩn hóa, toàn bộ mã nguồn pipeline (xử lý dữ liệu, kiểm chứng SymPy, huấn luyện RL, đánh giá tự động), báo cáo thực nghiệm, tài liệu hướng dẫn cài đặt/tái lập và slide bảo vệ đồ án.

### 2.2. Ngoài Phạm Vi (Out-of-Scope)

Để đảm bảo tính khả thi trong 12 tuần với hạ tầng của nhóm, dự án **không** bao gồm các nội dung sau:

1. **Tiền huấn luyện LLM từ đầu (Pre-training from scratch):** Không thu thập dữ liệu web quy mô hàng nghìn tỷ token để huấn luyện mô hình ngôn ngữ nền mới.
2. **Các phân môn toán ngoài Giải tích cơ sở:** Không bao phủ Hình học phẳng/không gian đòi hỏi trực quan hình vẽ, Tổ hợp – Xác suất nâng cao, Lý thuyết số chuyên sâu, Đại số trừu tượng, hay Giải tích hàm / Giải tích phức nâng cao.
3. **Chứng minh định lý hình thức (Formal Theorem Proving):** Không xây dựng hệ thống sinh và kiểm tra chứng minh hình thức bằng các ngôn ngữ như Lean 4, Coq hay Isabelle.
4. **Đầu vào đa phương thức (Multimodal / OCR / Audio):** Không hỗ trợ nhận dạng đề bài từ ảnh chụp, tệp PDF scan, chữ viết tay hoặc giọng nói.
5. **Sản phẩm thương mại quy mô lớn:** Không xây dựng nền tảng SaaS đa người dùng, hệ thống quản lý lớp học hoàn chỉnh, cổng thanh toán hay hạ tầng phân tán quy mô công nghiệp.

---

## 3. Danh Mục Sản Phẩm Bàn Giao Và Tiêu Chí Nghiệm Thu (Deliverables & Acceptance Criteria)

| Mã SP | Sản phẩm bàn giao (Deliverable) | Mô tả chi tiết đầu ra | Tiêu chí nghiệm thu (Acceptance Criteria) |
| :---: | :--- | :--- | :--- |
| **D1** | **Bộ dữ liệu Giải tích chuẩn hóa** | Tập dữ liệu huấn luyện (train/val) và kiểm thử (test) các bài toán Giải tích theo 4 nhóm chủ đề In-Scope, đáp án chuẩn định dạng LaTeX. | - Phân tách rõ tập train/val/test, không trùng lặp mẫu gây rò rỉ dữ liệu (*data leakage*).<br>- 100% mẫu trong tập kiểm thử có đáp án chuẩn LaTeX hợp lệ và parse được qua bộ chuẩn hóa ký hiệu. |
| **D2** | **Cầu nối Tính toán ký hiệu & Sandbox SymPy** | Module chuyển đổi $\text{LaTeX} \leftrightarrow \text{SymPy}$, bộ kiểm chứng tương đương toán học (*Symbolic Verifier*) và sandbox thực thi mã Python/SymPy (*Symbolic Tool*). | - Kiểm tra đúng tính tương đương của các cách viết LaTeX khác nhau (ví dụ `\frac{1}{2}x` và `\frac{x}{2}`) qua bộ test đơn vị, hạn chế *false negative* khi chấm thưởng.<br>- Sandbox áp dụng cơ chế *timeout* và giới hạn bộ nhớ, không làm treo pipeline khi gặp vòng lặp vô hạn hoặc mã lỗi cú pháp. |
| **D3** | **Pipeline huấn luyện RLVR & Mô hình sau tinh chỉnh** | Mã nguồn huấn luyện RL (GRPO/PPO, kèm cấu hình SFT khởi tạo nếu áp dụng), cấu hình LoRA/QLoRA và trọng số/adapter của mô hình đã huấn luyện. | - Pipeline chạy hoàn tất chu kỳ huấn luyện trên hạ tầng 1–2 GPU mục tiêu mà không lỗi tràn bộ nhớ.<br>- Lưu đầy đủ checkpoint/adapter, tệp cấu hình siêu tham số và nhật ký hội tụ phần thưởng (*reward logs*). |
| **D4** | **Bộ đánh giá tự động & Kết quả thực nghiệm** | Kịch bản đánh giá tự động, bảng số liệu đối chiếu (Baseline, SFT nếu có, RL + Symbolic Computation) và phân tích lỗi định tính. | - Báo cáo đầy đủ chỉ số **Pass@1**, tỷ lệ lỗi công cụ và phân loại lỗi điển hình.<br>- Mô hình huấn luyện bằng **RL + Tính toán ký hiệu** đạt độ chính xác **Pass@1 cao hơn Baseline tối thiểu +10% đến +15%** trên tập kiểm thử Giải tích. |
| **D5** | **Báo cáo NCKH & Tài liệu hướng dẫn tái lập** | Báo cáo tổng kết nghiên cứu và tài liệu hướng dẫn cài đặt môi trường, cấu trúc thư mục, cách chạy huấn luyện/đánh giá (`README.md` / docs). | - Trình bày đầy đủ cơ sở lý thuyết, kiến trúc giải pháp, kết quả thực nghiệm và hạn chế.<br>- Người đánh giá có thể cài đặt và tái lập quy trình đánh giá dựa trên hướng dẫn và cấu hình đi kèm. |
| **D6** | **Slide bảo vệ đồ án** | Bộ slide trình bày tóm tắt bài toán, phương pháp RLVR + SymPy, kết quả thực nghiệm và hướng phát triển. | - Đầy đủ cấu trúc báo cáo khoa học, số liệu đồng nhất 100% với Báo cáo (D5) và Kết quả thực nghiệm (D4). |

---

## 4. Các Giả Định (Assumptions)

1. **Khả dụng hạ tầng tính toán:** Hạ tầng 1–2 GPU nghiên cứu (VRAM 24GB–80GB) hoạt động ổn định và sẵn sàng phục vụ nhóm trong giai đoạn thử nghiệm và huấn luyện mô hình.
2. **Tương thích mã nguồn mở:** Các mô hình nền (như `Qwen2.5-Math`, `Llama-3` cỡ 3B–7B) và thư viện mã nguồn mở (`PyTorch`, `HuggingFace`, `TRL` / `veRL`, `SymPy`, `latex2sympy2` / `math-verify`) tương thích với nhau và được phép sử dụng cho mục đích nghiên cứu học thuật.
3. **Nguồn dữ liệu Giải tích:** Các tập dữ liệu bài toán Giải tích công khai có sẵn đủ về số lượng và chất lượng để làm sạch, chuẩn hóa về định dạng LaTeX tương thích với SymPy.
4. **Tính sẵn sàng của nhân lực:** Cả 4–5 thành viên duy trì tiến độ phối hợp xuyên suốt 12 tuần và tuân thủ quy trình làm việc nhóm trên Git.

---

## 5. Các Ràng Buộc (Constraints)

1. **Ràng buộc về thời gian (Time):** Toàn bộ dự án từ khâu khảo sát, chuẩn bị dữ liệu, xây dựng cầu nối SymPy, huấn luyện RL đến đánh giá và hoàn thiện báo cáo phải gói gọn trong **12 tuần**.
2. **Ràng buộc về nhân lực (Resources):** Nhóm gồm **4–5 thành viên** sinh viên, cần phân chia công việc song song rõ ràng giữa xử lý dữ liệu, phát triển sandbox/verifier, huấn luyện mô hình và tổng hợp báo cáo.
3. **Ràng buộc về phần cứng & công nghệ (Technology & Hardware):**
   - Bị giới hạn trong **1–2 GPU (VRAM 24GB–80GB)**, nên bắt buộc sử dụng mô hình kích thước 3B–7B kết hợp các kỹ thuật tối ưu bộ nhớ (**LoRA/QLoRA, gradient checkpointing, quantization** khi cần).
   - **An toàn thực thi:** Mã Python/SymPy do LLM sinh ra có thể chứa lỗi cú pháp hoặc vòng lặp vô hạn, bắt buộc chạy trong môi trường **sandbox** cô lập có *timeout* và giới hạn tài nguyên.
   - **Độ tin cậy của Parser:** Biểu thức LaTeX có nhiều cách viết tương đương về mặt toán học; bắt buộc có bước chuẩn hóa trước khi cấp thưởng RL để tránh cấp thưởng sai (*false negative*).
4. **Ràng buộc quy chuẩn dự án học phần:** Toàn bộ tài liệu và mã nguồn quản lý dự án phải tuân thủ cấu trúc thư mục và quy trình `git commit`/`push` trên nhánh `nhom10-66httt2`.

---

## 6. Tiêu Chí Thành Công Tổng Thể (Success Criteria)

Dự án được đánh giá là hoàn thành mục tiêu phạm vi khi thỏa mãn đồng thời 3 tiêu chí sau:

1. **Bộ kiểm chứng ký hiệu hoạt động tin cậy:** Chuyển đổi và kiểm tra tương đương biểu thức Giải tích chính xác, không làm gián đoạn hoặc treo pipeline huấn luyện nhờ cơ chế *timeout* và *sandbox*.
2. **Cải thiện năng lực lập luận rõ rệt:** Mô hình huấn luyện bằng RL + Tính toán ký hiệu đạt **Pass@1** cao hơn mô hình Baseline tối thiểu **+10% đến +15%** trên tập kiểm thử Giải tích.
3. **Tính tái lập và minh bạch:** Toàn bộ quy trình đánh giá, cấu hình huấn luyện và kết quả thực nghiệm được ghi chép đầy đủ, có thể chạy lại để kiểm chứng.
