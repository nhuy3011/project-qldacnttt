# 03. KẾ HOẠCH CHẤT LƯỢNG QA/QC VÀ TRUYỀN THÔNG

- **Dự án:** Nâng cao năng lực lập luận toán Giải tích của mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu.
- **Nhóm:** nhom10-66httt2 – Lớp 66HTTT2.
- **Học phần:** CSE392 – Quản lý dự án CNTT.
- **Người phụ trách:** Lê Việt Du – Tester (TEST/QA) (`@levietdu2006-bit`).
- **Issue:** [FINAL-04 – #27](https://github.com/nhuy3011/project-qldacnttt/issues/27) | [GitHub Project #10](https://github.com/users/nhuy3011/projects/10).
- **Milestone:** `M_FINAL - Đồ án Cuối kỳ CSE392` (`Due Date: 14/01/2027`; bảo vệ BTL `15/01/2027`; khóa nội bộ `13/01/2027`).
- **Nhánh:** `nhom10-66httt2`.
- **Ngày bắt đầu:** 28/12/2026.
- **Hạn hoàn thành:** 06/01/2027.
- **Baseline đối chiếu:** [01_tong_hop_du_an_va_baseline.md](01_tong_hop_du_an_va_baseline.md) (`FINAL-01 #26`, bản khóa rà soát Task 01–04 sau commit `b4b64da`, kế thừa `CR-000`).

---

## 1. MỤC TIÊU VÀ PHẠM VI KẾ HOẠCH CHẤT LƯỢNG

### 1.1. Mục tiêu

Kế hoạch QA/QC được xây dựng nhằm:

- Đảm bảo các sản phẩm bàn giao D1–D6 đáp ứng tiêu chí nghiệm thu đã xác định.
- Phát hiện sớm lỗi trong quá trình phát triển và kiểm thử.
- Kiểm soát chất lượng dữ liệu, Verifier, Sandbox, mô hình RLVR và kết quả thực nghiệm.
- Đảm bảo tài liệu, mã nguồn và kết quả có khả năng kiểm tra, tái lập.
- Thiết lập trách nhiệm kiểm tra, review và phê duyệt rõ ràng.

### 1.2. Phạm vi

Kế hoạch áp dụng cho 6 Deliverables:

| Mã | Deliverable | Nội dung |
|---|---|---|
| D1 | Bộ dữ liệu Giải tích | Thu thập, chuẩn hóa, phân chia dữ liệu |
| D2 | Cầu nối SymPy và Sandbox | Parser, Verifier, Tool-use, Sandbox |
| D3 | Pipeline huấn luyện RLVR | Baseline, SFT, Reward Function, RLVR |
| D4 | Bộ đánh giá và kết quả thực nghiệm | Pass@1, Ablation Study, Error Analysis |
| D5 | Báo cáo và tài liệu tái lập | README, cấu hình, báo cáo NCKH |
| D6 | Slide bảo vệ | Trình bày và tổng hợp kết quả |

## 2. TIÊU CHÍ CHẤT LƯỢNG THEO ISO/IEC 25010 (05 CHỈ TIÊU ĐỊNH LƯỢNG)

Lựa chọn đúng **05 đặc tính chất lượng ISO/IEC 25010** theo hướng dẫn Đồ án Cuối kỳ CSE392 (**Chức năng, Hiệu năng, An toàn thông tin, Tính sử dụng, Khả năng bảo trì**) với ngưỡng định lượng bám sát Scope Baseline:

| STT | Đặc tính (ISO/IEC 25010) | Phạm vi áp dụng trong đề tài | Chỉ tiêu định lượng mục tiêu (theo Baseline) |
| :-: | :--- | :--- | :--- |
| 1 | **Functional Suitability**<br>*(Tính phù hợp chức năng)* | Dữ liệu Giải tích `D1`, Cầu nối SymPy `D2`, Huấn luyện RLVR `D3`, Đánh giá `D4` | - Tập chuẩn hóa **2.000–5.000+ mẫu** và **≥ 3.000 mẫu** sinh SymPy (0 trùng chéo train/val/test); tỷ lệ parse LaTeX **> 95%** toàn tập và **100%** trên tập `test`.<br>- Parser (`3.1`) & Symbolic Verifier (`3.2`) vượt **100% unit test** đã định nghĩa.<br>- Cold-start SFT tuân thủ định dạng gọi công cụ **> 90%**; RLVR + SymPy đạt mục tiêu **Pass@1 tăng +10% đến +15%** so với Baseline qua **5 cấu hình Ablation Study**. |
| 2 | **Performance Efficiency**<br>*(Hiệu quả hiệu năng)* | Sandbox `D2`, Pipeline huấn luyện `D3`, Đánh giá `D4` | - Sandbox (`3.4`) áp dụng giới hạn *timeout* **2–5 giây/lượt** thực thi mã SymPy; không làm treo pipeline huấn luyện.<br>- Huấn luyện & suy luận LLM **3B–7B** vận hành trong giới hạn **1–2 GPU (VRAM 24GB–80GB)** bằng LoRA/QLoRA + *gradient checkpointing*, không tràn VRAM (OOM) trong giới hạn **120 GPU-hours** kế hoạch.<br>- Script đánh giá tự động (`5.1`) chạy hoàn tất bằng **01 lệnh** và xuất báo cáo JSON/CSV. |
| 3 | **Security**<br>*(An toàn thông tin)* | Sandbox `D2`, Kho lưu trữ Git & Quản trị cấu hình `D5` | - Tiến trình Sandbox cô lập giới hạn RAM, **chặn 100% truy cập OS (`os`/`sys`), mạng và file hệ thống** đối với mã do LLM sinh ra.<br>- Trên nhánh `nhom10-66httt2`: **0** lộ thông tin xác thực/API key, **0** tệp trọng số mô hình (`.safetensors`, `.bin`) hoặc tệp rác đẩy lên Git. |
| 4 | **Usability**<br>*(Tính sử dụng)* | Chuẩn dữ liệu/Tool-use `D1`–`D2`, Tài liệu tái lập `D5`, Slide `D6` *(và Web Demo `6.2` nếu kích hoạt)* | - 100% đáp án cuối chuẩn hóa trong `\boxed{...}` và lời gọi công cụ theo chuẩn `<sympy>` / JSON tool call.<br>- Tài liệu `README.md` (`7.1`) hướng dẫn cài đặt môi trường và lệnh chạy đánh giá rõ ràng cho người đánh giá/người học thử nghiệm.<br>- Nếu kích hoạt gói dự phòng `6.2` sau Mốc 2: giao diện Gradio/Streamlit hiển thị LaTeX/KaTeX và log SymPy trực quan; số liệu giữa `D4`–`D5`–`D6` đồng nhất **100%**. |
| 5 | **Maintainability**<br>*(Khả năng bảo trì)* | Kiến trúc mã nguồn, Cấu hình tái lập `D5` (`WBS 6.1`, `7.1`) | - Tách mô-đun rõ ràng (`Data`, `Parser`, `Verifier`, `Sandbox`, `Reward`, `Trainer`, `Eval`).<br>- Đủ tệp cấu hình **YAML/JSON**, cố định *random seed*, ghim phiên bản tại `requirements.txt`, lưu nhật ký W&B/TensorBoard và liên kết commit/Issue truy vết được (**100%** thay đổi gắn `Refs/Closes #id`). |

**Lưu ý:** Các ngưỡng trên là **chỉ tiêu mục tiêu kế hoạch** trích từ Scope Baseline (đã bao gồm cơ chế chống treo pipeline, checkpoint và log thuộc Hiệu năng & Bảo trì). Kết quả đạt/chưa đạt chỉ được kết luận khi có kết quả kiểm thử và minh chứng thực tế.

## 3. DEFINITION OF DONE (DoD)

Một công việc chỉ được xác định hoàn thành khi đáp ứng các điều kiện:

| STT | Điều kiện | Cách kiểm tra |
|---|---|---|
| 1 | Hoàn thành đúng phạm vi | Đối chiếu Issue, WBS và Acceptance Criteria |
| 2 | Có sản phẩm bàn giao | Có file, mã nguồn hoặc tài liệu tương ứng |
| 3 | Đã thực hiện kiểm thử | Có test case, kết quả và log |
| 4 | Đã review | Có người kiểm tra và ghi nhận lỗi cần sửa |
| 5 | Có minh chứng GitHub | Commit, PR hoặc link tài liệu hợp lệ |
| 6 | Được nghiệm thu | Người có trách nhiệm phê duyệt xác nhận |

Không đánh dấu Done nếu chỉ mới viết tài liệu nhưng chưa có minh chứng cần thiết.

## 4. ACCEPTANCE CRITERIA CHO D1–D6

| Deliverable | Tiêu chí nghiệm thu kế thừa từ Scope Baseline |
|---|---|
| D1 | 2.000–5.000+ mẫu chuẩn hóa; tối thiểu 3.000 mẫu sinh bằng SymPy; parse LaTeX > 95%; tập `test` hợp lệ 100%; 0 leakage. Phần lõi nghiệm thu tại **M1 (27/12/2026)**; `#7` có `8h` hoàn thiện mở rộng đến `03/01/2027`; gói `2.4` (`#8`) chỉ kích hoạt khi có CR Mức 2 sau M2. |
| D2 | Toàn bộ unit test trong bộ kiểm thử được xác định phải đạt; Verifier xử lý biểu thức tương đương & số học; Sandbox timeout 2–5 giây, giới hạn RAM, chặn OS/mạng/file. Nghiệm thu tại **M1 (27/12/2026)**. |
| D3 | Baseline `#13` xong tại M1; SFT tuân thủ định dạng gọi công cụ > 90%; Reward Function chạy ổn định theo batch; RLVR hoàn tất trên 1–2 GPU, không OOM, có checkpoint/adapter và reward logs. Nghiệm thu phần lõi tại **M2 (24/01/2027)**; `4.6` (`#17`) chỉ kích hoạt sau M2 nếu có CR Mức 2. |
| D4 | Script đánh giá xuất JSON/CSV bằng 1 lệnh (`Pass@1`, **Tool Error Rate**, **tỷ lệ timeout Sandbox**); đủ 5 cấu hình Ablation Study trên cùng tập test đã khóa; mục tiêu Pass@1 tăng +10% đến +15% so với Baseline theo Charter. Nghiệm thu tại **M3 (14/02/2027)**. |
| D5 | Có cấu hình YAML/JSON, seed, `requirements.txt`, log W&B/TB, `README.md` và báo cáo NCKH; quy trình đánh giá tái lập được. Code Freeze bản chính tại **M3 (14/02/2027)** *(lưu ý: `01_tong_hop` ghi nhận khoảng cách `14/02 → 20/02` là 6 ngày so với quy định `≥ 1 tuần`, chờ PM/GVHD xác nhận)*. |
| D6 | Slide có cấu trúc khoa học; số liệu thống nhất **100%** với D4 và D5. Hoàn chỉnh bảo vệ NCKH **20/02/2027**. |

Các tiêu chí là ngưỡng nghiệm thu theo hồ sơ phạm vi, không phải tuyên bố rằng các sản phẩm đã đạt.

## 5. CHECKLIST QA/QC

| STT | Hạng mục kiểm tra | Phương pháp | Kết quả cần ghi nhận |
|---|---|---|---|
| 1 | Kiểm tra dữ liệu D1 | Kiểm tra parse, trùng lặp và chia tập | Tỷ lệ parse, số mẫu lỗi |
| 2 | Kiểm tra Parser | Chạy unit test LaTeX → SymPy | Số test đạt và lỗi |
| 3 | Kiểm tra Verifier | So sánh biểu thức tương đương | False positive/negative |
| 4 | Kiểm tra Sandbox | Kiểm tra timeout và giới hạn tài nguyên | Log thực thi và lỗi |
| 5 | Kiểm tra Tool-use | Kiểm tra định dạng gọi công cụ | Tỷ lệ tuân thủ |
| 6 | Kiểm tra RLVR | Kiểm tra checkpoint, reward logs và OOM | Trạng thái pipeline |
| 7 | Kiểm tra Ablation | Đối chiếu 5 cấu hình | Bảng kết quả thực nghiệm |
| 8 | Kiểm tra tài liệu | Đối chiếu README, config và báo cáo | Khả năng tái lập |
| 9 | Kiểm tra slide | So sánh với D4 và D5 | Tính thống nhất số liệu |
| 10 | Kiểm tra bàn giao | Kiểm tra commit, PR và Issue | Minh chứng nghiệm thu |

## 6. QUALITY GATES

Các Quality Gate G0–G4 là cơ chế kiểm soát chất lượng đề xuất, được ánh xạ với các mốc M0–M3 của Schedule Baseline; không thay thế các milestone chính thức của dự án.

| Gate | Nội dung | Điều kiện thông qua |
|---|---|---|
| G0 | Kiểm tra yêu cầu | Scope Baseline, WBS và RACI thống nhất |
| G1 | Nghiệm thu D1, D2 | Đáp ứng các tiêu chí dữ liệu, Verifier và Sandbox |
| G2 | Nghiệm thu D3 | SFT, Reward Function và RLVR đáp ứng tiêu chí |
| G3 | Nghiệm thu D4 | Có kết quả 5 cấu hình Ablation và báo cáo đánh giá |
| G4 | Nghiệm thu D5, D6 | Tài liệu tái lập và slide thống nhất với kết quả |

Trạng thái Gate gồm:

- PASS: Có đủ minh chứng và đáp ứng tiêu chí.
- CONDITIONAL: Còn lỗi nhỏ, có phương án và thời hạn xử lý được chấp thuận.
- FAIL: Chưa đáp ứng tiêu chí nghiệm thu.

Không chuyển Gate sang PASS nếu chưa có minh chứng kiểm chứng được.

## 7. PHÂN CÔNG TRÁCH NHIỆM QA/QC

### 7.1. Nguyên tắc phân công

Việc kiểm soát chất lượng tuân theo ma trận RACI hiện hành của dự án:

- R (Responsible): Người trực tiếp thực hiện.
- A (Accountable): Người chịu trách nhiệm cuối cùng và phê duyệt.
- C (Consulted): Người tham vấn chuyên môn.
- I (Informed): Người được thông báo.

Mỗi gói công việc chỉ có một người giữ vai trò A.

### 7.2. Bảng phân công QA/QC

Bảng dưới đây trích đầy đủ **21 gói WBS `[LÕI]`** (`1.1`–`7.2`) từ ma trận RACI chính thức ([04_raci_va_kiem_soat_pham_vi.md](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md)). Không tự gán lại `A/R`; khi có khác biệt giữa hoạt động kiểm tra và quyền nghiệm thu, áp dụng RACI gốc.

| WBS | Hoạt động / phạm vi kiểm tra | PM – Như Ý | Data – Thanh Vân | SymPy – Việt Du | ML/RL – Diệu | QA – Hằng | GVHD |
|---|---|---|---|---|---|---|---|
| 1.1 | Tổng quan, Mục tiêu SMART & Stakeholders *(Done tại M0)* | A/R | R | C | C | R | I |
| 1.2 | Tuyên bố phạm vi In/Out-of-Scope *(Done tại M0)* | A | R | R | C | C | C |
| 1.3 | Phân rã WBS 3 cấp & Từ điển WBS *(Done tại M0)* | A | C | R | R | C | I |
| 1.4 | Ma trận RACI & Quy trình kiểm soát phạm vi *(Done tại M0)* | A | C | C | C | R | I |
| 2.1 | Thu thập và lọc dữ liệu D1 | I | A/R | C | C | C | I |
| 2.2 | Chuẩn hóa LaTeX D1 | I | A/R | R | C | R | — |
| 2.3 | Kiểm tra bộ sinh dữ liệu SymPy D1 | I | A/R | R | C | C | — |
| 3.1 | Kiểm thử Parser D2 | I | C | A/R | C | R | — |
| 3.2 | Kiểm thử Verifier D2 | C | C | A/R | C | R | I |
| 3.3 | Kiểm tra giao diện Tool-use D2 | I | I | A/R | R | C | — |
| 3.4 | Kiểm thử Sandbox D2 | C | I | A/R | C | R | — |
| 4.1 | Baseline LLM và đánh giá Zero-shot/CoT D3–D4 | I | I | I | A/R | R | I |
| 4.2 | Kiểm tra Cold-start SFT D3 | I | C | C | A/R | C | — |
| 4.3 | Kiểm tra Reward Function D3 | C | I | R | A/R | C | C |
| 4.4 | Kiểm tra pipeline RLVR D3 | C | I | C | A/R | I | C |
| 5.1 | Kiểm tra pipeline đánh giá D4 | I | C | C | C | A/R | I |
| 5.2 | Kiểm tra Ablation Study D4 | C | I | C | R | A/R | C |
| 5.3 | Kiểm tra Error/Case Analysis D4 | C | R | R | R | A/R | I |
| 6.1 | Kiểm tra khả năng tái lập D5 | A/R | R | R | R | R | I |
| 7.1 | Kiểm tra tài liệu kỹ thuật D5 | A/R | R | R | R | R | I |
| 7.2 | Kiểm tra báo cáo tổng kết và slide D5–D6 | A/R | R | R | R | R | C |

*(Ghi chú: 3 gói dự phòng `2.4`, `4.6`, `6.2` giữ nguyên phân công `A/R` theo RACI gốc và chỉ kiểm thử nếu được kích hoạt sau M2; 7 gói Ngoài phạm vi không triển khai.)*

**Phân công trách nhiệm nhóm hồ sơ Đồ án Cuối kỳ (`M_FINAL`, `#26`–`#34`):**
- **Nguyễn Thị Như Ý (`PM`):** Chốt Baseline & sửa lỗi Task 01–04 (`#26`), quản trị GitHub Projects (`#32`), ứng phó rủi ro đường găng (`#31`), và phê duyệt `Done`/đóng toàn bộ Issue cuối kỳ.
- **Ngô Thị Thanh Vân (`Data`):** Dự toán BAC, EVM & Risk Register (`#29`), ứng phó rủi ro dữ liệu/benchmark (`#34`).
- **Lê Việt Du (`QA`):** Kế hoạch chất lượng QA/QC & Truyền thông (`#27`), kiểm soát tiêu chí `F05`–`F06`.
- **Nguyễn Thị Diệu (`ML/RL`):** Hồ sơ mời thầu rút gọn & chấm thầu (`#28`), ứng phó rủi ro GPU (`#30`).
- **Nguyễn Thị Hằng (`QA/Scope`):** Đóng dự án & đối chiếu Plan–Actual (`#35`), slide bảo vệ & checklist (`#33`).

**Nguyên tắc áp dụng:**
- Mỗi Work Package chỉ có một A; không tự ý thay đổi A/R đã được quy định trong RACI gốc.
- Hằng giữ A/R ở các gói đánh giá D4 (5.1–5.3); Du giữ A/R ở các gói kỹ thuật SymPy/Sandbox D2 (3.1–3.4); Diệu giữ A/R ở các gói ML/RL D3 (4.1–4.4); Vân giữ A/R ở các gói dữ liệu D1 (2.1–2.3).
- Như Ý giữ A/R ở các gói 1.1 (cùng Vân, Hằng là R), 6.1, 7.1, 7.2 và giữ A ở 1.2–1.4 theo RACI gốc.
- Người thực hiện kiểm tra không mặc nhiên có quyền phê duyệt nghiệm thu. Việc nghiệm thu từng Work Package tuân theo người giữ A trong RACI chính thức.

### 7.3. Trách nhiệm của người phụ trách Issue #27

Lê Việt Du chịu trách nhiệm:

1. Soạn thảo kế hoạch QA/QC và truyền thông.
2. Đối chiếu các tiêu chí nghiệm thu với Scope Baseline.
3. Xây dựng checklist kiểm tra và biểu mẫu ghi nhận lỗi.
4. Phối hợp các thành viên xác định trách nhiệm kiểm tra.
5. Kiểm tra chất lượng kỹ thuật đối với Parser, Verifier và Sandbox.
6. Cập nhật tài liệu khi có góp ý từ PM và các thành viên.
7. Bàn giao tài liệu và minh chứng qua GitHub.

Người phụ trách Issue không tự thay thế quyền phê duyệt của PM hoặc người giữ vai trò A trong từng Work Package.

## 8. STAKEHOLDER REGISTER

### 8.1. Danh sách các bên liên quan

| STT | Stakeholder | Vai trò | Mức độ quan tâm | Cách quản lý |
|---|---|---|---|---|
| 1 | Nguyễn Thị Như Ý | Project Manager | Cao | Quản lý sát sao |
| 2 | Ngô Thị Thanh Vân | Data Engineer | Cao | Phối hợp thường xuyên |
| 3 | Lê Việt Du | Tester/QA, SymPy Engineer | Cao | Phối hợp thường xuyên |
| 4 | Nguyễn Thị Diệu | ML/RL Engineer | Cao | Phối hợp thường xuyên |
| 5 | Nguyễn Thị Hằng | QA/Scope | Cao | Phối hợp thường xuyên |
| 6 | Đỗ Oanh Cường | Giảng viên hướng dẫn | Cao | Tham vấn và cập nhật theo mốc |
| 7 | Hội đồng đánh giá / Bộ môn CSE392 (QLDA CNTT) | Nghiệm thu hồ sơ và chấm bảo vệ | Trung bình (Cao lúc bảo vệ) | Giữ hài lòng; nộp đủ hồ sơ, ảnh & slide đúng hạn |
| 8 | Đơn vị quản trị hạ tầng GPU (Lab / Cloud) | Cung cấp hạ tầng 1–2 GPU nghiên cứu | Trung bình | Tuân thủ hạn mức & an toàn Sandbox; liên hệ khi có sự cố |
| 9 | Cộng đồng nghiên cứu / Người dùng thử nghiệm Giải tích | Đối tượng tham khảo & thử nghiệm Demo | Trung bình | Cung cấp `README.md`, cấu hình tái lập minh bạch |

### 8.2. Ma trận Power/Interest *(đồng bộ với `01_tong_quan_va_muc_tieu.md`)*

| Nhóm | Power | Interest | Chiến lược |
|---|---|---|---|
| GVHD Đỗ Oanh Cường | Cao | Cao | **Manage Closely** — Báo cáo theo Milestone Gate, tham vấn khi có CR Mức 3 |
| 5 thành viên nhóm `nhom10-66httt2` (PM, Data, SymPy, ML/RL, QA) | Cao | Cao | **Manage Closely** — Họp tuần (*Weekly Sync*), rà soát GitHub Issues/PR liên tục |
| Hội đồng đánh giá / Bộ môn CSE392 | Cao | Trung bình | **Keep Satisfied** — Tuân thủ chuẩn cấu trúc thư mục, khóa kho trước bảo vệ ≥ 24h |
| Đơn vị quản trị hạ tầng GPU | Cao | Trung bình | **Keep Satisfied** — Dùng đúng hạn mức 1–2 GPU, bắt buộc Sandbox timeout 2–5s |
| Cộng đồng nghiên cứu / Người dùng thử nghiệm | Thấp | Trung bình | **Keep Informed** — Công bố `README.md`, config YAML/JSON, số liệu trung thực |

## 9. COMMUNICATION PLAN

### 9.1. Mục tiêu truyền thông

- Đảm bảo mọi thành viên nhận được thông tin cần thiết.
- Hạn chế tình trạng chậm tiến độ do thiếu thông tin.
- Theo dõi các thay đổi về phạm vi, thời gian và nguồn lực.
- Lưu trữ quyết định và minh chứng trên GitHub.
- Tạo điều kiện cho việc kiểm tra và nghiệm thu.

### 9.2. Độ phức tạp kênh giao tiếp (Communication Channels — `F06`)

Áp dụng công thức tính số kênh giao tiếp trực tiếp trong quản lý dự án:

$$K = \frac{n(n - 1)}{2}$$

- **Nội bộ nhóm thực hiện ($n = 5$ thành viên):**
  $$K_{\text{nội bộ}} = \frac{5 \times (5 - 1)}{2} = \mathbf{10\text{ kênh}}$$
- **Khi trao đổi trực tiếp cùng GVHD Đỗ Oanh Cường ($n = 6$ người):**
  $$K_{\text{mở rộng}} = \frac{6 \times (6 - 1)}{2} = \mathbf{15\text{ kênh}}$$
- **Biện pháp kiểm soát nhiễu truyền thông:** Với 10–15 kênh tiềm ẩn, nhóm quy chuẩn **PM (`@nhuy3011`)** làm đầu mối tổng hợp trao đổi chính thức với GVHD qua Email/họp theo mốc, còn toàn bộ giao tiếp công việc kỹ thuật giữa 5 thành viên phải được lưu vết tập trung trên **GitHub Issues & Projects** thay vì phân tán qua tin nhắn rời rạc.

### 9.3. Các kênh truyền thông

| Kênh | Mục đích | Đối tượng |
|---|---|---|
| GitHub Issues | Giao việc, báo cáo tiến độ, trao đổi lỗi | Thành viên, PM |
| GitHub Projects | Theo dõi trạng thái công việc | Toàn nhóm |
| GitHub Commits/PR | Lưu thay đổi và review | Thành viên, PM |
| Nhóm chat | Trao đổi nhanh | Toàn nhóm |
| Google Meet hoặc họp trực tiếp | Thảo luận và ra quyết định | Toàn nhóm |
| Email | Trao đổi chính thức với GVHD | PM, GVHD |
| Google Drive | Lưu trữ tài liệu được nhóm thống nhất | Toàn nhóm |

### 9.4. Communication Matrix

| Hoạt động | Người gửi | Người nhận | Kênh | Tần suất đề xuất | Đầu ra |
|---|---|---|---|---|---|
| Báo cáo tiến độ | Thành viên | PM | GitHub Issues | Khi cập nhật công việc | Comment tiến độ |
| Trao đổi kỹ thuật | Thành viên liên quan | Thành viên liên quan | Nhóm chat | Khi phát sinh | Hướng xử lý |
| Cập nhật mã nguồn | Người thực hiện | PM, reviewer | Commit/PR | Mỗi lần hoàn thành thay đổi | Commit SHA |
| Họp nhóm | PM | Toàn nhóm | Meet/Trực tiếp | Hằng tuần | Biên bản họp |
| Kiểm tra chất lượng | Người thực hiện | Người review | GitHub | Theo từng Deliverable | Kết quả review |
| Báo cáo GVHD | PM | GVHD | Email/Họp | Theo milestone | Báo cáo |
| Nghiệm thu | PM | Nhóm và hội đồng | Báo cáo/Slide | Theo mốc nghiệm thu | Kết quả nghiệm thu |
| Sự cố hạ tầng | Người phát hiện | PM và người phụ trách GPU | Nhóm chat/Email | Khi phát sinh | Nhật ký sự cố |

Tần suất trong bảng là kế hoạch đề xuất, không phải xác nhận rằng các cuộc họp đã diễn ra.

### 9.5. Quy tắc trao đổi thông tin

1. Công việc chính thức phải được ghi nhận trên GitHub Issues.
2. Mỗi thay đổi mã nguồn cần có commit mô tả rõ nội dung.
3. Các quyết định ảnh hưởng đến phạm vi phải được PM xác nhận.
4. Các lỗi ảnh hưởng đến kết quả thực nghiệm phải được ghi nhận.
5. Không sử dụng tin nhắn trao đổi miệng làm bằng chứng nghiệm thu duy nhất.
6. Tài liệu quan trọng phải được lưu tại repository hoặc nơi lưu trữ được nhóm thống nhất.

## 10. QUY TRÌNH ESCALATION

### 10.1. Các cấp xử lý

| Cấp | Tình huống | Người tiếp nhận | Hành động |
|---|---|---|---|
| Level 1 | Lỗi kỹ thuật thông thường | Thành viên phụ trách | Kiểm tra, sửa lỗi, ghi nhận |
| Level 2 | Lỗi kéo dài, ảnh hưởng tiến độ hoặc phụ thuộc giữa các thành viên *(ví dụ rủi ro cao: `#30` thiếu GPU, `#34` lỗi dữ liệu/benchmark, `#31` trễ đường găng)* | PM (`@nhuy3011`) + Risk Owner | Điều phối, phân bổ lại công việc, kích hoạt biện pháp ứng phó trên Issue `risk:high` |
| Level 3 | Thay đổi phạm vi, ngân sách, mục tiêu hoặc rủi ro lớn *(kích hoạt dự phòng `2.4/4.6/6.2` hoặc CR Mức 3)* | PM và CCB/GVHD theo thẩm quyền | Đánh giá tác động WBS/PERT/CPM/BAC và quyết định theo quy trình Change Control 6 bước |

### 10.2. Luồng xử lý sự cố

1. Phát hiện và mô tả vấn đề.
2. Ghi nhận vào GitHub Issue hoặc nhật ký sự cố.
3. Xác định mức độ ảnh hưởng.
4. Chuyển cấp xử lý nếu vượt quyền hạn.
5. Đề xuất phương án giải quyết.
6. Thực hiện và kiểm tra lại.
7. Cập nhật trạng thái và đóng vấn đề sau khi được xác nhận.

### 10.3. Phân loại mức độ sự cố

| Mức độ | Mô tả | Hướng xử lý |
|---|---|---|
| Critical | Làm mất dữ liệu, lỗi bảo mật hoặc dừng pipeline quan trọng | Báo PM ngay |
| High | Làm hỏng chức năng lõi hoặc ảnh hưởng milestone | Ưu tiên xử lý |
| Medium | Lỗi chức năng phụ hoặc tài liệu | Đưa vào danh sách sửa |
| Low | Lỗi trình bày hoặc cải thiện nhỏ | Xử lý theo kế hoạch |

## 11. NHẬT KÝ QA/QC VÀ THEO DÕI LỖI

### 11.1. Nhật ký kiểm soát chất lượng & Review thực tế (`F05`)

#### 11.1a. Các lượt review hồ sơ & kiểm thử đã thực hiện có minh chứng trên GitHub

| ID | Ngày kiểm tra | Đối tượng / Issue | Hạng mục kiểm tra | Người kiểm tra | Kết quả | Minh chứng thực tế |
| :-: | :---: | :--- | :--- | :--- | :---: | :--- |
| QA-R01 | 13/12/2026 | `WBS 1.1` ([Issue `#1`](https://github.com/nhuy3011/project-qldacnttt/issues/1)) | Review Tổng quan, Mục tiêu SMART & Stakeholders | Nguyễn Thị Như Ý (`PM`) | **Pass** | Commit [`62b5a54`](https://github.com/nhuy3011/project-qldacnttt/commit/62b5a543965cb4a24f7f1c4e5f4d25fd907f157c); Issue `#1` đã nghiệm thu & đóng (`closed`). |
| QA-R02 | 13/12/2026 | `WBS 1.2` ([Issue `#2`](https://github.com/nhuy3011/project-qldacnttt/issues/2)) | Review Tuyên bố phạm vi (`02_tuyen_bo_pham_vi.md`) | Nguyễn Thị Như Ý (`PM`) | **Pass** | Commit [`5db4656`](https://github.com/nhuy3011/project-qldacnttt/commit/5db4656987368541439d71899f45630bba017c01); Issue `#2` đã nghiệm thu & đóng (`closed`). |
| QA-R03 | 12–13/12/2026 | `WBS 1.3`, `1.4` ([`#3`](https://github.com/nhuy3011/project-qldacnttt/issues/3), [`#4`](https://github.com/nhuy3011/project-qldacnttt/issues/4)) | Review WBS 3 cấp & Ma trận RACI / Change Control | Nguyễn Thị Như Ý (`PM`) | **Pass** | Commit [`70b9c69`](https://github.com/nhuy3011/project-qldacnttt/commit/70b9c6927936e36ab0987ef571e6dcdfd03d4eec); Issues `#3`, `#4` đã đóng (`closed`). |
| QA-R04 | 28/12/2026 | Baseline Task 01–04 ([Issue `#26`](https://github.com/nhuy3011/project-qldacnttt/issues/26)) | Rà soát chéo WBS–PERT–CPM–BAC & xử lý lỗi `L01`–`L10` | Nguyễn Thị Như Ý (`PM`) | **Conditional** | Commit [`b4b64da`](https://github.com/nhuy3011/project-qldacnttt/commit/b4b64da7762978c1789501c20aefd6394faff2de) & `01_tong_hop_du_an_va_baseline.md`; còn 4 điểm mở chờ xác nhận GVHD/Code Freeze/GPU. |
| QA-R05 | 28/12/2026 | Rủi ro R02 ([Issue `#34`](https://github.com/nhuy3011/project-qldacnttt/issues/34)) | Chạy kiểm thử khói bộ kiểm soát split, 10 ca SymPy & cấu trúc benchmark trên **fixture mẫu** | Ngô Thị Thanh Vân (`Data`) | **Pass (Fixture)** | `audit_r02.py`, `test_audit_r02.py`, commit [`f10f95b`](https://github.com/nhuy3011/project-qldacnttt/commit/f10f95b) & [`508c0ec`](https://github.com/nhuy3011/project-qldacnttt/commit/508c0ec) *(chưa phải dữ liệu/Verifier thật của D1–D2)*. |
| QA-R06 | 28/12/2026 | Tệp 03 ([Issue `#27`](https://github.com/nhuy3011/project-qldacnttt/issues/27)) | Đối chiếu QA/QC & Truyền thông với `F05`/`F06` và `01_tong_hop` | Lê Việt Du (`QA`) | **Fail → Đã sửa** | Phát hiện thiếu đặc tính `Usability`, thiếu công thức $K$, thiếu log thật và lệch Power/Interest; đã khắc phục tại bản v1.1. |

#### 11.1b. Các hạng mục kiểm thử kỹ thuật đang chờ hiện vật (`D1`–`D4`)

| ID | Ngày kiểm tra | Deliverable | Hạng mục | Người phụ trách `A` | Trạng thái | Ghi chú minh chứng |
| :-: | :---: | :---: | :--- | :--- | :---: | :--- |
| QA-T01 | Chờ hiện vật | D1 | Kiểm tra dataset chuẩn hóa, parse > 95% & chống leakage (`#5`–`#7`) | Ngô Thị Thanh Vân | Pending | Chưa có dataset/manifest trên nhánh nhóm. |
| QA-T02 | Chờ hiện vật | D2 | Kiểm thử unit test Parser `LaTeX → SymPy` (`#9`) | Lê Việt Du | Pending | Chờ mã nguồn và log test thực tế. |
| QA-T03 | Chờ hiện vật | D2 | Kiểm thử Symbolic Verifier biểu thức tương đương & miền (`#10`) | Lê Việt Du | Pending | Chờ mã nguồn và log regression test. |
| QA-T04 | Chờ hiện vật | D2 | Kiểm thử cô lập Sandbox, timeout 2–5s & chặn OS (`#12`) | Lê Việt Du | Pending | Chờ log thực thi sandbox thực tế. |
| QA-T05 | Chờ hiện vật | D4 | Kiểm tra 5 cấu hình Ablation & bảng Pass@1 (`#18`–`#20`) | Nguyễn Thị Hằng | Pending | Chờ đến mốc thực nghiệm M2–M3. |

### 11.2. Nhật ký theo dõi lỗi & sai lệch phát hiện

| Bug ID | Mô tả lỗi / sai lệch phát hiện | Mức độ | Người phụ trách | Trạng thái | Cách khắc phục & Minh chứng |
| :-: | :--- | :---: | :--- | :---: | :--- |
| `BUG-DOC-01` | 10 nhóm sai lệch nội bộ giữa Task 01–04 (`L01`–`L10`: trùng dòng Charter, lệch A/R, chưa đồng bộ PERT/CPM/BAC) | High | Nguyễn Thị Như Ý (`#26`) | **Đã sửa** | Đã chuẩn hóa qua 19 commit Task 01–04 và tổng hợp tại `01_tong_hop_du_an_va_baseline.md` (`b4b64da`). |
| `BUG-DOC-02` | Tệp 03 v1.0 thiếu đặc tính `Usability`, thiếu công thức $K = n(n-1)/2$, lệch Power/Interest và chưa tách log review thật | Medium | Lê Việt Du (`#27`) | **Đã sửa (v1.1)** | Bổ sung đủ 5 chỉ tiêu ISO/IEC 25010 định lượng, công thức $K$, bảng `QA-R01..R06` và đồng bộ `01_tong_hop`. |
| `BUG-OPEN-01` | Khoảng cách Code Freeze (`14/02 → 20/02`) là 6 ngày lịch (chưa đủ ≥ 7 ngày theo Charter) và Scope ghi RAM 8–16GB cũ | Medium | Nguyễn Thị Như Ý (`#26`) | **Đang mở** | Chờ PM và GVHD xác nhận hoặc duyệt CR điều chỉnh trước khi đóng `#26`. |
| `BUG-TECH-001` | Lỗi kỹ thuật runtime (Parser/Verifier/Sandbox/RLVR) | — | Theo RACI từng gói | **Chưa phát sinh** | Bổ sung và gắn `#issue` ngay khi kiểm thử hiện vật thật D1–D4. |

## 12. BIÊN BẢN HỌP VÀ REVIEW

### 12.1. Biên bản họp số 01

**Tên cuộc họp:** Rà soát kế hoạch QA/QC và tiến độ FINAL-04.

| Trường | Thông tin |
|---|---|
| Thời gian | [Điền thời gian họp thực tế] |
| Địa điểm/nền tảng | [Điền thực tế] |
| Chủ trì | Nguyễn Thị Như Ý |
| Thư ký | [Người ghi biên bản thực tế] |
| Thành phần | [Danh sách người tham dự thực tế] |
| Nội dung | Rà soát tiêu chí nghiệm thu, checklist và trách nhiệm QA/QC |
| Kết luận | [Điền quyết định đã thống nhất] |
| Công việc tiếp theo | [Người phụ trách và thời hạn] |

### 12.2. Biên bản họp số 02

**Tên cuộc họp:** Rà soát kế hoạch truyền thông và nghiệm thu tài liệu.

| Trường | Thông tin |
|---|---|
| Thời gian | [Điền thời gian họp thực tế] |
| Địa điểm/nền tảng | [Điền thực tế] |
| Chủ trì | Nguyễn Thị Như Ý |
| Thư ký | [Người ghi biên bản thực tế] |
| Thành phần | [Danh sách người tham dự thực tế] |
| Nội dung | Kiểm tra Communication Matrix, Escalation và tính nhất quán với RACI |
| Kết luận | [Điền quyết định đã thống nhất] |
| Công việc tiếp theo | [Người phụ trách và thời hạn] |

**Lưu ý:** Hai bảng trên là mẫu biên bản. Chỉ điền thời gian, người tham dự và kết luận sau khi cuộc họp thực sự diễn ra. Có thể đính kèm link biên bản, tài liệu hoặc ảnh chụp được nhóm đồng ý chia sẻ.

## 13. ĐỐI CHIẾU BASELINE VÀ KIỂM SOÁT THAY ĐỔI

### 13.1. Các tài liệu baseline tham chiếu

| Tài liệu | Vai trò |
|---|---|
| [01_tong_quan_va_muc_tieu.md](../01-pham-vi-du-an/01_tong_quan_va_muc_tieu.md) | Mục tiêu SMART & Stakeholders |
| [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md) | Scope Baseline, D1–D6 |
| [03_wbs_phan_ra_cong_viec.md](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md) | Cấu trúc công việc (31 gói) |
| [04_raci_va_kiem_soat_pham_vi.md](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md) | Trách nhiệm và Change Control |
| [01_tong_hop_du_an_va_baseline.md](01_tong_hop_du_an_va_baseline.md) | Baseline tổng hợp đồ án cuối kỳ (`#26`, `b4b64da`) |
| [02_chi_phi_evm_va_rui_ro.md](02_chi_phi_evm_va_rui_ro.md) | Chi phí BAC, EVM, Risk Register & R02 (`#29`, `#34`) |

### 13.2. Bảng đối chiếu

| Nội dung | Baseline hiện hành | Cách kiểm soát |
|---|---|---|
| Phạm vi | `D1`–`D6` | Không tự ý thêm Deliverable |
| Cơ cấu WBS | 31 gói cấp 3: 21 lõi, 3 dự phòng có điều kiện (`2.4`, `4.6`, `6.2`), 7 ngoài phạm vi | Theo dõi riêng từng nhóm; `CR-01 #25` đã bị từ chối; chỉ kích hoạt dự phòng khi có CR duyệt |
| Nhân lực & RACI | 5 thành viên (`nhom10-66httt2`), 24 Issues `#1`–`#24` + nhóm `M_FINAL` `#26`–`#34` | Theo dõi đúng người giữ `A`/`R` trong RACI gốc |
| Giờ công PERT & Quỹ giờ | `500 h` cơ sở (`390 h` lõi + `110 h` ẩn/SPOF) + `75 h` dự phòng 15% = `575 h ≤ 630 h` khả dụng | Theo dõi Estimate và cân bằng tải theo giai đoạn (`GĐ1` 207,5h / `GĐ2` 146h / `GĐ3` 146,5h) |
| Lịch biểu NCKH & BTL | NCKH `82 ngày` (`01/12/2026–20/02/2027`, Code Freeze `14/02/2027`); BTL `M_FINAL` `14/01/2027`, thi `15/01/2027`, khóa nội bộ `13/01/2027` | Kiểm tra điểm mở Code Freeze 6 ngày so với `≥ 1 tuần` tại `#26`; không nhầm hạn BTL với hạn NCKH |
| Ngân sách BAC BTL & Hạ tầng | **BAC = 110.880.000 VNĐ** (`500h × 200.000đ + 800.000đ + 10%` dự phòng); `120 GPU-hours` (tối đa `20h` Cloud = `600.000đ`); tiền mặt tối đa `880.000đ` | Đối chiếu thống nhất tại `01_tong_hop`, `02_chi_phi`, `04_ho_so_goi_thau` & slide |
| Quản lý rủi ro | 10 rủi ro (`R01`–`R10`); 3 rủi ro cao gắn `risk:high`: `#30` (GPU), `#34` (Dữ liệu), `#31` (Đường găng) | Rà soát hàng tuần và kích hoạt Escalation Level 2 khi có trigger |

### 13.3. Nguyên tắc xử lý sai lệch

Khi phát hiện sai lệch:

1. Ghi nhận nội dung sai lệch.
2. Xác định nguyên nhân.
3. Đánh giá ảnh hưởng đến phạm vi, thời gian và chi phí.
4. Báo PM.
5. Nếu cần thay đổi baseline, thực hiện Change Request theo quy trình hiện hành.
6. Cập nhật tài liệu sau khi được phê duyệt.

Không tự sửa số liệu baseline để làm cho kết quả có vẻ đạt yêu cầu.

## 14. QUẢN LÝ PHIÊN BẢN VÀ MINH CHỨNG

| Nội dung | Quy định |
|---|---|
| Repository | `nhuy3011/project-qldacnttt` |
| Branch | `nhom10-66httt2` |
| Tài liệu | `03_chat_luong_va_truyen_thong.md` |
| Commit | Ghi rõ nội dung và tham chiếu `Refs #27` |
| Review | PM kiểm tra tài liệu và minh chứng |
| Nghiệm thu | Chỉ hoàn tất sau khi PM xác nhận |

Mọi thay đổi cần giữ lịch sử Git để có thể truy xuất và đối chiếu.

## 15. KẾT LUẬN

Kế hoạch QA/QC và truyền thông được xây dựng nhằm tạo cơ chế kiểm soát chất lượng xuyên suốt vòng đời dự án, từ kiểm tra yêu cầu, phát triển, kiểm thử đến nghiệm thu sản phẩm.

Các hoạt động kiểm soát được liên kết với Scope Baseline, WBS và RACI nhằm đảm bảo tính nhất quán giữa phạm vi, trách nhiệm, tiến độ và sản phẩm bàn giao.

Tài liệu sẽ tiếp tục được cập nhật khi có kết quả kiểm thử, biên bản họp và phản hồi review thực tế. Việc nghiệm thu cuối cùng thuộc thẩm quyền của Project Manager theo quy trình quản lý dự án.

---

**Lịch sử cập nhật**

| Phiên bản | Ngày | Nội dung | Người cập nhật |
|---|---|---|---|
| 1.0 | 28/12/2026 | Xây dựng kế hoạch QA/QC và truyền thông | Lê Việt Du |
| 1.1 | 28/12/2026 | Sửa 5 chỉ tiêu ISO/IEC 25010 (đúng `Usability` + định lượng), bổ sung công thức $K = n(n-1)/2$, log review/smoke test thật `QA-R01..R06` và đồng bộ `01_tong_hop` / `02_chi_phi` | Lê Việt Du |
| 1.2 | [Ngày cập nhật thực tế] | Bổ sung 02 biên bản họp định kỳ thực tế (sau khi họp) và kết quả kiểm thử D1–D4 khi có hiện vật | [Người cập nhật] |