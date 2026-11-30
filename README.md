# Day 16 · Đề A · Tìm thêm ảnh có người nhỏ bị bỏ sót

Tìm thêm ảnh chứa người nhỏ mà mô hình đã bỏ sót. So sánh cách tìm của nhóm với chọn ngẫu nhiên. Đây là bài làm theo nhóm.

## Nộp bài theo 4 bước

1. Sao chép cả thư mục mẫu của đề A. Giữ nguyên tên tệp và tiêu đề cột CSV.
2. Mở `submission.json`. Điền mã nhóm vào `group_id` và cấu hình thử nghiệm vào mục `protocol`. Giữ nguyên `schema` và `track`. Đổi `status` thành `completed` nếu đã hoàn thành, hoặc `partial` nếu nộp phần đã làm. Với bài chạy lỗi, ghi bước lỗi, log và hướng sửa trong báo cáo.
3. Điền `data_manifest.csv` và các bảng trong `evidence/` rồi lưu CSV dạng UTF-8. Hoàn thành phần **Khung báo cáo nộp bài** bên dưới.
4. Chuẩn bị một link repo hoặc notebook mà người chấm có quyền xem. Đặt README, JSON và CSV cùng bài nộp. Nếu dùng notebook, đính kèm hoặc liên kết tới các tệp minh chứng từ notebook. Xem thông báo của Lab Coach về kênh nộp, thời hạn và ai cần gửi link.

## Cách làm và ghi kết quả

- Trong `protocol.target_failure`, định nghĩa người nhỏ và thế nào là một ca bỏ sót. Nếu dùng mô hình phát hiện, ghi phiên bản, ngưỡng tin cậy và ngưỡng IoU (độ chồng giữa hai khung bao) dùng để xác minh.
- Chọn cùng `K` ảnh từ cùng kho ứng viên cho hai cách. Dùng chọn ngẫu nhiên làm đối chứng. Tách tập dùng để phát triển phương pháp khỏi kho ứng viên. Nếu giả lập kho chưa gán nhãn, chỉ mở nhãn sau khi đã chốt danh sách.
- Điền `evidence/selected.csv`. Đặt `method=baseline` cho chọn ngẫu nhiên và `method=proposed` cho cách của nhóm. Đánh `rank` từ 1 đến `K` riêng cho mỗi cách. `verified=true` khi ảnh có lỗi mục tiêu đã xác minh, `false` khi đã kiểm và ảnh không có lỗi đó.
- Báo tỷ lệ ảnh có lỗi mục tiêu cho từng cách và mức chênh theo điểm phần trăm. Nếu đối chứng bằng 0, chỉ báo chênh lệch. Minh họa ít nhất **3 ảnh** đúng hoặc sai bằng tư liệu được phép chia sẻ.

## Các cột dễ nhầm

| Trường | Cách điền |
| --- | --- |
| `group_id` | Trong `submission.json` là mã **nhóm học viên**. Trong `data_manifest.csv` là mã **cảnh, chuyến, phiên thu hoặc người tham gia** dùng để gom mẫu liên quan. Dùng `unknown` khi chưa xác định. |
| `sample_id`, `source_item_id` | `sample_id` là mã nhóm đặt để nối manifest với các bảng minh chứng. `source_item_id` là mã mẫu tại nguồn. |
| `role` | `train` = huấn luyện, `dev` = phát triển, `pool` = kho ứng viên hoặc nguồn đang phân tích, `test` = kiểm tra độc lập, `excluded` = loại khỏi thử nghiệm. Mẫu trong danh sách đã chọn phải thuộc `pool`. Tách các nhóm mẫu liên quan khi chúng thuộc những tập cần độc lập. |
| Quyền sử dụng | Ghi nguồn, URL, giấy phép hoặc điều khoản dùng, mục đích dùng, ngày và người kiểm quyền. `rights_status` dùng `allowed`, `review` hoặc `blocked`. `share_allowed` dùng `yes`, `no` hoặc `review`. Đưa mẫu chưa rõ quyền dùng vào `excluded`. Chỉ chia sẻ tư liệu gốc khi có quyền chia sẻ. |
| `seed`, `reference` | `seed` là số nguyên để có thể lặp lại lựa chọn ngẫu nhiên. Dùng `null` cho cách chạy tất định. `reference` ghi vị trí bằng chứng đã kiểm trong báo cáo hoặc tệp được phép chia sẻ. Các cờ trong CSV dùng `true` hoặc `false`. |

