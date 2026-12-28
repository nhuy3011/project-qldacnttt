# 05. Dự Toán Chi Phí và Hạ Tầng (Cost Estimation & Infrastructure Budget)

- **Thuộc nhiệm vụ:** `TASK 03 — Ước lượng nguồn lực và Đánh giá nguồn lực dự án NCKH`
- **Nhóm thực hiện:** `nhom10-66httt2` (Quy mô: 5 thành viên)
- **Giảng viên hướng dẫn (GVHD):** Đỗ Oanh Cường
- **Tên đề tài NCKH:** Nâng cao năng lực lập luận toán Giải tích của Mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu (*Enhancing Calculus Mathematical Reasoning of Large Language Models via Reinforcement Learning and Symbolic Computation*)
- **Khung thời gian thực hiện:** 12 tuần
- **Người phụ trách chính:** Nguyễn Thị Như Ý (`PM`) — phối hợp Nguyễn Thị Diệu (`ML/RL`), Ngô Thị Thanh Vân (`Data`), Lê Việt Du (`SymPy`), Nguyễn Thị Hằng (`QA/Scope`).

## Phần 1. Mục Đích và Nguyên Tắc Lập Dự Toán

### 1.1. Mục đích

Tài liệu này xác định và lượng hóa toàn bộ chi phí cần thiết để triển khai đề tài NCKH trong 12 tuần, bao gồm:

1. **Chi phí nhân lực (Human Resource Cost):** Quy đổi giờ công kỳ vọng của 5 thành viên theo đơn giá giả định tương ứng với vai trò.
2. **Chi phí hạ tầng tính toán (Hardware & Compute Cost):** Máy tính cá nhân, GPU nghiên cứu, Cloud GPU dự phòng và lưu trữ checkpoint.
3. **Chi phí phần mềm và dữ liệu (Software & Data Cost):** Các thư viện AI, RLVR, SymPy, mô hình nền và bộ dữ liệu Giải tích.
4. **Chi phí trực tiếp khác (Direct Costs):** In ấn báo cáo, tài liệu và chuẩn bị bảo vệ.
5. **Quỹ dự phòng rủi ro (Contingency Reserve):** Dành cho các tình huống phát sinh về GPU, Cloud và các chi phí ngoài dự kiến.

### 1.2. Nguyên tắc lập dự toán

- Áp dụng phương pháp **Bottom-Up Estimation**, tổng hợp chi phí từ từng nhóm nguồn lực và gói công việc.
- Chi phí nhân công được tính theo giờ công kỳ vọng `E` sau khi cân bằng nguồn lực ở tệp `03`.
- Sử dụng đơn giá nhân công quy đổi đã thống nhất tại tệp `01`, mục 4.3.
- Phân biệt rõ **chi phí kinh tế quy đổi** (bao gồm nhân công) và **ngân sách tiền mặt thực chi** (chỉ bao gồm khoản tiền thực tế phải thanh toán).
- Ưu tiên sử dụng hạ tầng Lab, phần mềm mã nguồn mở và dịch vụ miễn phí để giảm ngân sách.
- Áp dụng `Contingency Reserve = 15%`, tách thành dòng riêng, không cộng trùng vào các khoản chi phí cơ sở.

### 1.3. Các tham số và giả định dự toán

| Tham số | Giá trị áp dụng | Ghi chú |
| :--- | :---: | :--- |
| Thời gian dự án | 12 tuần | 3 giai đoạn, mỗi giai đoạn 4 tuần |
| Số thành viên | 5 người | Nhóm `nhom10-66httt2` |
| Focus Factor | `0.75` | Đã áp dụng tại tệp `01` |
| Tổng giờ công cơ sở | `500.00 h` | Sau cân bằng nguồn lực |
| Quỹ dự phòng giờ công | `15% = 75.00 h` | Tách riêng |
| Tổng giờ công kể cả dự phòng | `575.00 h` | Không vượt Capacity 630 h |
| Hạ tầng GPU mục tiêu | 1–2 GPU | VRAM 24GB–80GB |
| Dung lượng lưu trữ | 50–100 GB | Google Drive / HuggingFace Hub |
| Tỷ lệ dự phòng ngân sách | `15%` | Áp dụng cho chi phí trực tiếp |

