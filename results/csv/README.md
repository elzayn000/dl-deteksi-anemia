# CSV result files

This directory contains experiment-level CSV outputs, extended protocol-isolation outputs (JET revision), and compact manuscript table exports. Large compressed audit and feature artifacts are stored separately in [`large/README.md`](large/README.md).

## Extended protocol-isolation outputs (JET revision — Notebook 26)

| File | Description | Manuscript link |
|---|---|---|
| `extended_protocol_seed42.csv` | Single-split (`seed=42`, 70:10:20) accuracies across Protocols A, **A-grouped**, B, and C for all classical models (including Stacking Ensemble) and capacity probes (`1-NN`, unconstrained Decision Tree) | Revised Table 4 |
| `extended_protocol_30splits.csv` | Mean ± SD accuracies and pure leakage inflation `Δ(A − A-grouped)` across **30 repeated splits** (`seeds 0..29`) for 13 classical models + capacity probes | Revised Table 4 & Figure 3 |

## Manuscript-aligned compact exports (v1.1 archive)

| File | Description |
|---|---|
| `table_i_dataset_distribution.csv` | Dataset counts by image site and the final 1,563-image experiment set |
| `table_ii_selected_baselines.csv` | Selected baseline performance across `70:10:20` and `80:10:10` split schemes |
| `table_iii_protocol_replication.csv` | Initial 5-algorithm protocol replication (`seed=42`, NB 19) |
| `table_iv_single_site_pooling.csv` | Single-site versus pooled LightGBM comparisons |
| `table_v_ablation_reported.csv` | ROI-segmentation and color-normalization 5×5 CV ablation results |
| `table_vi_brightness_groups.csv` | Out-of-fold metrics by ITA image-brightness grouping |
| `table_vii_brightness_contrasts.csv` | Signed brightness-group contrasts (Dark minus Light) with bootstrap 95% CIs and permutation p-values |
| `table_viii_robustness_80_20.csv` | Robustness results under test-time degradations (`80:20` split) |
| `table_ix_confusion_matrices.csv` | Confusion-matrix counts and derived metrics for key models |
| `table_x_empty_mask_counts.csv` | Empty-mask counts by preprocessing treatment and image site |
| `table_xi_sensitivity_analysis.csv` | Empty-mask sensitivity contrasts |

## Experiment-level & audit outputs

| File pattern / file | Contents |
|---|---|
| `baseline_palm_data_bersih.csv` | Full classical-model baseline results on clean Palm data |
| `baseline_cnn_palm_data_bersih.csv` | Reference AlexNet and MobileNetV2 baseline results |
| `varian_cnn_palm_data_bersih.csv` | Author-modified CNN variant results |
| `hasil_eksperimen_konsisten.csv` | Single-site and pooled experiment outputs |
| `hasil_robustness_konsisten.csv` | Perturbation robustness outputs |
| `replikasi_protokol_paper.csv` | Initial 5-algorithm protocol replication output (NB 19) |
| `riwayat_pelatihan_cnn.csv`, `riwayat_varian_cnn.csv` | Epoch-level CNN training histories |
| `ablasi_*.csv` | Split-level, 5×5 CV, additional contrast, and empty-mask ablation outputs |
| `fairness_*.csv` | Brightness-group composition, out-of-fold metrics, and paired contrasts (merged ITA and within-site `L*` terciles) |
| `typo_breakdown_analysis.csv`, `typo_filenames_full_list.csv` | Verified breakdown and complete list of typo-corrected Nail filenames |
| `deployment_benchmark.csv` | Exported client-side prototype verification metrics (`n = 313`, `80:20` split) |

Files in this directory are numerical research outputs, not raw image datasets. For cryptographic file hashes see `../audit/`; for compressed feature matrices see `large/`.