## Ví dụ điền mẫu

Các ID, số liệu và nguồn dưới đây là dữ liệu giả lập. Khi nộp, thay bằng dữ liệu của nhóm.

`submission.json`

```json
{
  "schema": "day16-codex-v1",
  "group_id": "NHOM-DEMO",
  "track": "A",
  "status": "completed",
  "protocol": {
    "pool": "kho-demo-v1",
    "evaluation_unit": "image",
    "baseline": {
      "name": "Lấy mẫu ngẫu nhiên",
      "seed": 16
    },
    "proposed": {
      "name": "Tìm ảnh tương tự",
      "seed": null
    },
    "split_rule": "Tách tập dev khỏi kho ứng viên theo cảnh.",
    "verification_rule": "Đối chiếu nhãn gốc và dự đoán sau khi khóa danh sách. Ngưỡng tin cậy 0,30 và IoU 0,50.",
    "k": 2,
    "target_failure": "Ảnh có ít nhất một người cao dưới 32 px mà detector bỏ sót."
  }
}
```

`data_manifest.csv` minh họa một dòng. Thêm một dòng cho mỗi mẫu dùng trong các bảng minh chứng.

```csv
sample_id,source_name,source_url,source_version,source_item_id,access_date,license_ref,rights_status,approved_use,rights_checked_on,rights_checked_by,share_allowed,transformations,checksum,role,group_id
img-01,DuLieuDemo,https://example.org/day16-demo,v1,goc-01,2026-11-29,Giay-phep-demo,allowed,lab,2026-11-29,Nguoi-kiem-demo,no,none,,pool,scene-01
```

`evidence/selected.csv`

```csv
method,rank,sample_id,verified,reference
baseline,1,img-02,false,README.md
baseline,2,img-03,false,README.md
proposed,1,img-01,true,README.md
proposed,2,img-02,false,README.md
```

Kết quả ví dụ: đối chứng 0/2, cách của nhóm 1/2, chênh lệch **+50 điểm phần trăm**.

## Khung báo cáo nộp bài — Nhóm 089

### Vấn đề và nghiên cứu

- **Phạm vi & Định nghĩa lỗi mục tiêu (`target_failure`)**: Nghiên cứu bài toán tìm kiếm chủ động (*targeted failure mining*) nhằm phát hiện thêm các ảnh chứa **người nhỏ bị mô hình phát hiện bỏ sót** trong một kho ảnh chưa gán nhãn. Cụ thể, trên mô hình mục tiêu `YOLOv8n` (`ultralytics==8.3.50`, `imgsz=640`, `conf>=0.30`, `IoU>=0.50`), một ảnh được xác minh có lỗi mục tiêu (`verified=true`) khi có **ít nhất 1** đối tượng `person` (`iscrowd=0`) có chiều cao khung bao `h < 32 px` (theo chuẩn đối tượng nhỏ của COCO) mà không có bất kỳ dự đoán `person` nào của `YOLOv8n` đạt `IoU >= 0.50`.
- **Giả thuyết**: Trong các ảnh góc rộng, đông người hoặc chụp từ xa, thao tác thu nhỏ toàn ảnh về `640×640` làm đối tượng người nhỏ mất chi tiết đặc trưng, dẫn đến bị bỏ sót. Nếu kết hợp **(1) tín hiệu bất đồng đa tỷ lệ / cắt mảnh không cần nhãn** và **(2) độ tương đồng ngữ cảnh thị giác với tập mẫu lỗi đã biết trên `dev`**, ta có thể ưu tiên chọn ra các ảnh chứa người nhỏ bị bỏ sót với tỷ lệ trúng cao hơn vượt trội so với lấy mẫu ngẫu nhiên.
- **Tài liệu kỹ thuật đã đọc**:
  1. Akyon, F. C., Altinuc, S. O., & Temizel, A. (2022). *Slicing Aided Hyper Inference and Fine-tuning for Small Object Detection (SAHI)*. IEEE International Conference on Image Processing (ICIP 2022). — Cơ sở cho tín hiệu **SAHI 2×2 Sliced Disagreement**: cắt ảnh thành 4 mảnh chồng lấp 20% để phóng đại tương đối đối tượng nhỏ, sau đó đo các box `person` nhỏ mới xuất hiện mà suy luận toàn ảnh 640px bỏ sót.
  2. Radford, A. et al. (2021). *Learning Transferable Visual Models From Natural Language Supervision (CLIP)*. ICML 2021. — Cơ sở cho tín hiệu **CLIP Failure Similarity**: biểu diễn bối cảnh ảnh bằng `ViT-B-32` và tính độ tương đồng cosine top-10 lân cận gần nhất tới tập ảnh lỗi $D_{\text{fail}}$ trên tập `dev`.