> **Lưu ý:** Đơn giá thuê Cloud GPU trong tài liệu là giả định phục vụ lập kế hoạch, không phải báo giá xác nhận từ nhà cung cấp. Nhóm sẽ cập nhật lại nếu có báo giá thực tế hoặc được cấp tài nguyên GPU từ phòng Lab.

---

## Phần 2. Dự Toán Chi Phí Nhân Lực (Human Resource Cost)

### 2.1. Cơ sở tính toán

Chi phí nhân công được quy đổi theo công thức:

```text
Chi phí nhân công = Tổng giờ công kỳ vọng E × Đơn giá (VNĐ/giờ)
```

Đơn giá nhân công giả định được kế thừa từ tệp `01_co_cau_va_nang_luc_nguon_luc.md`:

| Vai trò | Đơn giá quy đổi |
| :--- | ---: |
| PM – Quản lý dự án | 80.000 VNĐ/giờ |
| ML/RL – Kỹ sư AI | 80.000 VNĐ/giờ |
| SymPy – Kỹ sư tính toán ký hiệu | 80.000 VNĐ/giờ |
| Data – Kỹ sư dữ liệu | 70.000 VNĐ/giờ |
| QA/Scope – Kiểm thử và đánh giá | 70.000 VNĐ/giờ |

### 2.2. Bảng dự toán chi phí nhân công theo thành viên

Sử dụng kết quả phân bổ sau cân bằng tại `03_danh_gia_va_can_bang_nguon_luc.md`, bảng 3.3:

| STT | Thành viên | Vai trò | Giờ công `E` (h) | Đơn giá (VNĐ/h) | Thành tiền (VNĐ) |
| :-: | :--- | :--- | ---: | ---: | ---: |
| 1 | Nguyễn Thị Như Ý | PM | 95.00 | 80.000 | 7.600.000 |
| 2 | Ngô Thị Thanh Vân | Data | 94.00 | 70.000 | 6.580.000 |
| 3 | Lê Việt Du | SymPy | 100.50 | 80.000 | 8.040.000 |
| 4 | Nguyễn Thị Diệu | ML/RL | 106.50 | 80.000 | 8.520.000 |
| 5 | Nguyễn Thị Hằng | QA/Scope | 104.00 | 70.000 | 7.280.000 |
| | **TỔNG CỘNG** | **5 thành viên** | **500.00** | — | **38.020.000** |

### 2.3. Quỹ dự phòng chi phí nhân công

Theo quy định `Contingency Reserve = 15%`:

```text
Chi phí nhân công cơ sở = 38.020.000 VNĐ

Chi phí dự phòng nhân công
= 38.020.000 × 15%
= 5.703.000 VNĐ

Tổng chi phí nhân công kể cả dự phòng
= 38.020.000 + 5.703.000
= 43.723.000 VNĐ
```

| Khoản mục | Giờ công | Chi phí (VNĐ) |
| :--- | ---: | ---: |
| Nhân công cơ sở | 500.00 h | 38.020.000 |
| Dự phòng nhân công (15%) | 75.00 h | 5.703.000 |
| **TỔNG NHÂN CÔNG** | **575.00 h** | **43.723.000** |

> Chi phí nhân công là chi phí kinh tế quy đổi để phục vụ thực hành quản lý dự án CNTT, không đồng nghĩa nhóm phải trả lương thực tế cho các thành viên.

---

## Phần 3. Dự Toán Chi Phí Hạ Tầng và GPU (Hardware & Compute Cost)

### 3.1. Danh mục hạ tầng sử dụng

| STT | Hạng mục | Quy mô / Cấu hình | Mục đích | Hình thức sử dụng |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Laptop cá nhân | 5 máy: Core i7, RAM 16 GB, lưu trữ 512 GB/máy theo PM xác nhận; GPU/VRAM chưa kiểm kê | Viết code, xử lý dữ liệu, tài liệu, Unit Test | Tận dụng thiết bị sẵn có |
| 2 | GPU nghiên cứu | 1–2 GPU, VRAM 24GB–80GB | Baseline, SFT, RLVR, Ablation | Ưu tiên Lab/Server |
| 3 | Kaggle GPU | Tối đa 30 giờ/tuần/tài khoản theo giả định tài liệu đầu vào | Chạy thử nghiệm và dự phòng | Miễn phí theo hạn mức |
| 4 | Google Colab | Free/Pro tùy hạn mức | Kiểm tra pipeline, chạy thử nghiệm nhỏ | Ưu tiên Free |
| 5 | Google Drive / HuggingFace Hub | 50–100 GB | Lưu dữ liệu, adapter và checkpoint | Ưu tiên gói miễn phí |

