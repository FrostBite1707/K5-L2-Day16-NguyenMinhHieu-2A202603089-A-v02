# Tóm tắt kết quả chạy Colab (Dán vào A/README.md)

- **Tỷ lệ lỗi thật trên toàn kho pool (2000 ảnh):** 271/2000 (13.6%)
- **Baseline (Random, seed=16):** 6/25 (24.0%)
- **Proposed (Hybrid 0.85 SAHI + 0.15 CLIP):** 16/25 (64.0%)
- **Chênh lệch:** **+40.0 điểm phần trăm**

## Bảng Ablation Study
| Method                                  |   Hits |   K |   Rate (%) |   Delta vs Baseline (pp) |
|:----------------------------------------|-------:|----:|-----------:|-------------------------:|
| Baseline (Random, seed=16)              |      6 |  25 |         24 |                        0 |
| Ablation: CLIP-only                     |     12 |  25 |         48 |                       24 |
| Ablation: SAHI-only (2x2)               |     16 |  25 |         64 |                       40 |
| Proposed (Hybrid 0.85 SAHI + 0.15 CLIP) |     16 |  25 |         64 |                       40 |

## Các ảnh minh họa đã sinh (đều có share_allowed=yes)
- `proposed` hạng #3 (`coco-000000364884`, `verified=true`): `![coco-000000364884](figures/case_1_proposed_tp.png)`
- `proposed` hạng #13 (`coco-000000163117`, `verified=true`): `![coco-000000163117](figures/case_2_proposed_tp.png)`
- `proposed` hạng #7 (`coco-000000301135`, `verified=false`): `![coco-000000301135](figures/case_3_proposed_fp.png)`
- `baseline` hạng #5 (`coco-000000249025`, `verified=false`): `![coco-000000249025](figures/case_4_baseline.png)`
