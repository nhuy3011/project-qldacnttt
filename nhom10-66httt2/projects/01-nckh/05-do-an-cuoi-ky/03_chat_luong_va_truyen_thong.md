# 03. KẾ HOẠCH CHẤT LƯỢNG QA/QC VÀ TRUYỀN THÔNG

- **Dự án:** Nâng cao năng lực lập luận toán Giải tích của mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu.
- **Nhóm:** nhom10-66httt2 – Lớp 66HTTT2.
- **Học phần:** CSE392 – Quản lý dự án CNTT.
- **Người phụ trách:** Lê Việt Du – Tester (TEST/QA) (`@levietdu2006-bit`).
- **Issue:** [FINAL-04 – #27](https://github.com/nhuy3011/project-qldacnttt/issues/27) | [GitHub Project #10](https://github.com/users/nhuy3011/projects/10).
- **Milestone:** `M_FINAL - Đồ án Cuối kỳ CSE392` (`Due Date: 14/01/2027`; bảo vệ BTL `15/01/2027`; khóa nội bộ `13/01/2027`).
- **Nhánh:** `nhom10-66httt2`.
- **Ngày bắt đầu:** 28/12/2026.
- **Trạng thái hồ sơ (29/12/2026):** In Progress; F05 có nhật ký review kiểm chứng được; F06 chưa đủ hai biên bản họp thực tế. Chủ nhiệm #27 xác nhận chưa họp đủ hai buổi.
- **Hạn hoàn thành:** 06/01/2027.
- **Baseline đối chiếu:** [01_tong_hop_du_an_va_baseline.md](01_tong_hop_du_an_va_baseline.md) (`FINAL-01 #26`, bản trình In Review sau commit `b4b64da`, kế thừa `CR-000`; chưa phải xác nhận nghiệm thu cuối).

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

### 2.1. Phương pháp đo và minh chứng cho 05 chỉ tiêu

| Đặc tính | Cách đo, mẫu kiểm tra | Điều kiện đạt và minh chứng |
|---|---|---|
| Chức năng | Đếm mẫu chuẩn hóa/generator, tỷ lệ parse = số mẫu parse thành công / tổng mẫu × 100%; kiểm trùng split bằng hash; chạy bộ unit test Parser/Verifier đã khóa; so sánh Pass@1 trên cùng frozen test và 5 cấu hình | Theo ngưỡng mục 2; lưu manifest, split/hash, test report và bảng kết quả. Ghi rõ chênh lệch Pass@1 tuyệt đối (điểm %) và tương đối (%); không tự diễn giải lại KPI +10–15% khi chưa có xác nhận PM/GVHD. |
| Hiệu năng | Đo elapsed time cho từng ca sandbox (gồm ca timeout); kiểm tra GPU-hours, VRAM, OOM log; thử lệnh đánh giá trên cấu hình đã khóa | Timeout cấu hình 2–5s; 0 lần treo pipeline; trong hạn mức GPU kế hoạch; 1 lệnh sinh JSON/CSV. Lưu cấu hình, log, thông tin phần cứng. |
| An toàn thông tin | Chạy ca thử truy cập OS, mạng, file trái phép trong môi trường kiểm thử cô lập; rà soát tệp và thay đổi Git | 100% ca thử truy cập bị chặn, 0 bí mật/tệp trọng số ngoài quy định xuất hiện trong phạm vi kiểm tra; log từ chối và kết quả review diff (không ghi bí mật vào log). |
| Tính sử dụng | Đếm mẫu tuân thủ định dạng đầu ra; reviewer làm theo README để chạy đánh giá và đối chiếu bảng/slide | 100% đáp án cuối của mẫu chuẩn hóa theo định dạng đã quy định; 1 lượt tái lập theo README thành công; 100% số liệu đối chiếu trùng. Demo chỉ đánh giá nếu CR được duyệt. |
| Khả năng bảo trì | Checklist từng mô-đun, config, seed, dependency, log và liên kết Issue; đếm số thay đổi có tham chiếu / tổng thay đổi được review | 100% hiện vật bắt buộc theo D5 có mặt, 100% thay đổi thuộc phạm vi review có tham chiếu Issue; lưu inventory, commit và review checklist. |

Các cách đo trên là quy trình QA đề xuất để kiểm chứng các ngưỡng baseline, không tạo thêm phạm vi thực thi hoặc tuyên bố SLA đã đạt. Với mẫu số bằng 0 ghi N/A hoặc Pending, không ghi 100%.

## 3. DEFINITION OF DONE (DoD)

Một công việc chỉ được xác định hoàn thành khi đáp ứng các điều kiện:

| STT | Điều kiện bắt buộc (05 điều kiện) | Cách kiểm tra |
|---|---|---|
| 1 | Đúng phạm vi và Acceptance Criteria; có sản phẩm bàn giao đúng đường dẫn | Đối chiếu Issue, WBS, baseline và hiện vật |
| 2 | Kiểm thử hoặc review tài liệu/mã nguồn thực tế, có log Pass/Fail | Đối chiếu checklist, test/report và chứng cứ |
| 3 | Lỗi chặn nghiệm thu đã xử lý, retest; các điểm mở có quyết định của người có thẩm quyền | Đối chiếu nhật ký lỗi, commit sửa, quyết định CR/PM nếu áp dụng |
| 4 | Có commit thực chất trên nhánh nhóm, đúng cú pháp và traceability | `docs(nhom10-66httt2): [final] <mô tả phần việc> (Refs #id)`; link SHA/PR; không commit main hoặc tệp rác |
| 5 | Đã qua In Review và được PM/người giữ A nghiệm thu theo thẩm quyền | Comment phê duyệt, checklist đạt, PM chuyển Done/đóng Issue |

`Refs #27` dùng khi thành viên nộp tiến độ hoặc trình review; chỉ PM sử dụng cơ chế đóng Issue (Closes #27 nếu phù hợp) sau khi nghiệm thu. Không coi commit, status hoặc checklist tự tick là đủ thay cho minh chứng. Đối với #27, hai biên bản họp thực tế là điều kiện F06 còn bắt buộc.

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

Các Quality Gate G0–G4 là cơ chế kiểm soát chất lượng đề xuất, ánh xạ với 5 mốc của Schedule Baseline (M0–M3 và bảo vệ NCKH); cổng hồ sơ BTL tách riêng, không thay các milestone chính thức.

| Gate | Mốc baseline / ngày | Điều kiện thông qua | Chủ trì kiểm tra và minh chứng |
|---|---|---|---|
| G0 | M0 – 13/12/2026 | Charter, Scope, WBS, RACI thống nhất | PM; #1–#4, tài liệu và comment phê duyệt |
| G1 | M1 – 27/12/2026 | D1/D2 lõi + Baseline LLM #13; #7 phần hoàn thiện mở rộng đến 03/01/2027 | Vân, Du, Diệu theo A/R; Hằng review theo RACI; manifest, unit test, sandbox log, baseline report |
| G2 | M2 – 24/01/2027 | D3 lõi, script đánh giá #18 hoàn tất; xét dự phòng qua CR mức 2 | Diệu và Hằng theo A/R; checkpoint/reward log, report đánh giá |
| G3 | M3 – 14/02/2027 | D4 (5 cấu hình Ablation), D5/D6 bản chính, Code Freeze | Hằng, Ý; bảng kết quả, config, báo cáo và slide đối chiếu |
| G4 | Bảo vệ NCKH – 20/02/2027 | D5/D6 hoàn chỉnh, số liệu đồng nhất | PM, GVHD theo thẩm quyền; bản bàn giao và xác nhận |
| Gate hồ sơ BTL (riêng) | #27 hạn 06/01; khóa nội bộ 13/01; M_FINAL 14/01; bảo vệ 15/01/2027 | Đủ F05–F06, đúng cấu trúc/cú pháp và có PM review | Du chuẩn bị; PM nghiệm thu; không đòi kết quả kỹ thuật NCKH tương lai làm số liệu đã đạt |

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

**Phân công trách nhiệm nhóm hồ sơ Đồ án Cuối kỳ (`M_FINAL`, `#26`–`#35`):**
- **Nguyễn Thị Như Ý (`PM`):** Chốt Baseline & sửa lỗi Task 01–04 (`#26`), quản trị GitHub Projects (`#35`), ứng phó rủi ro đường găng (`#31`), và phê duyệt `Done`/đóng toàn bộ Issue cuối kỳ.
- **Ngô Thị Thanh Vân (`Data`):** Dự toán BAC, EVM & Risk Register (`#29`), ứng phó rủi ro dữ liệu/benchmark (`#34`).
- **Lê Việt Du (`QA`):** Kế hoạch chất lượng QA/QC & Truyền thông (`#27`), kiểm soát tiêu chí `F05`–`F06`.
- **Nguyễn Thị Diệu (`ML/RL`):** Hồ sơ mời thầu rút gọn & chấm thầu (`#28`), ứng phó rủi ro GPU (`#30`).
- **Nguyễn Thị Hằng (`QA/Scope`):** Đóng dự án & đối chiếu Plan–Actual (`#32`), slide bảo vệ & checklist (`#33`).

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

| STT | Stakeholder | Vai trò | Power | Interest | Cách quản lý |
|---|---|---|---|---|---|
| 1 | Nguyễn Thị Như Ý | Project Manager | Cao | Cao | Quản lý sát sao |
| 2 | Ngô Thị Thanh Vân | Data Engineer | Cao | Cao | Phối hợp thường xuyên |
| 3 | Lê Việt Du | Tester/QA, SymPy Engineer | Cao | Cao | Phối hợp thường xuyên |
| 4 | Nguyễn Thị Diệu | ML/RL Engineer | Cao | Cao | Phối hợp thường xuyên |
| 5 | Nguyễn Thị Hằng | QA/Scope | Cao | Cao | Phối hợp thường xuyên |
| 6 | Đỗ Oanh Cường | Giảng viên hướng dẫn | Cao | Cao | Tham vấn và cập nhật theo mốc |
| 7 | Hội đồng đánh giá / Bộ môn CSE392 (QLDA CNTT) | Nghiệm thu hồ sơ và chấm bảo vệ | Cao | Trung bình (Cao lúc bảo vệ) | Giữ hài lòng; nộp đủ hồ sơ, ảnh & slide đúng hạn |
| 8 | Đơn vị quản trị hạ tầng GPU (Lab / Cloud) | Cung cấp hạ tầng 1–2 GPU nghiên cứu | Cao | Trung bình | Tuân thủ hạn mức & an toàn Sandbox; liên hệ khi có sự cố |
| 9 | Cộng đồng nghiên cứu / Người dùng thử nghiệm Giải tích | Đối tượng tham khảo & thử nghiệm Demo | Thấp | Trung bình | Cung cấp `README.md`, cấu hình tái lập minh bạch |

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
| Level 3 | Thay đổi phạm vi, ngân sách, mục tiêu hoặc rủi ro lớn cần trình CR *(gói dự phòng `2.4/4.6/6.2` cần CR Mức 2; thay đổi lớn cần CR Mức 3)* | PM và CCB/GVHD theo thẩm quyền | Đánh giá tác động WBS/PERT/CPM/BAC và quyết định theo quy trình Change Control 6 bước |

**Thời hạn phản hồi đề xuất:** lỗi Critical báo PM ngay, trong ngày xác nhận owner và hướng xử lý; lỗi High báo trong 1 ngày (phù hợp R03/A6), Medium/Low cập nhật tại kỳ rà soát. Theo dõi ≥2 lần/tuần và hằng ngày khi cảnh báo đỏ; chưa coi thời hạn này là cam kết nếu PM chưa thông qua. Mọi quyết định và evidence ghi lại trên Issue.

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
| QA-R01 | 13/12/2026 | WBS 1.1 / #1 | Review tổng quan, SMART & stakeholders | Nguyễn Thị Như Ý | **Pass** | [PM APPROVED #1](https://github.com/nhuy3011/project-qldacnttt/issues/1#issuecomment-7667673055), [commit 62b5a54](https://github.com/nhuy3011/project-qldacnttt/commit/62b5a543965cb4a24f7f1c4e5f4d25fd907f157c). |
| QA-R02 | 13/12/2026 | WBS 1.2 / #2 | Review Scope Statement | Nguyễn Thị Như Ý | **Pass** | [PM APPROVED #2](https://github.com/nhuy3011/project-qldacnttt/issues/2#issuecomment-7669165248), [commit 5db4656](https://github.com/nhuy3011/project-qldacnttt/commit/5db4656987368541439d71899f45630bba017c01). |
| QA-R03 | 13/12/2026 | WBS 1.3 / #3 | Review WBS và từ điển WBS | Nguyễn Thị Như Ý | **Pass** | [PM APPROVED #3](https://github.com/nhuy3011/project-qldacnttt/issues/3#issuecomment-7668955750), [commit 70b9c69](https://github.com/nhuy3011/project-qldacnttt/commit/70b9c69). |
| QA-R04 | 13/12/2026 | WBS 1.4 / #4 | Review ma trận RACI và Change Control | Nguyễn Thị Như Ý | **Pass** | [PM APPROVED #4](https://github.com/nhuy3011/project-qldacnttt/issues/4#issuecomment-7667911608), [comment bàn giao RACI](https://github.com/nhuy3011/project-qldacnttt/issues/4#issuecomment-7652050193). |
| QA-R05 | 28/12/2026 | FINAL-01 #26 | Rà soát WBS–PERT–CPM–BAC, L01–L10 | Nguyễn Thị Như Ý | **Fail** (chưa đủ điều kiện nghiệm thu cuối) | [Báo cáo review đợt 6](https://github.com/nhuy3011/project-qldacnttt/issues/26#issuecomment-8154658448); [Tệp 01](01_tong_hop_du_an_va_baseline.md); còn điểm mở liên quan GVHD, Code Freeze, RAM, GPU/hiện vật. |
| QA-R06 | 28/12/2026 | #34 / audit R02 | Bộ kiểm soát split, verifier, benchmark: kiểm thử 16 kịch bản fixture | Ngô Thị Thanh Vân | **Pass** (chỉ công cụ/fixture) | [log chạy thật](audit_r02_test.txt), [báo cáo #34](https://github.com/nhuy3011/project-qldacnttt/issues/34#issuecomment-8153341289); 16/16 đúng kỳ vọng, không chứng minh D1–D4 thật. |
| QA-R07 | 29/12/2026 | Tệp 03 / #27 | So bảng RACI với bảng gốc: 21 gói lõi, 6 cột trách nhiệm/gói | Lê Việt Du (AI hỗ trợ đối chiếu) | **Pass** | 21/21 dòng × 6 cột = 126/126 ô khớp; [RACI gốc](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md) blob `4d54a2a`; bản trước rà soát blob `78e7e94`. |
| QA-R08 | 29/12/2026 | Tệp 03 / #27 | Kiểm tra các liên kết Markdown tới tài liệu baseline trên nhánh nhóm | Lê Việt Du (AI hỗ trợ đối chiếu) | **Pass** | 6/6 đường dẫn tương đối duy nhất của bản trước rà soát tồn tại trong tree nhánh tại commit [c7402c3](https://github.com/nhuy3011/project-qldacnttt/commit/c7402c3ea1a5fd4f725e96b020e25965d481e840). |
| QA-R09 | 29/12/2026 | Tệp 03 / #27 | Đối chiếu phân công FINAL với Issue #32/#33/#35 | Lê Việt Du (AI hỗ trợ đối chiếu) | **Fail → sửa** | Bản trước ghi đảo #32 và #35; đối chiếu [#32](https://github.com/nhuy3011/project-qldacnttt/issues/32), [#33](https://github.com/nhuy3011/project-qldacnttt/issues/33), [#35](https://github.com/nhuy3011/project-qldacnttt/issues/35); chỉnh mục 7.2 và cập nhật phạm vi #26–#35. |
| QA-R10 | 29/12/2026 | Tệp 03 / #27 | Kiểm tra 02 biên bản họp định kỳ từ 28/12 | Lê Việt Du (AI hỗ trợ rà soát) | **Fail — còn mở** | Mục 12 còn biểu mẫu; chủ nhiệm #27 xác nhận chưa họp đủ hai buổi. Tree nhánh tại c7402c3 không có file biên bản riêng được đặt tên nhận diện. Không suy diễn rằng không có họp ngoài GitHub. |

Các dòng R01–R04 là review hồi cứu có comment phê duyệt, không phải ca test phần mềm. R05/R06 được trích từ báo cáo thực tế của nhóm; R07–R10 là rà soát hồ sơ ngày 29/12 có AI hỗ trợ, không mạo nhận người dùng đã tự chạy test. Không lấy Pass kiểm thử fixture hoặc review tài liệu thay cho KPI thực nghiệm.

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
| `BUG-TECH-001` | Lỗi kỹ thuật runtime (Parser/Verifier/Sandbox/RLVR) | — | Theo RACI từng gói | **Chưa đánh giá** | Chưa có log kỹ thuật thật; bổ sung và gắn Issue khi có hiện vật D1–D4. |
| `BUG-DOC-03` | Đảo Issue #32/#35; thiếu ánh xạ ngày Gate, DoD có 6 thay vì 4–5 điều kiện | Medium | Lê Việt Du (#27) | **Đã sửa trong bản 29/12, chờ PM review** | Mục 3, 6, 7.2; QA-R09. |
| `BLOCK-F06` | Chưa đủ 2 biên bản họp định kỳ thực tế từ 28/12 | High (hồ sơ BTL) | Lê Việt Du, phối hợp PM | **Đang mở** | Chủ nhiệm xác nhận chưa họp đủ; bổ sung theo mục 12 trước khi trình nghiệm thu #27. |

## 12. BIÊN BẢN HỌP VÀ REVIEW

### 12.1. Khung biên bản họp số 01 (chờ cuộc họp thực tế)

**Chủ đề dự kiến:** Rà soát kế hoạch QA/QC và tiến độ FINAL-04.

| Trường | Thông tin |
|---|---|
| Thời gian | [Điền thời gian họp thực tế] |
| Địa điểm/nền tảng | [Điền thực tế] |
| Chủ trì | [Người chủ trì thực tế] |
| Thư ký | [Người ghi biên bản thực tế] |
| Thành phần | [Danh sách người tham dự thực tế] |
| Nội dung | Rà soát tiêu chí nghiệm thu, checklist và trách nhiệm QA/QC |
| Kết luận | [Điền quyết định đã thống nhất] |
| Công việc tiếp theo | [Người phụ trách và thời hạn] |

### 12.2. Khung biên bản họp số 02 (chờ cuộc họp thực tế)

**Chủ đề dự kiến:** Rà soát kế hoạch truyền thông và nghiệm thu tài liệu.

| Trường | Thông tin |
|---|---|
| Thời gian | [Điền thời gian họp thực tế] |
| Địa điểm/nền tảng | [Điền thực tế] |
| Chủ trì | [Người chủ trì thực tế] |
| Thư ký | [Người ghi biên bản thực tế] |
| Thành phần | [Danh sách người tham dự thực tế] |
| Nội dung | Kiểm tra Communication Matrix, Escalation và tính nhất quán với RACI |
| Kết luận | [Điền quyết định đã thống nhất] |
| Công việc tiếp theo | [Người phụ trách và thời hạn] |

**Trạng thái 29/12/2026: CHỜ MINH CHỨNG — chưa đủ hai buổi họp thực tế, F06 chưa đạt.** Đề xuất PM sắp xếp hai buổi trước hạn #27 (06/01/2027), ví dụ 30/12 và 04/01 nếu nhóm đồng ý; đây là lịch dự kiến, không phải cuộc họp đã diễn ra. Nội dung và người chủ trì trong biểu mẫu chỉ là đề xuất. Mỗi biên bản cần ghi rõ việc đã làm, vướng mắc, quyết định, phân công tiếp (owner + hạn), người tham dự và nguồn kiểm chứng.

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
| Nhân lực & RACI | 5 thành viên (`nhom10-66httt2`), 24 Issues `#1`–`#24` + 10 Issues `M_FINAL` `#26`–`#35` | Theo dõi đúng người giữ `A`/`R` trong RACI gốc |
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
| Commit | `docs(nhom10-66httt2): [final] <mô tả phần việc thực tế> (Refs #27)` trong giai đoạn In Progress/In Review; PM đóng sau nghiệm thu |
| Review | PM kiểm tra tài liệu và minh chứng |
| Nghiệm thu | Chỉ hoàn tất sau khi PM xác nhận |

Mọi thay đổi cần giữ lịch sử Git để có thể truy xuất và đối chiếu.

### 14.1. Checklist bàn giao #27 (F05/F06/F10/F11/F12)

- [x] F05: 5 đặc tính ISO/IEC 25010 có mục tiêu, cách đo, minh chứng yêu cầu; DoD 5 điều kiện; ≥5 dòng review/test thật và phân biệt fixture với hiện vật thật.
- [x] F06 (phần kế hoạch): K = 10 kênh nội bộ, Stakeholder Register + Power/Interest, Communication Matrix và escalation.
- [ ] F06 (biên bản): 2 biên bản định kỳ thực tế từ 28/12/2026 — chưa đủ.
- [x] F10: đã nhận việc trên #27, comment xác nhận; theo dõi In Progress.
- [ ] F10: chuyển In Review sau khi đủ minh chứng F06; PM nghiệm thu Done/đóng Issue.
- [ ] F11/F12: PM kiểm tra SHA [final], nhánh nhóm, chỉ sửa tệp được giao, không commit main; không tick nghiệm thu trước khi kiểm tra commit.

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
| 1.2 | 29/12/2026 | Rà soát baseline/RACI, định lượng cách đo F05, DoD 5 điều kiện, cổng mốc, sửa #32/#35, log QA có nguồn thật và công khai blocker F06 | Lê Việt Du (AI hỗ trợ) |
| 1.3 | Chờ cập nhật | Bổ sung 02 biên bản họp thực tế khi đủ minh chứng; cập nhật review theo PM | Lê Việt Du |