**Nguyên tắc sử dụng:** Laptop cá nhân chỉ phục vụ xử lý dữ liệu, viết mã, kiểm thử và soạn tài liệu. Các tác vụ fine-tune LLM 3B–7B và RLVR được thực hiện trên GPU có VRAM phù hợp.

### 3.2. Ước lượng nhu cầu sử dụng GPU

Nhóm dự kiến sử dụng GPU cho 4 nhóm công việc kỹ thuật chính. Bảng dưới đây là kế hoạch phân bổ GPU-hours ban đầu, không phải số giờ đã chạy thực tế.

| STT | Giai đoạn / Công việc | GPU-hours dự kiến | Mục đích |
| :-: | :--- | ---: | :--- |
| 1 | Baseline LLM | 12 | Chạy inference và đánh giá Zero-shot/CoT |
| 2 | Cold-start SFT | 24 | Fine-tune bằng LoRA/QLoRA |
| 3 | Huấn luyện RLVR | 48 | Thực nghiệm GRPO/PPO với SymPy Verifier |
| 4 | Ablation Study | 36 | Đánh giá 5 cấu hình đối chứng |
| | **TỔNG NHU CẦU GPU** | **120 GPU-hours** | **Kế hoạch cơ sở** |

Quy ước: `1 GPU-hour` là sử dụng một GPU trong một giờ. Nếu sử dụng đồng thời 2 GPU trong 1 giờ thì ghi nhận 2 GPU-hours.

### 3.3. Dự toán chi phí GPU

Nhóm ưu tiên sử dụng GPU của phòng Lab hoặc Server nghiên cứu để giảm chi phí thuê ngoài.

Trong trường hợp không có đủ tài nguyên Lab/miễn phí, nhóm dự kiến thuê Cloud tối đa 20 GPU-hours để bù vào nhu cầu cơ sở 120 GPU-hours, không cộng thành 140. Lab chưa xác nhận cấp phát; nếu thiếu trên 20 GPU-hours cần CR và kiểm tra ngân sách/tiến độ.

Giả định đơn giá lập ngân sách:

```text
Đơn giá Cloud GPU dự kiến = 30.000 VNĐ/GPU-hour

Số giờ Cloud GPU dự phòng = 20 GPU-hours

Chi phí Cloud GPU dự phòng
= 20 × 30.000
= 600.000 VNĐ
```

| Hạng mục | Số lượng | Đơn giá | Thành tiền |
| :--- | ---: | ---: | ---: |
| GPU Lab/Server và GPU miễn phí | Mục tiêu 100–120 GPU-hours trong tổng 120 (tùy Cloud thực thuê) | 0 VNĐ (giả định được cấp/miễn phí) | 0 VNĐ |
| Cloud GPU bù thiếu hụt (trần dự toán) | tối đa 20 GPU-hours | 30.000 VNĐ | 600.000 VNĐ |
| Kaggle GPU miễn phí | Theo hạn mức | 0 VNĐ | 0 VNĐ |
| Google Colab Free | Theo hạn mức | 0 VNĐ | 0 VNĐ |
| **TỔNG CHI PHÍ GPU DỰ KIẾN** | | | **600.000 VNĐ** |

> **Điều kiện:** Khoản 600.000 VNĐ là ngân sách dự phòng thuê Cloud GPU nếu tài nguyên Lab và miễn phí không đáp ứng. Nếu được cấp đủ GPU miễn phí, khoản này không phát sinh.

### 3.4. Chi phí lưu trữ và đồng bộ

| Hạng mục | Dung lượng dự kiến | Đơn giá dự kiến | Thành tiền |
| :--- | :---: | :---: | ---: |
| GitHub | Mã nguồn và tài liệu | 0 VNĐ | 0 VNĐ |
| Google Drive Free | Lưu dữ liệu và checkpoint trong hạn mức | 0 VNĐ | 0 VNĐ |
| HuggingFace Hub | Lưu mô hình và adapter trong hạn mức | 0 VNĐ | 0 VNĐ |
| Dịch vụ lưu trữ trả phí | Chỉ sử dụng nếu vượt hạn mức miễn phí | Chưa phát sinh | 0 VNĐ |
| **TỔNG CỘNG** | | | **0 VNĐ** |

