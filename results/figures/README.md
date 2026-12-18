# Result figures

This directory contains experiment diagnostic plots (SVG) and the nine publication-ready figures (`Figure_1.png`–`Figure_9.png`) included in the revised JET manuscript (`v1.2.0`).

## Revised manuscript figures (`manuscript/`)

| File | Description in Revised Manuscript |
|---|---|
| `Figure_1.png` | Full-color experimental workflow showing dataset auditing, data-splitting/augmentation protocol branches (Protocols A, A-grouped, B, C), 14-algorithm Palm benchmarking, multi-site analyses, and web prototype |
| `Figure_2.png` | Full-color original RGB sample images of the anemic class from Palm, Nail, and Conjunctiva datasets |
| `Figure_3.png` | Pure augmentation-leakage accuracy inflation (`Δ = Protocol A − Protocol A-grouped`, mean ± SD across 30 repeated splits, 300 DPI) ordered by model capacity (from NB 26) |
| `Figure_4.png` | Paired 5×5 CV AUC differences for ROI segmentation and color normalization relative to Original reference |
| `Figure_5.png` | Out-of-fold AUC by ITA image-brightness proxy group (Original vs. Otsu) |
| `Figure_6.png` | AUC of pooled and Palm-only LightGBM models under test-time image degradations (`80:20` split) |
| `Figure_7.png` | Confusion matrices of AlexNet [12], MobileNetV2 with early stopping, and Pooled Otsu + `site_id` |
| `Figure_8.png` | Training histories (`70:10:20`) of AlexNet-A, AlexNet-B, and MobileNetV2 |
| `Figure_9.png` | Full-color screenshots of the updated client-side three-site web demonstration (Palm & Conjunctiva from held-out test set; Nail from training split) |

## Confusion matrices (`confusion_matrix/`)

| File | Notebook association |
|---|---|
| `cm_nb17_80_20.svg` | Notebook 17 — pooling experiment, `80:20` scheme |
| `cm_nb18_pooled_80_20.svg` | Notebook 18 — pooled robustness experiment, `80:20` scheme |
| `cm_nb19.svg` | Notebook 19 — initial 5-algorithm protocol replication |
| `cm_nb20_70_10_20.svg` | Notebook 20 — 12-algorithm classical baseline, `70:10:20` scheme |
| `cm_nb21.svg` | Notebook 21 — CNN baseline |
| `cm_nb23.svg` | Notebook 23 — segmentation/normalization ablation |
| `cm_nb24.svg` | Notebook 24 — brightness-group analysis |

## CNN training curves (`training-curves/`)

| File | Description |
|---|---|
| `kurva_pelatihan_cnn.svg` | Training history for reference CNN experiments |
| `kurva_varian_cnn.svg` | Training history for author-modified CNN variants |