- **Lý do chọn phương pháp lai (`SAHI-Disagreement + CLIP Similarity`)**: Cả hai tín hiệu đều **không sử dụng nhãn gốc của `pool`**, chạy tất định (`seed=null`), bổ trợ lẫn nhau (SAHI bắt chính xác tín hiệu hình học cục bộ của người nhỏ; CLIP ưu tiên các bối cảnh đám đông/ngoài trời thường ẩn chứa người nhỏ ngay cả khi SAHI chỉ phát hiện yếu).

### Dữ liệu và quyền sử dụng

- **Nguồn dữ liệu**: Bộ dữ liệu công khai **COCO 2017 Validation (`val2017`)** (Lin et al., ECCV 2014, URL: `https://cocodataset.org/#download`), gồm 5.000 ảnh có sẵn nhãn `person` và metadata giấy phép Creative Commons riêng cho từng ảnh.
- **Cách chia tập & chống rò rỉ**:
  - Tổng mẫu đưa vào thử nghiệm: **2.500 ảnh** lọc từ `val2017`, chia độc lập bằng `seed=42` thành tập phát triển `dev` (**500 ảnh**) và kho ứng viên `pool` (**2.000 ảnh**).
  - Mỗi ảnh gắn mã cảnh/ảnh riêng `group_id = coco-scene-<image_id>`, đảm bảo tuyệt đối `dev ∩ pool = ∅` (kiểm tra tự động qua `scripts/validate_submission.py`).
  - Trong toàn bộ quá trình trích xuất đặc trưng, tinh chỉnh trọng số $(w_{\text{SAHI}}, w_{\text{CLIP}})$ và xếp hạng top-`25`, **nhãn gốc của `pool` được ẩn hoàn toàn**; chỉ mở nhãn sau khi đã khóa danh sách `evidence/selected.csv`.
- **Quyền sử dụng & Minh họa**:
  - **Nhãn COCO**: Giấy phép `CC-BY 4.0`.
  - **Ảnh nguồn**: Thuộc các giấy phép Flickr Creative Commons ghi chi tiết theo từng dòng trong [data_manifest.csv](data_manifest.csv) (do thành viên **Lê Vân Phi** rà soát, kèm SHA-256 `checksum` và URL nguồn).
  - **Chính sách chia sẻ tư liệu minh họa**: Nhóm áp dụng chuẩn chặt — chỉ gắn `share_allowed=yes` cho ảnh mang giấy phép **CC-BY 2.0** (ID 4) và **CC-BY-SA 2.0** (ID 5); toàn bộ 4 ảnh minh họa trong `figures/` đều chỉ chọn từ nhóm `share_allowed=yes`.
  - **Mô hình**: `YOLOv8n` (Ultralytics, AGPL-3.0, sử dụng cho mục đích nghiên cứu/học tập) và `OpenCLIP ViT-B-32` (`laion2b_s34b_b79k`, MIT License).