Nhóm cần thường xuyên lưu checkpoint, cấu hình YAML/JSON và log thực nghiệm để tránh mất dữ liệu khi phiên chạy GPU hoặc Cloud bị ngắt.

---

## Phần 4. Dự Toán Phần Mềm, Dữ Liệu và Chi Phí Khác

### 4.1. Chi phí phần mềm và thư viện

Đề tài ưu tiên công nghệ mã nguồn mở, hạn chế tối đa chi phí bản quyền.

| STT | Công cụ / Thư viện | Mục đích | Chi phí dự kiến |
| :-: | :--- | :--- | ---: |
| 1 | Python ≥ 3.10 | Môi trường lập trình | 0 VNĐ |
| 2 | PyTorch | Xây dựng và huấn luyện mô hình | 0 VNĐ |
| 3 | HuggingFace Transformers | Tích hợp LLM | 0 VNĐ |
| 4 | PEFT, LoRA/QLoRA | Fine-tune mô hình | 0 VNĐ |
| 5 | TRL / veRL | Huấn luyện RLVR | 0 VNĐ |
| 6 | SymPy | Tính toán ký hiệu | 0 VNĐ |
| 7 | latex2sympy2 / math-verify | Chuyển đổi và kiểm chứng biểu thức | 0 VNĐ |
| 8 | Git / GitHub Projects | Quản lý mã nguồn và tiến độ | 0 VNĐ |
| 9 | VS Code | Môi trường phát triển | 0 VNĐ |
| 10 | TensorBoard / W&B | Theo dõi thực nghiệm | 0 VNĐ |
| 11 | Qwen2.5-Math / Llama-3 | Mô hình nền mã nguồn mở | 0 VNĐ |
| | **TỔNG CỘNG** | | **0 VNĐ** |

*Ghi chú: Chi phí 0 VNĐ là giả định sử dụng các phiên bản và hạn mức miễn phí, không bao gồm các gói thương mại hoặc dịch vụ trả phí phát sinh.*

### 4.2. Chi phí dữ liệu nghiên cứu

| STT | Nguồn dữ liệu | Quy mô dự kiến | Chi phí |
| :-: | :--- | :--- | ---: |
| 1 | MATH (phần dữ liệu phù hợp) | Trích lọc bài toán Giải tích | 0 VNĐ |
| 2 | DeepMind Mathematics | Bổ sung bài toán toán học | 0 VNĐ |
| 3 | Dữ liệu tổng hợp từ SymPy | ≥ 3.000 mẫu | 0 VNĐ |
| 4 | Dữ liệu chuẩn hóa train/val/test | 2.000–5.000+ mẫu | 0 VNĐ |
| | **TỔNG CỘNG** | | **0 VNĐ** |

Dữ liệu được khai thác từ nguồn công khai và bộ sinh SymPy tự xây dựng. Nhóm không dự kiến mua bộ dữ liệu thương mại hoặc sử dụng API LLM trả phí cho lõi RLVR.

### 4.3. Chi phí in ấn và chuẩn bị bảo vệ

| STT | Khoản mục | Số lượng dự kiến | Thành tiền |
| :-: | :--- | :--- | ---: |
| 1 | In báo cáo NCKH | 1 bộ | 100.000 VNĐ |
| 2 | In tài liệu và phụ lục bảo vệ | 1 bộ | 50.000 VNĐ |
| 3 | In tài liệu bổ sung / phát sinh | Dự phòng trực tiếp | 50.000 VNĐ |
| | **TỔNG CỘNG** | | **200.000 VNĐ** |

Đây là mức dự toán giả định để lập kế hoạch, có thể thay đổi theo số trang, số bản in và đơn giá thực tế tại thời điểm thực hiện.

---

## Phần 5. Tổng Hợp Ngân Sách Dự Án (Project Budget Summary)

### 5.1. Tổng hợp chi phí trực tiếp

| STT | Nhóm chi phí | Chi phí cơ sở |
| :-: | :--- | ---: |
| 1 | Cloud GPU dự phòng | 600.000 VNĐ |
| 2 | Lưu trữ và đồng bộ | 0 VNĐ |
| 3 | Phần mềm và thư viện | 0 VNĐ |
| 4 | Dữ liệu nghiên cứu | 0 VNĐ |
| 5 | In ấn và tài liệu bảo vệ | 200.000 VNĐ |
| | **TỔNG CHI PHÍ TRỰC TIẾP** | **800.000 VNĐ** |

