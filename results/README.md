# Experiment results

This directory contains exported experiment outputs, cryptographic verification manifests, and revised manuscript figures supporting the JET submission.

## Directory map

| Path | Contents |
|---|---|
| `csv/` | Source experiment outputs, extended protocol isolation CSVs (`extended_protocol_seed42.csv`, `extended_protocol_30splits.csv`), and compact table exports |
| `csv/large/` | Compressed detailed CSV artifacts, including extracted color features for all 1,563 images (`fitur_ablasi.csv.gz`) |
| `audit/` | Dataset-cleaning JSON summaries, per-image MD5/SHA-256 manifest (`data_manifest.csv`), and variant exclusion log (`data_exclusions.csv`) |
| `figures/confusion_matrix/` | Seven confusion-matrix figures in SVG |
| `figures/training-curves/` | Two CNN training curves in SVG |
| `figures/manuscript/` | Nine current revised manuscript figures (`Figure_1.png`–`Figure_9.png`) |

## Where to start

- For per-image cryptographic hashes and split verification, use [`audit/README.md`](audit/README.md) (`data_manifest.csv`, `data_exclusions.csv`).
- For experiment CSVs and extended protocol results (Table 4 / Figure 3), use [`csv/README.md`](csv/README.md).
- For revised manuscript figures (`Figure_1.png`–`Figure_9.png`) and diagnostic SVGs, use [`figures/README.md`](figures/README.md).

## Dataset-count interpretation

The final reported experiment set contains **1,563 images (901 anemic, 662 non-anemic)**. The Drive cleaning audit JSON (`audit/laporan_pembersihan_drive.json`) records an earlier intermediate set of 1,567 images (904 anemic, 663 non-anemic), before four rotated/re-encoded Nail variant duplicates (`audit/data_exclusions.csv`) were excluded during the final partition-integrity audit.

## Data integrity

Do not edit exported CSV values manually. Regenerate outputs from the corresponding notebook in `../notebooks/` and document all changes in `../CHANGELOG.md`.
