# The datasets

All five are real ASL-BIDS example datasets from the ASL-BIDS project
(Clement et al., *Scientific Data* 2022), released under **CC0**. They are the *full-data*
versions (real signal), not the empty-file copies in `bids-standard/bids-examples`.
Source: OSF project [`yru2q`](https://osf.io/yru2q/). Re-download any time with
`python scripts/fetch_data.py`.

| Folder | Vendor / readout | Label | PLD / TI | Volumes (`aslcontext.tsv`) | M0 | Why it's interesting |
|--------|------------------|-------|----------|----------------------------|-----|----------------------|
| **`asl001`** ← core | GE 3T, 3D spiral | pCASL | **single**, PLD 2.025 s, LD 1.45 s | `deltam` + `m0scan` (2 vols in one file) | **Included** in the ASL file | **Easiest.** ΔM is already computed and M0 is in the same NIfTI — go straight to the kinetic model. |
| `asl002` | Philips 3T, 2D EPI | pCASL | single, PLD 2.0 s, LD 1.8 s | 35× `control`/`label` pairs | Separate `m0scan.nii.gz` | You must subtract control−label and average to get ΔM. |
| `asl003` | Siemens 3T, 3D GRASE | **PASL** | multi-TI, 0.3–3.0 s (Q2TIPS, BolusCutOff) | 10× `control`/`label` pairs | Separate | Different labeling scheme → **different kinetic model** than pCASL. Note: files sit directly under `sub-Sub1/` (no `perf/` subfolder) in this example. |
| `asl004` | Siemens 3T, 2D EPI | pCASL | **multi-PLD**, 6 PLDs 0.25–1.5 s, LD 1.4 s | 48× `control`/`label` pairs | Separate (+ phase-reversed M0 in `fmap/`) | Multi-PLD → fit CBF (and arterial transit time) across delays. |
| `asl005` | Siemens 3T, 3D GRASE | pCASL | single, PLD 2.0 s, LD 1.8 s | 8× `control`/`label` pairs | Separate | Single-PLD like the core task, but a different vendor/readout and control/label storage. |

**Suggested progression:** `asl001` (core) → `asl002` / `asl005` (single-PLD, do your own
subtraction) → `asl004` (multi-PLD model) → `asl003` (PASL model).

Acknowledgement: the example datasets were provided by Sjoerd B. Vos and David L. Thomas and
contributors to the ASL-BIDS project. If you publish work using them, cite the ASL-BIDS paper
and acknowledge the dataset authors.