### 5.2. Tính quỹ dự phòng ngân sách trực tiếp

Áp dụng tỷ lệ dự phòng 15%:

```text
Chi phí trực tiếp cơ sở = 800.000 VNĐ

Quỹ dự phòng trực tiếp
= 800.000 × 15%
= 120.000 VNĐ

Tổng ngân sách trực tiếp
= 800.000 + 120.000
= 920.000 VNĐ
```

| Khoản mục | Chi phí |
| :--- | ---: |
| Tổng chi phí trực tiếp cơ sở | 800.000 VNĐ |
| Dự phòng trực tiếp (15%) | 120.000 VNĐ |
| **TỔNG NGÂN SÁCH TRỰC TIẾP** | **920.000 VNĐ** |

### 5.3. Tổng hợp toàn bộ chi phí kinh tế của dự án

Để tránh nhầm lẫn giữa chi phí quy đổi và số tiền thực chi, nhóm tổng hợp thành hai phần:

| STT | Nhóm chi phí | Chi phí cơ sở | Dự phòng 15% | Tổng cộng |
| :-: | :--- | ---: | ---: | ---: |
| 1 | Nhân công quy đổi | 38.020.000 | 5.703.000 | 43.723.000 |
| 2 | Hạ tầng Cloud GPU | 600.000 | 90.000 | 690.000 |
| 3 | In ấn và tài liệu | 200.000 | 30.000 | 230.000 |
| 4 | Phần mềm, dữ liệu, lưu trữ | 0 | 0 | 0 |
| | **TỔNG CỘNG** | **38.820.000** | **5.823.000** | **44.643.000 VNĐ** |

**Kết quả dự toán:**

- Tổng chi phí nhân công quy đổi kể cả dự phòng: **43.723.000 VNĐ**.
- Tổng ngân sách tiền mặt dự kiến kể cả dự phòng: **920.000 VNĐ**.
- Tổng chi phí kinh tế toàn dự án kể cả dự phòng: **44.643.000 VNĐ**.

*Lưu ý: Chi phí nhân công là giá trị quy đổi phục vụ quản trị dự án, không phải khoản chi tiền mặt. Bảng tổng hợp không cộng trùng quỹ dự phòng.*

---

## Phần 6. Đánh Giá Khả Thi Ngân Sách và Phương Án Kiểm Soát

### 6.1. Đánh giá tính khả thi

| Tiêu chí | Kết quả đánh giá | Nhận xét |
| :--- | :--- | :--- |
| Nhân lực | Đạt | 500,00 giờ công cơ sở, sau dự phòng là 575,00 giờ, thấp hơn Capacity 630 giờ |
| Phần cứng | Đạt có điều kiện | Cần được cấp 1–2 GPU VRAM 24–80GB hoặc có phương án Cloud |
| Phần mềm | Đạt | Các công cụ chính ưu tiên mã nguồn mở |
| Dữ liệu | Đạt có điều kiện | Kết hợp dữ liệu công khai và bộ sinh SymPy |
| Lưu trữ | Đạt có điều kiện | Dự kiến 50–100 GB tổng nhu cầu; cần xác nhận quota, phân bổ local/Lab/cloud |
| Ngân sách trực tiếp | Đạt có điều kiện | 920.000 VNĐ kể cả dự phòng, phụ thuộc khả năng cấp GPU Lab |

### 6.2. Phương án kiểm soát chi phí

| Rủi ro | Ảnh hưởng | Biện pháp kiểm soát |
| :--- | :--- | :--- |
| GPU Lab không khả dụng | Phát sinh chi phí Cloud | Sử dụng Kaggle/Colab trước, chỉ thuê Cloud khi thực sự cần thiết |
| Huấn luyện RLVR kéo dài | Tăng giờ GPU | Chạy thử batch nhỏ, tối ưu QLoRA và gradient checkpointing |
| Hết dung lượng lưu trữ | Phát sinh chi phí lưu trữ | Xóa checkpoint trung gian không cần thiết, lưu bản quan trọng |
| Phát sinh chi phí in ấn | Vượt ngân sách trực tiếp | Ưu tiên tài liệu điện tử, kiểm tra số trang trước khi in |
| Thay đổi phạm vi nghiên cứu | Tăng giờ công và chi phí | Thực hiện Change Request theo quy trình kiểm soát phạm vi |

