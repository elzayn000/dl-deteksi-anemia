# Dataset guide

## Source records

| Site | Mendeley Data DOI | Status (as of Dec. 2026) | Local folder |
|---|---|---|---|
| Palm | [10.17632/ccr8cm22vz.1](https://doi.org/10.17632/ccr8cm22vz.1) | Downloaded Oct. 2026; v1 subsequently withdrawn by depositors | `Dataset_Multisite/Palm/` |
| Nail | [10.17632/2xx4j3kjg2.1](https://doi.org/10.17632/2xx4j3kjg2.1) | Downloaded Oct. 2026; v1 subsequently withdrawn by depositors | `Dataset_Multisite/Nail/` |
| Conjunctiva | [10.17632/nt7r8hv2pz.1](https://doi.org/10.17632/nt7r8hv2pz.1) | Downloaded Oct. 2026 (CC BY 4.0) | `Dataset_Multisite/Conjunctiva/` |

Check each current dataset record and its license statement before reuse or redistribution. Because Version 1 of the Palm and Nail records is no longer directly downloadable, per-file cryptographic hashes (MD5 and SHA-256) and split assignments for all 1,563 experimental images are archived in `../results/audit/data_manifest.csv` (and the 4 excluded Nail variants in `../results/audit/data_exclusions.csv`) so any existing copy of the source datasets can be verified independently.

## Expected local layout

```text
Dataset_Multisite/
├── Palm/
│   ├── Anemic-...
│   └── Non-Anemic-...
├── Nail/
│   ├── Anemic-...
│   └── Non-Anemic-...
└── Conjunctiva/
    ├── Anemic-...
    └── Non-Anemic-...
```

The notebooks infer labels from the `Anemic` and `Non-Anemic` filename prefixes and sort filenames before processing. The Nail filename audit corrected **1,625 misspelled files** across two typo patterns—`Non-Anrmic-FN-` (202 non-anemic originals and copies) and `Anmeic-fn-` (38 anemic originals and copies)—shifting Nail anemic prevalence from 93.9% to 58.3% (58.1% after removing four rotated variants). Do not manually rename files without documenting the change and rerunning the leakage checks.

## Final experimental set

| Site | Anemic | Non-anemic | Total |
|---|---:|---:|---:|
| Palm | 302 | 218 | 520 |
| Nail | 307 | 221 | 528 |
| Conjunctiva | 292 | 223 | 515 |
| **Pooled** | **901** | **662** | **1,563** |

The manuscript also records an intermediate post-cleaning collection of 1,567 images (904 anemic, 663 non-anemic), before four rotated/re-encoded Nail variant duplicates (`../results/audit/data_exclusions.csv`) were excluded during the final partition-integrity audit. The 1,563-image set above is used for all reported experiment tables.

## Data handling

Raw pediatric images are not stored in this repository. Do not upload withdrawn third-party images, subject identifiers, or private/identifiable data.