- **Giới hạn dữ liệu**: Nhãn COCO đôi khi gom các đám đông dày đặc vào vùng `iscrowd=1` (đã loại khỏi tiêu chí đếm box đơn lẻ) hoặc bỏ sót người quá mờ ở hậu cảnh xa; điều này có thể tạo ra một số ca `verified=false` dù mắt người vẫn thấy bóng người mờ.

### Cài đặt và chạy lại

- **Môi trường & Phiên bản thư viện**: Cố định trong [requirements.txt](requirements.txt) (`ultralytics==8.3.50`, `open-clip-torch==2.29.0`, `pycocotools==2.0.8`, `torch>=2.1.0`, `pandas`, `matplotlib`, `Pillow`). Chạy trên Google Colab GPU.
- **Thứ tự chạy lại (Notebook đầy đủ)**:
  1. Mở [notebooks/day16_trackA_pipeline.ipynb](notebooks/day16_trackA_pipeline.ipynb) trên Google Colab (Runtime → GPU).
  2. Chạy lần lượt từ **Cell 1 đến Cell 14** (tải COCO `val2017` → chia `dev`/`pool` với `seed=42` → chạy `YOLOv8n` → chạy `baseline` với `seed=16` → chạy `proposed` tất định → khóa & xác minh → xuất `submission.json`, `data_manifest.csv`, `evidence/selected.csv`, `figures/`).
  3. Chạy bước kiểm duyệt tự động bằng lệnh:
     ```bash
     python A/scripts/validate_submission.py --submission-dir A
     ```
- **Bước chạy lại nhanh khi Demo (< 2 phút)**: Chạy lại Cell 11 (đối chiếu nhãn trên danh sách đã khóa), Cell 13 (vẽ khung GT vs YOLOv8n vs SAHI cho 1 ảnh mẫu) và chạy `python A/scripts/validate_submission.py --submission-dir A`.

### Đối chứng và kết quả

- **Điều kiện so sánh**: Cả hai phương pháp cùng chọn `K = 25` ảnh từ cùng kho `pool` (`coco-val2017-pool-2000-v1`, đơn vị đếm: `image`).
- **Tỷ lệ lỗi nền của toàn kho `pool`**: `271/2000 (13.6%)`.
- **Bảng kết quả chính & Ablation Study** *(bằng chứng chi tiết tại [evidence/selected.csv](evidence/selected.csv) và [data_manifest.csv](data_manifest.csv))*:

| Phương pháp | Số ảnh trúng / K | Tỷ lệ (%) | Chênh lệch so với đối chứng |
| :--- | :---: | :---: | :---: |
| **Baseline** (Lấy mẫu ngẫu nhiên, `seed=16`) | `6/25` | `24.0%` | — |
| *Ablation*: CLIP-only (kNN từ `dev`) | `12/25` | `48.0%` | `+24.0 điểm phần trăm` |
| *Ablation*: SAHI-only (2×2 slicing) | `16/25` | `64.0%` | `+40.0 điểm phần trăm` |
| **Proposed** (Hybrid `0.85 SAHI + 0.15 CLIP`, `seed=null`) | **`16/25`** | **`64.0%`** | **`+40.0 điểm phần trăm`** |

> **Nhận xét nhanh**: `CLIP-only` đã tăng gấp đôi tỷ lệ trúng so với đối chứng ngẫu nhiên (`12/25` so với `6/25`, `+24.0 pp`), trong khi `SAHI 2×2` tạo bước nhảy chính lên `16/25 (64.0%)` và `CLIP` đóng vai trò phân giải ngữ cảnh phụ trợ trong tổ hợp `0.85/0.15` được tinh chỉnh trên `dev`.

![Biểu đồ so sánh Baseline, Ablation và Proposed](figures/ablation_comparison.png)

#### Minh họa trực quan (đều là ảnh `share_allowed=yes`)

1. **Ca đúng #1 (`proposed`, hạng `#3`, `coco-000000364884`, `verified=true`)**: Cảnh sân trượt tuyết halfpipe góc rộng có đông khán giả hai bên hàng rào. `YOLOv8n` gốc chỉ bắt được 3 người (khung xanh dương) và bỏ sót tới **11** người nhỏ trong ground-truth (khung xanh lá); `SAHI 2×2` phát hiện thêm 12 box nhỏ (khung cam nét đứt), bao gồm khán giả ở xa và vận động viên giữa đường trượt (`license: CC-BY-SA 2.0`).
   ![Case 1 Proposed TP](figures/case_1_proposed_tp.png)
