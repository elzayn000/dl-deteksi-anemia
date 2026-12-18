# Experiment notebooks

This directory contains the saved Jupyter notebooks used to audit the dataset, generate cryptographic manifests, and run all experiments for the anemia-detection re-evaluation study. They are numbered **16–27** to preserve the chronological research and revision workflow.

## Notebook index

| Notebook | Purpose | Main outputs / connection |
|---|---|---|
| `16_Dataset_Cleaning_v3.ipynb` | Backs up the Drive dataset, audits label typos (`Non-Anrmic-FN-` and `Anmeic-fn-`), applies corrected renaming, and runs MD5 deduplication checks. | Cleaning JSON summaries, typo audit, and rename-list artifacts; see `../results/audit/` and `../results/csv/large/`. |
| `17_Pooling_Konsisten.ipynb` | Compares single-site and pooled LightGBM experiments across Palm, Nail, and Conjunctiva under `80:20`, `80:10:10`, and `70:10:20` splits. | `hasil_eksperimen_konsisten.csv`; manuscript pooling results. |
| `18_Robustness_Konsisten.ipynb` | Evaluates robustness to Gaussian noise, low light (50%), Gaussian blur, and 10° rotation. | `hasil_robustness_konsisten.csv`; robustness table export. |
| `19_Replikasi_Protokol_Paper.ipynb` | Initial replication comparing Protocols A, B, and C across five algorithms (four from [12] + LightGBM) on clean Palm data (`seed=42`). | `replikasi_protokol_paper.csv`; initial protocol comparison. |
| `20_Baseline_Palm_Data_Bersih.ipynb` | Re-evaluates 12 classical machine-learning baselines on clean Palm data under Protocol B (`70:10:20` and `80:10:10`). | `baseline_palm_data_bersih.csv`; Supplementary Table S1. |
| `21_Baseline_CNN_Palm_Data_Bersih.ipynb` | Trains the reference AlexNet and MobileNetV2 baselines on clean Palm data. | `baseline_cnn_palm_data_bersih.csv`, `riwayat_pelatihan_cnn.csv`, and CNN training curve; see S2–S3. |
| `22_Varian_CNN_Modifikasi_Penulis.ipynb` | Evaluates author-modified CNN configurations (`AlexNet-A`, `AlexNet-B`, MobileNetV2 early stopping). | `varian_cnn_palm_data_bersih.csv`, `riwayat_varian_cnn.csv`, and variant training curve; see S2–S3. |
| `23_Ablasi_Segmentasi_Normalisasi.ipynb` | Tests ROI segmentation (Otsu, K-Means) and color normalization (WB, CLAHE) across repeated 5×5 CV. | Ablation summaries/comparisons and extracted feature table `fitur_ablasi.csv.gz`. |
| `24_Fairness_Kecerahan_Citra.ipynb` | Evaluates out-of-fold performance across ITA and within-site `L*` image-brightness proxy groups with bootstrap CIs and permutation tests. | `fairness_*.csv`; brightness-group and signed-contrast tables. |
| `25_Kontras_Ablasi_Tambahan.ipynb` | Computes additional paired ablation contrasts and empty-mask sensitivity analyses. | `ablasi_kontras_tambahan.csv` and `ablasi_mask_kosong.csv`. |
| `26_Replikasi_Protokol_Extended.ipynb` | **Extended leakage-isolation study (JET revision):** runs Protocols A, **A-grouped**, B, and C across all classical models + capacity probes (`1-NN`, unconstrained Decision Tree) for both `seed=42` and **30 repeated splits** directly from `fitur_ablasi.csv.gz` (no raw images required). | `extended_protocol_seed42.csv`, `extended_protocol_30splits.csv`; revised manuscript Table 4 and Figure 3. |
| `27_Data_Manifest_dan_Exclusions.ipynb` | **Cryptographic verification manifest generator (JET revision):** computes per-image MD5 and SHA-256 hashes and exact NB 17 split assignments for all 1,563 experimental images, plus the 4-image rotated-variant exclusion log. | `../results/audit/data_manifest.csv` and `../results/audit/data_exclusions.csv`. |

## Recommended execution order

1. **Quick tabular leakage verification (runs locally or in Colab without raw images):** Run `26_Replikasi_Protokol_Extended.ipynb` directly from the cloned repository. It automatically locates `../results/csv/large/fitur_ablasi.csv.gz` and reproduces `extended_protocol_seed42.csv` and `extended_protocol_30splits.csv`.
2. **Full image-level pipeline (requires local dataset copy):** Arrange datasets per `../dataset-info/DATASET_GUIDE.md`, run `16_Dataset_Cleaning_v3.ipynb` sequentially, then run `17`–`24` and `27_Data_Manifest_dan_Exclusions.ipynb`.
3. **Additional ablation contrasts:** Run `25_Kontras_Ablasi_Tambahan.ipynb` after `23` (or directly from `../results/csv/large/fitur_ablasi.csv.gz`).

## Environment and paths

- Notebooks 16–25 and 27 use Google Colab / Google Drive paths (`/content/drive/MyDrive/Dataset_Multisite` and `hasil_revisi_v2`); Notebook 26 uses automatic relative repository paths.
- Notebook 21 recommends a Colab GPU runtime; all other notebooks run cleanly on CPU.
- Recorded package versions are listed in [`../requirements.txt`](../requirements.txt).

## Reproducibility & privacy notes

All experiments fix `SEED = 42` (plus seeds `0–29` in Notebook 26) and sort filenames deterministically prior to splitting. Raw pediatric images are never embedded in notebook outputs or redistributed in this repository.
