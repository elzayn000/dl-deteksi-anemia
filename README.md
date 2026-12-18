# Re-Evaluating Machine Learning-Based Anemia Detection from Palm, Nail, and Conjunctiva Images: Data Leakage, Dataset Auditing, and Multi-Site Generalization

**Repository version:** `1.2.0` (see [`VERSION`](VERSION) and [`CHANGELOG.md`](CHANGELOG.md)).

Research code, cryptographic verification manifests, experiment outputs, manuscript figures, and supplementary tables for **Re-Evaluating Machine Learning-Based Anemia Detection from Palm, Nail, and Conjunctiva Images: Data Leakage, Dataset Auditing, and Multi-Site Generalization**.

## Final experiment set

The final reported experiment set contains **1,563 images (901 anemic and 662 non-anemic)** across three anatomical sites:

| Site | Anemic | Non-anemic | Total |
|---|---:|---:|---:|
| Palm | 302 | 218 | 520 |
| Nail | 307 | 221 | 528 |
| Conjunctiva | 292 | 223 | 515 |
| **Pooled** | **901** | **662** | **1,563** |

The dataset-cleaning audit (`results/audit/laporan_pembersihan_drive.json`) records an intermediate Drive set of 1,567 images (904 anemic and 663 non-anemic). Four rotated/re-encoded Nail variant duplicates were excluded during the final partition-integrity audit (logged with MD5 hashes in `results/audit/data_exclusions.csv`), yielding the 1,563-image experimental set documented in `results/audit/data_manifest.csv`.

## Repository structure

| Path | Contents |
|---|---|
| `dataset-info/` | Dataset source records, withdrawal status, expected local folder layout, and sample counts |
| `notebooks/` | Executable experiment notebooks **16–27** (including NB 26 extended leakage isolation and NB 27 cryptographic manifest generator) |
| `results/audit/` | Dataset-cleaning JSON reports, per-image MD5/SHA-256 manifest (`data_manifest.csv`), and variant exclusion log (`data_exclusions.csv`) |
| `results/csv/` | Experiment-level CSV outputs, extended protocol replication CSVs (`extended_protocol_seed42.csv`, `extended_protocol_30splits.csv`), and manuscript-aligned table exports |
| `results/csv/large/` | Compressed detailed CSV artifacts, including extracted color features for all 1,563 images (`fitur_ablasi.csv.gz`) and full typo logs |
| `results/figures/confusion_matrix/` | Seven confusion-matrix figures in SVG format |
| `results/figures/training-curves/` | Two CNN training-history figures in SVG format |
| `results/figures/manuscript/` | Nine current revised manuscript figures (`Figure_1.png`–`Figure_9.png`), including full-color RGB images and 30-split leakage-inflation chart |
| `supplementary/` | Supplementary Tables S1–S3 in CSV format |

Folder-level guides are provided throughout the repository: [`notebooks/README.md`](notebooks/README.md), [`results/README.md`](results/README.md), [`results/audit/README.md`](results/audit/README.md), [`results/csv/README.md`](results/csv/README.md), [`results/figures/README.md`](results/figures/README.md), and [`supplementary/README.md`](supplementary/README.md).

## Dataset access & verifiability

Raw pediatric images are **not redistributed** in this repository. The three source datasets were originally obtained from Mendeley Data under CC BY 4.0 licenses in **October 2026**:

- Palm: [10.17632/ccr8cm22vz.1](https://doi.org/10.17632/ccr8cm22vz.1) *(Version 1 subsequently withdrawn by depositors)*
- Nail: [10.17632/2xx4j3kjg2.1](https://doi.org/10.17632/2xx4j3kjg2.1) *(Version 1 subsequently withdrawn by depositors)*
- Conjunctiva: [10.17632/nt7r8hv2pz.1](https://doi.org/10.17632/nt7r8hv2pz.1)

Because Version 1 of the Palm and Nail archives is no longer directly downloadable from Mendeley Data, independent verification is supported through:
1. **`results/audit/data_manifest.csv`** — per-image MD5 and SHA-256 hashes, byte sizes, and exact `80:20`, `80:10:10`, and `70:10:20` split assignments for all 1,563 experimental images.
2. **`results/audit/data_exclusions.csv`** — MD5 hashes and rotation/structural verification for the four excluded Nail variant duplicates.
3. **`results/csv/large/fitur_ablasi.csv.gz`** — complete extracted color-feature table (`a*`, `b*`, `G`) for all 1,563 images, allowing **Notebook 26** (extended protocol isolation across Protocols A, A-grouped, B, and C) and **Notebook 25** (ablation contrasts) to be executed directly without raw images.

See [`dataset-info/DATASET_GUIDE.md`](dataset-info/DATASET_GUIDE.md) for the expected local folder layout (`Dataset_Multisite/{Palm,Nail,Conjunctiva}/`). Do not commit raw pediatric images, subject identifiers, or restricted data.

## Reproducing the experiments

Notebooks 16–25 and 27 were prepared for Google Colab with Google Drive (`/content/drive/MyDrive/Dataset_Multisite`), whereas **Notebook 26** runs out of the box locally or in Colab directly from `results/csv/large/fitur_ablasi.csv.gz` without raw images. Package versions are listed in [`requirements.txt`](requirements.txt).

Recommended order:

1. **Quick tabular leakage verification (no raw images required):** Run `notebooks/26_Replikasi_Protokol_Extended.ipynb` directly from this repository to reproduce Protocols A, A-grouped, B, and C across all classical models, capacity probes, and 30 repeated splits (`extended_protocol_seed42.csv`, `extended_protocol_30splits.csv`).
2. **Full image-level pipeline (requires local dataset copy):** Review and run `notebooks/16_Dataset_Cleaning_v3.ipynb` sequentially, followed by `notebooks/17`–`24` and `notebooks/27_Data_Manifest_dan_Exclusions.ipynb`.
3. **Ablation contrasts:** Run `notebooks/25_Kontras_Ablasi_Tambahan.ipynb` using `results/csv/large/fitur_ablasi.csv.gz`.

Notebook 21 (CNN training) recommends a GPU runtime; all other notebooks run cleanly on CPU. See [`notebooks/README.md`](notebooks/README.md) for full details.

## Results and supplementary material

- **Extended protocol isolation (RQ1):** `extended_protocol_seed42.csv` and `extended_protocol_30splits.csv` in [`results/csv/`](results/csv/README.md) prove that `Protocol A-grouped == Protocol B` (0.00-point difference across all models and 30 splits), isolating pure augmentation-induced leakage.
- **Manuscript-aligned tables & detailed outputs:** Available in [`results/csv/`](results/csv/README.md).
- **Cryptographic audit & manifests:** `data_manifest.csv`, `data_exclusions.csv`, and cleaning JSON reports in [`results/audit/`](results/audit/README.md).
- **Manuscript figures:** Nine revised publication figures (`Figure_1.png`–`Figure_9.png`) in [`results/figures/manuscript/`](results/figures/README.md).
- **Supplementary tables:** S1 (full 14-algorithm baseline), S2 (CNN experiments), and S3 (CNN epoch-level history) in [`supplementary/`](supplementary/README.md).

## Interpretation and limitations

Our split-before-augmentation protocol eliminates **augmentation-induced leakage**, but because subject identifiers are absent in the source repositories, subject-level separation across partitions and anatomical sites could not be verified; reported accuracies therefore represent upper bounds of subject-independent performance. Brightness-based groups (ITA and within-site `L*` terciles) are image-derived proxies confounded with anatomical site and pallor itself and must not be interpreted as validated skin-pigmentation measurements.

## Citation

If you use the code, cryptographic manifests, or supplementary exports, please cite the associated manuscript and this repository. Citation metadata is provided in [`CITATION.cff`](CITATION.cff).

## License

Original code and documentation contributed by Daniel Halasson Hasibuan, Indra Saputra, and Rasya Halim are released under the [MIT License](LICENSE). Third-party datasets and externally sourced materials remain subject to their own licenses and terms.