2. **Ca đúng #2 (`proposed`, hạng `#13`, `coco-000000163117`, `verified=true`)**: Cảnh đám đông thả diều ngoài trời. `YOLOv8n` gốc bắt được 6 người gần và bỏ sót **1** người nhỏ phía sau bên trái (khung xanh lá). Đáng chú ý khi kiểm mắt: `SAHI 2×2` sinh 8 box cam, trong đó vài con diều trên trời bị nhận nhầm thành người nhỏ (tín hiệu nhiễu), nhưng ảnh vẫn chứa người nhỏ bị bỏ sót thật trong đám đông (`license: CC-BY 2.0`).
   ![Case 2 Proposed TP](figures/case_2_proposed_tp.png)
3. **Ca sai (`proposed`, hạng `#7`, `coco-000000301135`, `verified=false`)**: Cảnh phố/công viên có nhiều người ngồi tiền cảnh (`YOLOv8n` gốc bắt được 9 người) và người đi bộ phía bên kia đường. `SAHI 2×2` sinh 8 box cam mới nhưng ground-truth COCO ghi nhận **0** người nhỏ (`h < 32 px`) bị bỏ sót (`license: CC-BY 2.0`).
   ![Case 3 Proposed FP](figures/case_3_proposed_fp.png)
4. **Ca đối chứng (`baseline`, hạng `#5`, `coco-000000249025`, `verified=false`)**: Ảnh chụp cận bình hoa hồng (0 người, 0 dự đoán), minh họa nhược điểm lãng phí ngân sách kiểm định khi chọn ngẫu nhiên (`license: CC-BY-SA 2.0`).
   ![Case 4 Baseline](figures/case_4_baseline.png)

### Phân tích lỗi và bước tiếp theo

- **Phân tích ca sai tiêu biểu (`figures/case_3_proposed_fp.png` · `coco-000000301135`)**:
  - *Hiện tượng*: Phương pháp `proposed` xếp hạng cao ảnh này (`#7`) vì `SAHI 2×2` sinh ra 8 dự đoán `person` nhỏ mới (khung cam nét đứt), nhưng khi mở nhãn gốc COCO thì `verified=false` (0 người nhỏ `h < 32 px` bị bỏ sót).
  - *Nguyên nhân gốc rễ*:
    1. **Cắt mảnh qua biên tile & ranh giới ngưỡng 32 px (tile-boundary fragmentation)**: Khi cắt lưới 2×2, rìa mảnh cắt ngang người đã được `YOLOv8n` gốc phát hiện (như người áo nâu đứng sát mép trái hoặc người đi bộ bên kia đường), tạo ra box con ngắn hơn `36 px` nhưng có `IoU < 0.50` với box toàn thân nên bị tính nhầm là "phát hiện mới".
    2. **Thiếu nhãn đơn lẻ ở hậu cảnh xa trong COCO**: Một số người đi bộ rất nhỏ ở vỉa hè bên kia đường (sau xe hơi, trước cửa hàng) được SAHI khoanh trúng bằng mắt thường nhưng không có box đơn lẻ `iscrowd=0` cao `< 32 px` trong ground-truth COCO, khiến đối chiếu tự động trả về `verified=false`.
  - *Lỗi phụ quan sát được trên `figures/case_2_proposed_tp.png` (`coco-000000163117`)*: **Nhận nhầm vật thể giống dáng người ở nền trời** — những con diều màu nổi trên nền trời trắng đen bị SAHI dự đoán nhầm thành `person`.
- **Giới hạn phương pháp**:
  - Suy luận cắt mảnh 2×2 làm tăng chi phí tính toán gấp ~4 lần so với chạy `YOLOv8n` một lượt.
  - Trọng số kết hợp SAHI và CLIP được tinh chỉnh trên `dev` theo phân bố COCO; khi chuyển sang miền ảnh khác (vd: camera giao thông ban đêm hoặc ảnh flycam), cần hiệu chuẩn lại trên tập `dev` mới.