### 6.3. Quy trình kiểm soát ngân sách

Nhóm trưởng Nguyễn Thị Như Ý chịu trách nhiệm theo dõi ngân sách và phối hợp các thành viên thực hiện:

1. **Lập ngân sách cơ sở:** Xác định giờ công, nhu cầu GPU, lưu trữ và chi phí trực tiếp.
2. **Theo dõi sử dụng:** Ghi nhận giờ GPU thực tế, chi phí thuê Cloud và chi phí in ấn.
3. **So sánh kế hoạch với thực tế:** Đối chiếu chi phí thực tế với ngân sách cơ sở.
4. **Kiểm soát phát sinh:** Mọi khoản chi vượt ngân sách hoặc yêu cầu bổ sung nguồn lực phải được nhóm trưởng rà soát và thống nhất trước.
5. **Cập nhật dự toán:** Điều chỉnh bảng ngân sách khi có thay đổi được phê duyệt thông qua Change Request.

---

### 6.4. Đối chiếu dự toán Task 03 và BAC bắt buộc của BTL CSE392

Đề cuối kỳ (trang 4) yêu cầu tổng PERT E × đơn giá Junior/Fresher IT Việt Nam 150.000–250.000 VNĐ/h + hạ tầng/Cloud + dự phòng 10%. Tệp FINAL-03 `../05-do-an-cuoi-ky/02_chi_phi_evm_va_rui_ro.md` chọn 200.000 VNĐ/h: 500 h × 200.000 = 100.000.000 VNĐ; chi trực tiếp 800.000 VNĐ; cơ sở 100.800.000 VNĐ; dự phòng 10% = 10.080.000 VNĐ; **BAC cuối kỳ = 110.880.000 VNĐ**. Chi tiền mặt kế hoạch tối đa 880.000 VNĐ gồm dự phòng 10%. Không cộng tiếp 75 h dự phòng nhân lực vào 500 h khi tính BAC. Task 03 giữ nguyên dự toán lịch sử 44.643.000 VNĐ và dự phòng công suất 15%, không dùng con số này làm BAC cho EVM/HSMT cuối kỳ. Mọi số liệu là kế hoạch quy đổi, không phải thực chi.

## Phần 7. Kết Luận

Qua quá trình dự toán, nhóm xác định tổng chi phí kinh tế quy đổi của đề tài trong 12 tuần là **44.643.000 VNĐ**, đã bao gồm 15% dự phòng cho nhân công và chi phí trực tiếp.

Trong đó:

- Chi phí nhân công quy đổi: 43.723.000 VNĐ.
- Ngân sách tiền mặt dự kiến: 920.000 VNĐ.
- Nhu cầu GPU cơ sở: 120 GPU-hours.
- GPU Cloud dự phòng: tối đa 20 GPU-hours.
- Phần mềm và dữ liệu: ưu tiên miễn phí, mã nguồn mở.

Dự án có tính khả thi về mặt ngân sách nếu nhóm được hỗ trợ GPU từ phòng Lab hoặc tận dụng được các nền tảng Cloud miễn phí. Khoản dự phòng Cloud được thiết lập nhằm hạn chế rủi ro gián đoạn quá trình huấn luyện và đánh giá mô hình.

**Kết luận:** Phương án dự toán đáp ứng yêu cầu nhận diện 4 nhóm nguồn lực RBS, quy đổi chi phí nhân công, định lượng hạ tầng GPU, xác định chi phí trực tiếp và thiết lập quỹ dự phòng 15%. Đây là cơ sở để nhóm kiểm soát ngân sách và triển khai đề tài trong phạm vi 12 tuần.

---

## Phụ lục. Tài Liệu Đối Chiếu

1. `01_co_cau_va_nang_luc_nguon_luc.md` — RBS, đơn giá nhân công, Focus Factor và hạ tầng hiện có.
2. `02_bang_uoc_luong_pert_wbs.md` — Ước lượng PERT, giờ công cơ sở và quỹ dự phòng.
3. `03_danh_gia_va_can_bang_nguon_luc.md` — Phân bổ giờ công sau cân bằng và đánh giá tính khả thi.
4. `04_checklist_kiem_tra_uoc_luong.md` — Checklist C04, C08, C12 và tiêu chí kiểm soát ngân sách.
5. Nhiệm vụ 03 của giảng viên — Quy chuẩn ước lượng nguồn lực và đánh giá nguồn lực dự án.
