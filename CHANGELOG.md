# Changelog

## 1.2.0 — 2026-12-18

This version aligns the repository with the revised manuscript submitted to *Jurnal Elektronika dan Telekomunikasi (JET)* addressing all comments from Reviewers 1–3.

- Updates the manuscript title to *Re-Evaluating Machine Learning-Based Anemia Detection from Palm, Nail, and Conjunctiva Images: Data Leakage, Dataset Auditing, and Multi-Site Generalization* and bumps repository version to `1.2.0`.
- Adds `notebooks/26_Replikasi_Protokol_Extended.ipynb`, `results/csv/extended_protocol_seed42.csv`, and `results/csv/extended_protocol_30splits.csv`, introducing group-aware **Protocol A-grouped**, 30 repeated stratified splits, all classical model families, and explicit capacity probes (`1-NN` and unconstrained Decision Tree) to isolate pure augmentation-induced leakage from test-set construction.
- Adds `notebooks/27_Data_Manifest_dan_Exclusions.ipynb`, `results/audit/data_manifest.csv` (per-image MD5 and SHA-256 cryptographic hashes and exact `80:20`, `80:10:10`, and `70:10:20` split assignments for all 1,563 experimental images), and `results/audit/data_exclusions.csv` (documenting the four excluded rotated/re-encoded Nail variant duplicates).
- Replaces legacy grayscale/redundant manuscript figures in `results/figures/manuscript/` with full-color RGB workflow (`Figure_1.png`), RGB anatomical samples (`Figure_2.png`), 30-split leakage-inflation vs. model-capacity chart (`Figure_3.png`), and updated full-color three-site web prototype (`Figure_9.png`).
- Documents the post-download withdrawal of Mendeley Data Version 1 records for Palm and Nail across `README.md`, `dataset-info/DATASET_GUIDE.md`, and `results/audit/README.md`, and synchronizes all folder-level READMEs (`notebooks/`, `results/`, `results/audit/`, `results/csv/`, `results/figures/`).

## 1.1.1 — 2026-11-19

This is a metadata and archival update following the activation of the Zenodo integration. It does not introduce new experiments, performance results, or changes to the reported research findings.

- Updates the repository version to `1.1.1`.
- Updates `CITATION.cff` with version `1.1.1` and release date `2026-11-19`.
- Prepares a new versioned repository snapshot for archival and DOI registration through Zenodo.
- Retains the research notebooks, experimental results, manuscript figures, and supplementary materials from version `1.1.0`.

## 1.1.0 — 2026-11-15

This version aligns the repository with the final research package and the latest Sinta 1 manuscript draft.

- Records the final experimental dataset of 1,563 images (901 anemic and 662 non-anemic) across Palm, Nail, and Conjunctiva.
- Updates the experiment notebooks (16–25), manuscript-aligned result tables (I–XI), and supplementary tables (S1–S3).
- Clarifies the difference between the 1,567-image cleaned Drive dataset and the 1,563-image final experiment set after partition-integrity exclusions.
- Improves documentation for reproducibility, audit history, ablation inputs, and image-brightness group interpretation.
- Adds all nine current manuscript figures (`Figure_1.png`–`Figure_9.png`) under `results/figures/manuscript/`, replacing the six legacy JPEG assets from the previous draft.

## 1.0.0 — 2026-11-09

Initial versioned repository snapshot containing the research notebooks, experiment outputs, cleaning records, figures, and supplementary tables.