- **Bước tiếp theo**:
  - Lọc bỏ các box SAHI nằm lọt trong dự đoán gốc bằng chỉ số **IoS (Intersection over Smaller box)** thay vì chỉ dùng IoU để loại bỏ lỗi cắt mảnh qua biên tile, và đặt `small_h_margin` sát `32 px`.
  - Thêm bộ lọc hậu kiểm crop-level bằng VLM/CLIP (kiểm tra nhanh từng vùng cắt nghi ngờ có thật sự là người hay diều/tượng/biển quảng cáo) để giảm False Positive của SAHI.
  - Huấn luyện tinh chỉnh (fine-tune) `YOLOv8n` với dữ liệu vừa khai thác được và đánh giá mức tăng `AP_small` trên tập `test` độc lập.

### Demo và đóng góp

| Thành viên (MSSV · GitHub) | Đóng góp chính | Bước Demo trực tiếp | Giải thích ca sai / Câu hỏi phụ trách |
| :--- | :--- | :--- | :--- |
| **Nguyễn Minh Hiếu**<br>`2A202603089` · `@FrostBite1707` | Tech Lead: chốt `protocol` (`submission.json`), tách tập `dev`/`pool` không rò rỉ, viết hàm xác minh IoU & script `validate_submission.py`. | Chạy `validate_submission.py` và Cell xác minh sau khóa danh sách. | Giải thích cơ chế chống rò rỉ nhãn (`dev ∩ pool = ∅`) và ngưỡng IoU/chiều cao `< 32 px`. |
| **Lê Vân Phi**<br>`2A202603185` · `@LVanPhi` | Data Governance: kiểm tra giấy phép Flickr CC từng ảnh, sinh `data_manifest.csv` (16 cột, SHA-256) và viết mục *Dữ liệu & quyền sử dụng*. | Mở `data_manifest.csv` và kiểm chứng lọc ảnh `share_allowed=yes`. | Giải thích lý do chỉ cho phép chia sẻ ảnh CC-BY / CC-BY-SA trong báo cáo. |
| **Lê Đức Tường**<br>`2A202603066` · `@ductuong05it` | Detector & Baseline: cài đặt `requirements.txt`, chạy `YOLOv8n` trên `dev`/`pool`, triển khai `baseline` (`seed=16`), viết mục *Cài đặt & chạy lại*. | Chạy lại suy luận `YOLOv8n` và tái lập danh sách `baseline` với `seed=16`. | Giải thích vì sao `YOLOv8n` 640px bỏ sót người nhỏ khi resize toàn ảnh. |
| **Nguyễn Trọng Bình**<br>`2A202603099` · `@NguyenTrongBinh2004` | Proposed Method: đọc tài liệu SAHI & CLIP, cài đặt Hybrid Mining, tinh chỉnh trọng số trên `dev`, chạy Ablation Study. | Chạy chấm điểm SAHI 2×2 + CLIP cho 1 ảnh từ `pool` và in bảng Ablation. | Giải thích đóng góp riêng của CLIP và SAHI trong bảng Ablation Study. |
| **Nguyễn Hoàng Diệu**<br>`2A202603174` · `@nhdieu1301` | Error Analysis & Report Lead: tổng hợp `evidence/selected.csv`, vẽ 4 ảnh minh họa + biểu đồ, phân tích ca sai, biên tập `README.md`. | Trình bày bảng kết quả và mở ảnh `figures/case_3_proposed_fp.png`. | Trực tiếp giải thích ca sai `verified=false` và đề xuất hướng lọc hậu kiểm tiếp theo. |

- **Thử thách bổ sung**: Đã thực hiện **Ablation Study** (so sánh `Baseline Random` vs `CLIP-only` vs `SAHI-only` vs `Hybrid Proposed`) ngay trong [notebooks/day16_trackA_pipeline.ipynb](notebooks/day16_trackA_pipeline.ipynb) và biểu đồ `figures/ablation_comparison.png`.
