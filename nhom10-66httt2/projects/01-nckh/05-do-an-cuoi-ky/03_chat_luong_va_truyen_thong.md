# 03. KẾ HOẠCH CHẤT LƯỢNG QA/QC VÀ TRUYỀN THÔNG

- **Dự án:** Nâng cao năng lực lập luận toán Giải tích của mô hình ngôn ngữ lớn thông qua Học tăng cường và Tính toán ký hiệu.
- **Nhóm:** nhom10-66httt2 – Lớp 66HTTT2.
- **Học phần:** CSE392 – Quản lý dự án CNTT.
- **Người phụ trách:** Lê Việt Du – Tester (TEST/QA) (`@levietdu2006-bit`).
- **Issue:** [FINAL-04 – #27](https://github.com/nhuy3011/project-qldacnttt/issues/27) | [GitHub Project #10](https://github.com/users/nhuy3011/projects/10).
- **Milestone:** `M_FINAL - Đồ án Cuối kỳ CSE392` (`Due Date: 14/01/2027`; bảo vệ BTL `15/01/2027`; khóa nội bộ `13/01/2027`).
- **Nhánh:** `nhom10-66httt2`.
- **Ngày bắt đầu:** 28/12/2026.
- **Trạng thái hồ sơ (31/12/2026):** `In Progress` (`v1.3`); `F05` đã đính chính nguồn review `QA-R03`/`QA-R04` và bổ sung `QA-R11`; `F06` đã tích hợp [Biên bản họp số 01](bien_ban_hop_01.md) (`30/12/2026`, đạt `1/2` biên bản thật) — còn mở `BLOCK-F06` chờ Biên bản số 02 (dự kiến `04/01/2027`) và review chéo từ `@dieung100206` + PM `@nhuy3011`.
- **Hạn hoàn thành:** 06/01/2027.
- **Baseline đối chiếu:** [01_tong_hop_du_an_va_baseline.md](01_tong_hop_du_an_va_baseline.md) (`FINAL-01 #26`, bản trình In Review sau commit `b4b64da`, kế thừa `CR-000`; chưa phải xác nhận nghiệm thu cuối) & [Biên bản họp nhóm số 01](bien_ban_hop_01.md) (`0124203`).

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
| 2 | **Performance Efficiency**<br>*(Hiệu quả hiệu năng)* | Sandbox `D2`, Pipeline huấn luyện `D3`, Đánh giá `D4` | - Sandbox (`3.4`) áp dụng giới hạn *timeout* **2–5 giây/lượt** thực thi mã SymPy; không làm treo pipeline huấn luyện.<br>- Huấn luyện & suy luận LLM **3B–7B** vận hành bằng LoRA/QLoRA + *gradient checkpointing* trong giới hạn **120 GPU-hours** kế hoạch (mục tiêu baseline `1–2 GPU 24GB–80GB`; phương án sau họp `30/12` ưu tiên **Kaggle/Colab T4 16 GB/GPU** miễn phí — lưu ý `T4 x2` không mặc định gộp `32 GB` — và thuê dự phòng **RTX 3090 24 GB** có phê duyệt PM tối đa `20h`, không cộng thành `140h`), bắt buộc qua **pilot** kiểm soát OOM.<br>- Script đánh giá tự động (`5.1`) chạy hoàn tất bằng **01 lệnh** và xuất báo cáo JSON/CSV. |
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
| D3 | Baseline `#13` xong tại M1; SFT tuân thủ định dạng gọi công cụ > 90%; Reward Function chạy ổn định theo batch; RLVR hoàn tất trên cấu hình GPU đã duyệt (ưu tiên `T4 16 GB` miễn phí kèm pilot; chỉ thuê `RTX 3090 24 GB` tối đa `20h` khi PM duyệt CR/hạn mức R01), không OOM, có checkpoint/adapter và reward logs. Nghiệm thu phần lõi tại **M2 (24/01/2027)**; `4.6` (`#17`) chỉ kích hoạt sau M2 nếu có CR Mức 2. |
| D4 | Script đánh giá xuất JSON/CSV bằng 1 lệnh (`Pass@1`, **Tool Error Rate**, **tỷ lệ timeout Sandbox**); đủ 5 cấu hình Ablation Study trên cùng tập test đã khóa; mục tiêu Pass@1 tăng +10% đến +15% so với Baseline theo Charter. Nghiệm thu tại **M3 (14/02/2027)**. |
| D5 | Có cấu hình YAML/JSON, seed, `requirements.txt`, log W&B/TB, `README.md` và báo cáo NCKH; quy trình đánh giá tái lập được. Code Freeze bản chính NCKH tại **M3 (14/02/2027)** *(lưu ý: `01_tong_hop` ghi nhận khoảng cách `14/02 → 20/02` là 6 ngày so với quy định `≥ 1 tuần`, chờ PM/GVHD xác nhận; tách riêng khỏi lịch BTL CSE392 khóa nội bộ `13/01`, `M_FINAL 14/01`, bảo vệ `15/01`)*. |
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
6. Cập nhật tài liệu khi có góp ý từ PM và các thành viên (tích hợp Biên bản họp số 01, đồng bộ phương án GPU, làm rõ SLA, đính chính log F05 và hoàn thiện Biên bản họp số 02).
7. Bàn giao tài liệu và minh chứng qua GitHub (`Refs #27`) cho Reviewer chính (**Nguyễn Thị Diệu**) và PM (**Nguyễn Thị Như Ý**) nghiệm thu.

Người phụ trách Issue không tự thay thế quyền phê duyệt của PM hoặc người giữ vai trò A trong từng Work Package.

### 7.4. Phân công Review chéo 10 Issue `M_FINAL` *(chốt tại Cuộc họp số 01 ngày 30/12/2026)*

| Issue | Mã | Người thực hiện (`Owner`) | Reviewer chính | PM phối hợp |
| :---: | :---: | :--- | :--- | :--- |
| [`#26`](https://github.com/nhuy3011/project-qldacnttt/issues/26) | `FINAL-01` | Nguyễn Thị Như Ý | Ngô Thị Thanh Vân | Không tự review |
| [`#35`](https://github.com/nhuy3011/project-qldacnttt/issues/35) | `FINAL-02` | Nguyễn Thị Như Ý | Nguyễn Thị Hằng | Không tự review |
| [`#29`](https://github.com/nhuy3011/project-qldacnttt/issues/29) | `FINAL-03` | Ngô Thị Thanh Vân | Nguyễn Thị Hằng | Nguyễn Thị Như Ý |
| [`#27`](https://github.com/nhuy3011/project-qldacnttt/issues/27) | `FINAL-04` | Lê Việt Du | **Nguyễn Thị Diệu** | Nguyễn Thị Như Ý |
| [`#28`](https://github.com/nhuy3011/project-qldacnttt/issues/28) | `FINAL-05` | Nguyễn Thị Diệu | **Lê Việt Du** | Nguyễn Thị Như Ý |
| [`#32`](https://github.com/nhuy3011/project-qldacnttt/issues/32) | `FINAL-06` | Nguyễn Thị Hằng | Ngô Thị Thanh Vân | Nguyễn Thị Như Ý |
| [`#33`](https://github.com/nhuy3011/project-qldacnttt/issues/33) | `FINAL-07` | Nguyễn Thị Hằng | Nguyễn Thị Diệu | Nguyễn Thị Như Ý |
| [`#30`](https://github.com/nhuy3011/project-qldacnttt/issues/30) | `FINAL-08` | Nguyễn Thị Diệu | Ngô Thị Thanh Vân | Nguyễn Thị Như Ý |
| [`#34`](https://github.com/nhuy3011/project-qldacnttt/issues/34) | `FINAL-09` | Ngô Thị Thanh Vân | **Lê Việt Du** | Nguyễn Thị Như Ý |
| [`#31`](https://github.com/nhuy3011/project-qldacnttt/issues/31) | `FINAL-10` | Nguyễn Thị Như Ý | **Lê Việt Du** | Không tự review |

**Quy chuẩn bình luận review:** Reviewer bình luận trực tiếp trên Issue, nêu hạng mục đạt/chưa đạt, căn cứ tệp/commit SHA/log/ảnh thật, yêu cầu chỉnh sửa và điều kiện nghiệm thu; không tự review hoặc chuyển `Done` khi chưa có minh chứng.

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
| 8 | Đơn vị quản trị hạ tầng GPU / Nền tảng Cloud (`Kaggle`/`Colab` & Cloud thuê dự phòng) | Cung cấp hạ tầng GPU nghiên cứu (`T4 16 GB` miễn phí; dự phòng `RTX 3090 24 GB` tối đa `20h` khi duyệt) | Cao | Trung bình | Tuân thủ quota, chạy pilot trước khi scale, bật Sandbox & áp dụng SLA |
| 9 | Cộng đồng nghiên cứu / Người dùng thử nghiệm Giải tích | Đối tượng tham khảo & thử nghiệm Demo | Thấp | Trung bình | Cung cấp `README.md`, cấu hình tái lập minh bạch |

### 8.2. Ma trận Power/Interest *(đồng bộ với `01_tong_quan_va_muc_tieu.md`)*

| Nhóm | Power | Interest | Chiến lược |
|---|---|---|---|
| GVHD Đỗ Oanh Cường | Cao | Cao | **Manage Closely** — Báo cáo theo Milestone Gate, tham vấn khi có CR Mức 3 |
| 5 thành viên nhóm `nhom10-66httt2` (PM, Data, SymPy, ML/RL, QA) | Cao | Cao | **Manage Closely** — Họp tuần (*Weekly Sync*), rà soát GitHub Issues/PR liên tục |
| Hội đồng đánh giá / Bộ môn CSE392 | Cao | Trung bình | **Keep Satisfied** — Tuân thủ chuẩn cấu trúc thư mục, khóa kho trước bảo vệ ≥ 24h |
| Đơn vị quản trị hạ tầng GPU / Cloud | Cao | Trung bình | **Keep Satisfied** — Ưu tiên `T4 16 GB` miễn phí, chỉ thuê `RTX 3090 24 GB` tối đa `20h` khi có CR/duyệt PM, bắt buộc Sandbox timeout `2–5s` & tuân thủ SLA |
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

### 9.6. Quy định SLA (Service Level Agreement) — Kỹ thuật, Hạ tầng GPU và Khớp nối HSMT (`#27` ↔ `#28` ↔ `#30`)

Để cụ thể hóa **Mục `3.2 Yêu cầu chất lượng và SLA (theo tệp 03)`** trong [04_ho_so_goi_thau_rut_gon.md](04_ho_so_goi_thau_rut_gon.md) (`#28`) và đồng bộ phương án ứng phó GPU sau [Cuộc họp nhóm số 01](bien_ban_hop_01.md) (`30/12/2026`), Tệp 03 quy định rõ 03 nhóm SLA sau:

| Nhóm SLA | Phạm vi áp dụng | Chỉ tiêu / Cam kết mức dịch vụ | Cơ chế kiểm chứng & đối chiếu |
| :--- | :--- | :--- | :--- |
| **1. SLA Kỹ thuật & An toàn thực thi** | Sandbox `D2`, Đánh giá `D4`, Tái lập `D5` *(khớp `YC01`–`YC06` Tệp 04)* | - **Sandbox (`3.4`):** *Timeout* cứng **2–5 giây/lượt** (kiểm thử `R02` cho phép *overhead* ≤ `1s`); chặn **100%** truy cập OS/mạng/file; giới hạn RAM tiến trình.<br>- **Đánh giá & Tái lập:** Script chạy **01 lệnh** xuất JSON/CSV (`Pass@1`, `Tool Error Rate`, `Sandbox Timeout Rate`); lưu `checkpoint/config/seed`; **0** lộ API key/file trọng số lên Git.<br>- **Khóa kho nộp BTL:** Hoàn tất khóa hồ sơ/ảnh mới trước giờ bảo vệ **≥ 24 giờ** (`13/01/2027` cho mốc thi `15/01/2027`). | `test_audit_r02.py`, log Sandbox (`QA-T04`), kiểm tra diff & Board/Roadmap (`#35`). |
| **2. SLA Hạ tầng GPU & Khớp nối TOR (`#28`, `#30`)** | Máy trạm nhóm (`5` laptop), Cloud miễn phí & gói thuê dự phòng | - **Cấu hình cục bộ nhóm:** `5` laptop Core i7, **RAM 16 GB**, lưu trữ **512 GB/máy** *(sửa mô tả cũ `8–16 GB`; không dùng ảnh 1 máy đại diện cả 5 máy)*.<br>- **Phương án GPU sau họp `30/12`:** Baseline `1–2 GPU (24–80 GB VRAM)`; thực thi ưu tiên **Kaggle/Colab (`T4 16 GB/GPU`)** miễn phí *(lưu ý `T4 x2` không mặc định ghép thành `32 GB`)*; phương án thuê dự phòng **RTX 3090 24 GB hoặc tương đương** chỉ kích hoạt khi được PM phê duyệt trong hạn mức tối đa **`20 giờ` (`600.000 VNĐ`)**, nằm trong kế hoạch **`120 GPU-hours`** *(không cộng thành `140h`)* và không mua GPU/server riêng.<br>- **Điều kiện bắt buộc & đối chiếu HSMT `#28`:** Phải xác minh quota giờ còn lại và chạy **pilot** (`LoRA/QLoRA` + checkpoint); mọi cam kết hỗ trợ kỹ thuật môi trường `PyTorch/TRL/SymPy`, khôi phục phiên/checkpoint, bảo hành/xử lý sự cố trong **TOR/SLA của Tệp 04** phải khớp trần `BAC = 110.880.000 VNĐ`, `120 GPU-hours` / tối đa `20h` thuê bù và các mốc `M0–M3`. | Pilot log (`#30`), đối chiếu chéo `#27 ↔ #28` (Du review `#28`, Diệu review `#27`). |
| **3. SLA Truyền thông, Review chéo & Phản hồi sự cố** | Toàn bộ `5` thành viên & `10` Issue `M_FINAL` (`#26`–`#35`) | - **Review chéo Issue (`7.4`):** Reviewer phản hồi nhận xét đầu tiên trực tiếp trên Issue trong **≤ 24 giờ** kể từ khi owner chuyển `In Review` kèm comment bàn giao (hoặc đúng hạn phối hợp sau họp).<br>- **Phản hồi sự cố (`10.3`):** `Critical` báo PM ngay (**≤ 2 giờ**) & cô lập pipeline; `High` báo PM **≤ 12 giờ**, cập nhật phương án/ETA trên Issue **≤ 24 giờ**; `Medium` xử lý trong **1–2 ngày**; `Low` xử lý trong **2–3 ngày** / trước `13/01/2027`.<br>- **Theo dõi sai lệch tiến độ:** Owner các gói quá hạn (`#5, #6, #9–#13`) cập nhật `actual start/finish`, `remaining duration`, `ETA`, `blocker` & link minh chứng trên Issue. | GitHub Issue comments, timestamps commit `Refs #id`, Biên bản họp định kỳ (`Mục 12`). |

*(Lưu ý trung thực: Nhóm SLA trên là quy chuẩn kiểm soát chất lượng và cơ sở đối chiếu TOR/SLA giữa Tệp 03 với Tệp 04; chưa xác nhận đã thuê Cloud ngoài hoặc đạt KPI thực nghiệm trước khi có log pilot và chứng cứ thực tế tại `#30`, `#34`.)*

## 10. QUY TRÌNH ESCALATION

### 10.1. Các cấp xử lý

| Cấp | Tình huống | Người tiếp nhận | Hành động |
|---|---|---|---|
| Level 1 | Lỗi kỹ thuật thông thường | Thành viên phụ trách | Kiểm tra, sửa lỗi, ghi nhận |
| Level 2 | Lỗi kéo dài, ảnh hưởng tiến độ hoặc phụ thuộc giữa các thành viên *(ví dụ rủi ro cao: `#30` thiếu GPU, `#34` lỗi dữ liệu/benchmark, `#31` trễ đường găng)* | PM (`@nhuy3011`) + Risk Owner | Điều phối, phân bổ lại công việc, kích hoạt biện pháp ứng phó trên Issue `risk:high` |
| Level 3 | Thay đổi phạm vi, ngân sách, mục tiêu hoặc rủi ro lớn cần trình CR *(gói dự phòng `2.4/4.6/6.2` cần CR Mức 2; thay đổi lớn cần CR Mức 3)* | PM và CCB/GVHD theo thẩm quyền | Đánh giá tác động WBS/PERT/CPM/BAC và quyết định theo quy trình Change Control 6 bước |

**Thời hạn phản hồi đề xuất (khớp SLA Mục `9.6`):** lỗi `Critical` báo PM ngay (**≤ 2 giờ**), cô lập ngay và trong ngày xác nhận owner/hướng xử lý; lỗi `High` báo PM trong **≤ 12 giờ** và cập nhật ETA/hướng ứng phó trong **≤ 24 giờ** (phù hợp R03/A6); `Medium` xử lý trong **1–2 ngày**; `Low` cập nhật tại kỳ rà soát / trước `13/01/2027`. Theo dõi `≥ 2` lần/tuần và hằng ngày khi cảnh báo đỏ; mọi quyết định và evidence ghi lại trên Issue.

### 10.2. Luồng xử lý sự cố

1. Phát hiện và mô tả vấn đề.
2. Ghi nhận vào GitHub Issue hoặc nhật ký sự cố.
3. Xác định mức độ ảnh hưởng.
4. Chuyển cấp xử lý nếu vượt quyền hạn.
5. Đề xuất phương án giải quyết.
6. Thực hiện và kiểm tra lại.
7. Cập nhật trạng thái và đóng vấn đề sau khi được xác nhận.

### 10.3. Phân loại mức độ sự cố

| Mức độ | Mô tả | SLA phản hồi & xử lý | Hướng xử lý |
|---|---|---|---|
| Critical | Làm mất dữ liệu, lỗi bảo mật hoặc dừng pipeline quan trọng | Báo PM **≤ 2 giờ**; cô lập ngay | Dừng pipeline/batch, bảo toàn log & báo PM xử lý khẩn |
| High | Làm hỏng chức năng lõi hoặc ảnh hưởng milestone (`TF=0`, OOM, sai baseline) | Báo PM **≤ 12 giờ**; cập nhật ETA **≤ 24 giờ** | Ưu tiên xử lý, kích hoạt Escalation Level 2 |
| Medium | Lỗi chức năng phụ, lệch tài liệu chéo hoặc thiếu checklist | Xử lý trong **1–2 ngày** / trước review chéo | Đưa vào danh sách sửa và xác nhận lại |
| Low | Lỗi trình bày hoặc cải thiện nhỏ | Xử lý trong **2–3 ngày** / trước `13/01/2027` | Xử lý theo kế hoạch |

## 11. NHẬT KÝ QA/QC VÀ THEO DÕI LỖI

### 11.1. Nhật ký kiểm soát chất lượng & Review thực tế (`F05`)

#### 11.1a. Các lượt review hồ sơ & kiểm thử đã thực hiện có minh chứng trên GitHub

| ID | Ngày kiểm tra | Đối tượng / Issue | Hạng mục kiểm tra | Người kiểm tra | Kết quả | Minh chứng thực tế |
| :-: | :---: | :--- | :--- | :--- | :---: | :--- |
| QA-R01 | 13/12/2026 | WBS 1.1 / #1 | Review tổng quan, SMART & stakeholders | Nguyễn Thị Như Ý | **Pass** | [PM APPROVED #1](https://github.com/nhuy3011/project-qldacnttt/issues/1#issuecomment-7667673055), [commit 62b5a54](https://github.com/nhuy3011/project-qldacnttt/commit/62b5a543965cb4a24f7f1c4e5f4d25fd907f157c). |
| QA-R02 | 13/12/2026 | WBS 1.2 / #2 | Review Scope Statement | Nguyễn Thị Như Ý | **Pass** | [PM APPROVED #2](https://github.com/nhuy3011/project-qldacnttt/issues/2#issuecomment-7669165248), [commit 5db4656](https://github.com/nhuy3011/project-qldacnttt/commit/5db4656987368541439d71899f45630bba017c01). |
| QA-R03 | 13/12/2026 | WBS 1.3 / #3 | Review WBS và từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | Nguyễn Thị Như Ý | **Pass** | [PM APPROVED #3](https://github.com/nhuy3011/project-qldacnttt/issues/3#issuecomment-7668955750), [commit 0ca4500](https://github.com/nhuy3011/project-qldacnttt/commit/0ca45006f07eede6357879860b2cdfca3406ef37) *(đính chính khỏi `70b9c69` thuộc `#4`)*. |
| QA-R04 | 13–16/12/2026 | WBS 1.4 / #4 | Review ma trận RACI, Change Control & cập nhật bảng ánh xạ `WBS 1.4` | Nguyễn Thị Như Ý | **Pass** | [PM APPROVED #4](https://github.com/nhuy3011/project-qldacnttt/issues/4#issuecomment-7667911608), [comment bàn giao RACI](https://github.com/nhuy3011/project-qldacnttt/issues/4#issuecomment-7652050193), [commit 70b9c69](https://github.com/nhuy3011/project-qldacnttt/commit/70b9c6927936e36ab0987ef571e6dcdfd03d4eec) & [`3fd3f5c`](https://github.com/nhuy3011/project-qldacnttt/commit/3fd3f5c5f63f9509dc96cf187a7f7adea93fbbdc). |
| QA-R05 | 28/12/2026 | FINAL-01 #26 | Rà soát WBS–PERT–CPM–BAC, L01–L10 | Nguyễn Thị Như Ý | **Fail** (chưa đủ điều kiện nghiệm thu cuối) | [Báo cáo review đợt 6](https://github.com/nhuy3011/project-qldacnttt/issues/26#issuecomment-8154658448); [Tệp 01](01_tong_hop_du_an_va_baseline.md); còn điểm mở liên quan GVHD, Code Freeze, RAM, GPU/hiện vật. |
| QA-R06 | 28/12/2026 | #34 / audit R02 | Bộ kiểm soát split, verifier, benchmark: kiểm thử 16 kịch bản fixture | Ngô Thị Thanh Vân | **Pass** (chỉ công cụ/fixture) | [log chạy thật](audit_r02_test.txt), [báo cáo #34](https://github.com/nhuy3011/project-qldacnttt/issues/34#issuecomment-8153341289); 16/16 đúng kỳ vọng, không chứng minh D1–D4 thật. |
| QA-R07 | 29/12/2026 | Tệp 03 / #27 | So bảng RACI với bảng gốc: 21 gói lõi, 6 cột trách nhiệm/gói | Lê Việt Du (AI hỗ trợ đối chiếu) | **Pass** | 21/21 dòng × 6 cột = 126/126 ô khớp; [RACI gốc](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md) blob `4d54a2a`; bản trước rà soát blob `78e7e94`. |
| QA-R08 | 29/12/2026 | Tệp 03 / #27 | Kiểm tra các liên kết Markdown tới tài liệu baseline trên nhánh nhóm | Lê Việt Du (AI hỗ trợ đối chiếu) | **Pass** | 6/6 đường dẫn tương đối duy nhất của bản trước rà soát tồn tại trong tree nhánh tại commit [c7402c3](https://github.com/nhuy3011/project-qldacnttt/commit/c7402c3ea1a5fd4f725e96b020e25965d481e840). |
| QA-R09 | 29/12/2026 | Tệp 03 / #27 | Đối chiếu phân công FINAL với Issue #32/#33/#35 | Lê Việt Du (AI hỗ trợ đối chiếu) | **Fail → sửa** | Bản trước ghi đảo #32 và #35; đối chiếu [#32](https://github.com/nhuy3011/project-qldacnttt/issues/32), [#33](https://github.com/nhuy3011/project-qldacnttt/issues/33), [#35](https://github.com/nhuy3011/project-qldacnttt/issues/35); chỉnh mục 7.2 và cập nhật phạm vi #26–#35. |
| QA-R10 | 29/12/2026 | Tệp 03 / #27 | Kiểm tra 02 biên bản họp định kỳ từ 28/12 | Lê Việt Du (AI hỗ trợ rà soát) | **Fail → đang cập nhật** | Tại `29/12` chưa họp đủ hai buổi; đến `30/12` đã họp và ban hành [Biên bản số 01](bien_ban_hop_01.md) (`0124203`); còn chờ Biên bản số 02 (`04–05/01/2027`). |
| QA-R11 | 30/12/2026 | 10 Issue `M_FINAL` (`#26`–`#35`) | Cuộc họp rà soát tiến độ & đối chiếu chéo toàn bộ hồ sơ cuối kỳ; phát hiện nhầm mã commit `QA-R03`, thiếu Biên bản 01, cần đồng bộ GPU & làm rõ SLA | Cả nhóm (`05/05`), PM Nguyễn Thị Như Ý chủ trì | **Conditional → Đang sửa (v1.3)** | [Biên bản họp số 01](bien_ban_hop_01.md) (`0124203`); đã đính chính `QA-R03`/`QA-R04`, tích hợp Biên bản 01, bổ sung GPU/SLA tại Tệp 03 v1.3. |

Các dòng R01–R04 là review hồi cứu có comment phê duyệt kèm commit nguồn chính xác của từng gói (`WBS 1.1`–`1.4`), không phải ca test phần mềm. R05/R06 được trích từ báo cáo thực tế của nhóm; R07–R10 là rà soát hồ sơ ngày 29/12 có AI hỗ trợ; R11 là kết quả rà soát chính thức tại Cuộc họp nhóm số 01 ngày 30/12/2026. Không lấy Pass kiểm thử fixture hoặc review tài liệu thay cho KPI thực nghiệm.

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
| `BUG-DOC-03` | Đảo Issue #32/#35; thiếu ánh xạ ngày Gate, DoD có 6 thay vì 4–5 điều kiện | Medium | Lê Việt Du (#27) | **Đã sửa (`v1.2`, `5901f04`)** | Mục 3, 6, 7.2; QA-R09. |
| `BUG-DOC-04` | Nguồn review `QA-R03` (`WBS 1.3 / #3`) gắn nhầm commit `70b9c69` (`Refs #4` / `WBS 1.4`); Tệp 03 chưa có bảng SLA khớp Tệp 04 `#28` và chưa đồng bộ phương án GPU sau họp `30/12` | Medium | Lê Việt Du (#27) | **Đã sửa (`v1.3`, chờ PM review)** | Đính chính `QA-R03` (`0ca4500`) & `QA-R04` (`70b9c69`, `3fd3f5c`); thêm Mục `7.4`, `9.6` (SLA) & đồng bộ GPU tại Mục `2`, `4`, `8`, `13.2`. |
| `BUG-SCHED-01` | 7 Issue WBS quá Target Date vẫn `Todo` tại lần đối chiếu `30/12` (`#5, #6` Vân; `#9–#12` Du; `#13` Diệu), `#7` chờ xác nhận lõi M1, `#14/#15/#21` đã tới hạn bắt đầu | High | Owner từng Issue; Ý (`#31`) tổng hợp | **Đang theo dõi** | Theo Biên bản họp 01: mỗi owner cập nhật `actual start/finish`, `remaining duration`, `ETA`, `blocker` & minh chứng trên Issue. |
| `BLOCK-F06` | Cần đủ 02 biên bản họp định kỳ thực tế từ `28/12/2026` | High (hồ sơ BTL) | Lê Việt Du, phối hợp PM | **Đang mở (`1/2` biên bản)** | Đã có & tích hợp [Biên bản họp số 01](bien_ban_hop_01.md) (`30/12/2026`, `0124203`); còn chờ Biên bản số 02 (dự kiến `04/01/2027`, hoàn thiện `05/01/2027`) trước khi trình nghiệm thu `#27`. |

## 12. BIÊN BẢN HỌP VÀ REVIEW (`F06`)

**Trạng thái `F06` (cập nhật 31/12/2026):** **`BLOCK-F06` — Đang hoàn thiện (`1/2` biên bản thật)**.
- **Biên bản họp số 01 (`30/12/2026`):** **Đã hoàn thành & tích hợp** tại Mục `12.1` (tài liệu gốc: [bien_ban_hop_01.md](bien_ban_hop_01.md), commit `0124203`).
- **Biên bản họp số 02 (dự kiến `04/01/2027`, hoàn thiện `05/01/2027`):** **Chưa diễn ra** (giữ khung trống đến khi họp thật).

### 12.1. Biên bản họp nhóm số 01 — Rà soát tiến độ Đồ án cuối kỳ *(chính thức)*

| Trường | Thông tin thực tế |
| :--- | :--- |
| **Thời gian** | `20h00 – 21h00` ngày `30/12/2026` (`01 giờ`) |
| **Địa điểm / Nền tảng** | Họp trực tuyến qua **Google Meet** |
| **Chủ trì & Thư ký** | **Nguyễn Thị Như Ý** (PM) |
| **Thành phần tham dự** | **05/05 thành viên (100%):** Nguyễn Thị Như Ý, Ngô Thị Thanh Vân, Lê Việt Du, Nguyễn Thị Diệu, Nguyễn Thị Hằng *(vắng mặt: 0)* |
| **Trạng thái & Tài liệu gốc** | Biên bản chính thức đã được PM xác nhận thống nhất bởi `05/05` thành viên; xem toàn văn tại [bien_ban_hop_01.md](bien_ban_hop_01.md) (`0124203`, `Refs #27, #35`). *(Không ghi nhận chữ ký riêng hoặc ảnh/log Meet khi chưa có file đính kèm.)* |
| **Mục đích** | Rà soát 10 Issue `M_FINAL` (`#26`–`#35`); đối chiếu Task 01–04; nhận diện tồn đọng; thống nhất hướng xử lý, phân công review chéo (`7.4`) và hạn phối hợp trước mốc khóa nội bộ `13/01/2027`. |

**Tóm tắt kết quả rà soát & 06 nhóm quyết định thống nhất tại cuộc họp `30/12/2026`:**
- **Trạng thái đối chiếu Project `30/12`:** `4 In Review` (`#26, #29, #31, #35`), `3 In Progress` (`#27, #30, #34` — riêng `#30` owner báo đã chuyển `In Review`, cần đồng bộ Status), `3 Todo` (`#28, #32, #33`), `0 Done`.
- **Quyết định 1 (3 Baseline & cấu hình nhóm):** Giữ nguyên `31` gói WBS (`21` lõi, `3` dự phòng, `7` ngoài phạm vi), `500h` PERT cơ sở (`575h ≤ 630h`), `82` ngày, `BAC = 110.880.000 VNĐ`; không kích hoạt `#8, #17, #22` khi chưa duyệt CR; cập nhật cấu hình nhóm thành `5` laptop Core i7 / `RAM 16 GB` / `512 GB`.
- **Quyết định 2 (Phương án GPU R01 `#30`):** Ưu tiên miễn phí **Kaggle/Colab (`T4 16 GB/GPU`)** (`T4 x2` không mặc định là `32 GB`); thuê dự phòng **RTX 3090 24 GB** (hoặc tương đương) chỉ khi được PM duyệt tối đa `20h` (`120 GPU-hours` và `20h` thuê bù không cộng thành `140h`); bắt buộc xác minh quota và pilot trước khi scale, không mua GPU/server riêng.
- **Quyết định 3 (Tách lịch BTL khỏi NCKH & 7 gói quá hạn):** Giữ mốc BTL khóa nội bộ `13/01/2027`, `M_FINAL 14/01/2027`, bảo vệ `15/01/2027` (khóa trước giờ thi `≥ 24h`); PM xác minh Code Freeze `14/02 → 20/02` với GVHD; `7` Issue quá hạn (`#5, #6, #9–#13`) phải báo cáo `actual/remaining/ETA/blocker` kèm minh chứng.
- **Quyết định 4 (HSMT `#28`, EVM & R01–R03):** Giữ EVM 50% và chấm thầu `#28` là mô phỏng học tập (TOR/SLA khớp Tệp `01–03`); yêu cầu artifact thật khi kết luận KPI, QA/QC và nghiệm thu; giữ `R01–R03` ở mức `risk:high`.
- **Quyết định 5 (Kế hoạch hành động 12 đầu việc & Review chéo `7.4`):** Diệu bàn giao `#30` (`31/12`), `#28` (`02/01`); Ý xử lý điểm mở `#26` (`02/01`); Vân hoàn thiện `#29` (`03/01`); **Du tích hợp Biên bản 01 (`31/12`), đồng bộ GPU & làm rõ SLA trước `04/01/2027`, hoàn thiện Biên bản 02 (`05/01`, Target `#27` `06/01`)**; Hằng làm Tệp 05 (`04–12/01`) & slide (`08–13/01`); toàn nhóm review chéo & khóa hồ sơ/ảnh mới chậm nhất `13/01/2027`.
- **Quyết định 6 (Quy trình GitHub):** `100%` commit `[final]` trên nhánh `nhom10-66httt2` theo cú pháp `docs(nhom10-66httt2): [final] <noi dung> (Refs #<issue>)`; đủ `5` thao tác trên mỗi Issue; không tự review hoặc đánh `Done` thiếu minh chứng.

### 12.2. Khung biên bản họp số 02 (dự kiến 04/01/2027, hoàn thiện 05/01/2027)

**Chủ đề dự kiến:** Kiểm tra kết quả sửa `#26/#27/#28/#29/#30`, review chéo, tiến độ `#32/#33/#34`, điểm nghẽn `R03` và nghiệm thu `F06`.

| Trường | Thông tin |
|---|---|
| Thời gian | [Điền thời gian họp thực tế — dự kiến 04/01/2027] |
| Địa điểm/nền tảng | [Điền thực tế] |
| Chủ trì | Nguyễn Thị Như Ý |
| Thư ký | [Người ghi biên bản thực tế] |
| Thành phần | [Danh sách người tham dự thực tế] |
| Nội dung | Rà soát kết quả xử lý sau Cuộc họp số 01 (`#26`–`#30`), tiến độ `#32`–`#34`, `R03` (`#31`), đối chiếu SLA & tính nhất quán RACI |
| Kết luận | [Điền quyết định đã thống nhất] |
| Công việc tiếp theo | [Người phụ trách và thời hạn] |

**Lưu ý:** Mục `12.2` giữ nguyên biểu mẫu trống cho đến khi cuộc họp số 02 thực sự diễn ra; không được điền trước thời gian, người tham dự hoặc kết luận giả. Có thể đính kèm link biên bản hoặc ảnh chụp được nhóm đồng ý chia sẻ sau cuộc họp.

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
| [04_ho_so_goi_thau_rut_gon.md](04_ho_so_goi_thau_rut_gon.md) | HSMT rút gọn, TOR và SLA (`#28`, `d1a6629`) |
| [bien_ban_hop_01.md](bien_ban_hop_01.md) | Biên bản họp nhóm số 01 ngày `30/12/2026` (`#27`, `#35`, `0124203`) |

### 13.2. Bảng đối chiếu

| Nội dung | Baseline hiện hành | Cách kiểm soát |
|---|---|---|
| Phạm vi | `D1`–`D6` | Không tự ý thêm Deliverable |
| Cơ cấu WBS | 31 gói cấp 3: 21 lõi, 3 dự phòng có điều kiện (`2.4`, `4.6`, `6.2`), 7 ngoài phạm vi | Theo dõi riêng từng nhóm; `CR-01 #25` đã bị từ chối; chỉ kích hoạt dự phòng khi có CR duyệt |
| Nhân lực & RACI | 5 thành viên (`nhom10-66httt2`), 24 Issues `#1`–`#24` + 10 Issues `M_FINAL` `#26`–`#35` | Theo dõi đúng người giữ `A`/`R` trong RACI gốc & bảng review chéo Mục `7.4` |
| Giờ công PERT & Quỹ giờ | `500 h` cơ sở (`390 h` lõi + `110 h` ẩn/SPOF) + `75 h` dự phòng 15% = `575 h ≤ 630 h` khả dụng | Theo dõi Estimate và cân bằng tải theo giai đoạn (`GĐ1` 207,5h / `GĐ2` 146h / `GĐ3` 146,5h) |
| Lịch biểu NCKH & BTL | NCKH `82 ngày` (`01/12/2026–20/02/2027`, Code Freeze `14/02/2027`); BTL `M_FINAL` `14/01/2027`, thi `15/01/2027`, khóa nội bộ `13/01/2027` | Kiểm tra điểm mở Code Freeze 6 ngày so với `≥ 1 tuần` tại `#26`; theo dõi 7 Issue quá hạn; không nhầm hạn BTL với hạn NCKH |
| Ngân sách BAC BTL, Hạ tầng & SLA | **BAC = 110.880.000 VNĐ** (`500h × 200.000đ + 800.000đ + 10%` dự phòng); `5` laptop Core i7 / `16 GB RAM` / `512 GB`; `120 GPU-hours` (ưu tiên `Kaggle/Colab T4 16 GB`, thuê dự phòng `RTX 3090 24 GB` tối đa `20h = 600.000đ` không cộng thành `140h`); tiền mặt tối đa `880.000đ` | Đối chiếu thống nhất tại `01_tong_hop`, `02_chi_phi`, `04_ho_so_goi_thau` (`TOR/SLA` khớp Mục `9.6`) & slide |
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

- [x] F05: 5 đặc tính ISO/IEC 25010 có mục tiêu, cách đo, minh chứng yêu cầu; DoD 5 điều kiện; ≥5 dòng review/test thật đã đính chính nguồn `QA-R03`/`QA-R04` (`0ca4500`/`70b9c69`) và phân biệt fixture với hiện vật thật.
- [x] F06 (phần kế hoạch & SLA): $K = 10$ kênh nội bộ ($15$ kênh với GVHD), Stakeholder Register + Power/Interest, Communication Matrix, escalation, phương án GPU sau họp `30/12` và Mục `9.6` (SLA khớp Tệp 04 `#28`).
- [x] F06 (biên bản 01): đã họp thực tế `30/12/2026` và tích hợp [bien_ban_hop_01.md](bien_ban_hop_01.md) vào Mục `12.1` (`1/2` biên bản).
- [ ] F06 (biên bản 02): còn thiếu Biên bản họp định kỳ số 02 (dự kiến `04/01/2027`, hoàn thiện `05/01/2027`).
- [x] F10: đã nhận việc trên `#27`, comment xác nhận; theo dõi `In Progress`.
- [ ] F10: chuyển `In Review` sau khi đủ minh chứng F06 và qua review chéo từ `@dieung100206`; PM nghiệm thu `Done`/đóng Issue.
- [ ] F11/F12: PM kiểm tra SHA `[final]`, nhánh nhóm, chỉ sửa tệp được giao, không commit main; không tick nghiệm thu trước khi kiểm tra commit.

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
| 1.2 | 29/12/2026 | Rà soát baseline/RACI, định lượng cách đo F05, DoD 5 điều kiện, cổng mốc, sửa #32/#35, log QA có nguồn thật và công khai blocker F06 (`5901f04`) | Lê Việt Du (AI hỗ trợ) |
| 1.3 | 31/12/2026 | Đính chính nguồn review `QA-R03`/`QA-R04` (`0ca4500`/`70b9c69`) và thêm `QA-R11`, tích hợp [Biên bản họp số 01](bien_ban_hop_01.md) (`12.1`) & cập nhật `BLOCK-F06`, bổ sung phân công review chéo (`7.4`), đồng bộ phương án GPU `30/12` & làm rõ SLA (`9.6`, `10.3`) khớp Tệp 04 `#28` | Lê Việt Du |
| 1.4 | [Dự kiến 05/01/2027] | Bổ sung Biên bản họp số 02 thực tế (họp `04/01/2027`), chốt `F06` và cập nhật kết quả review chéo `#27`/`#28`/`#31`/`#34` | [Người cập nhật] |
