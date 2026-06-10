# Starter prompts for Claude Code

Copy a prompt below into Claude Code (CLI or the VS Code panel). Start with the core task,
then iterate in your own words — ask it to explain each step, justify parameter choices, and
sanity-check the numbers.

---

## Core task (dataset `data/asl001`)

```
Read the BIDS dataset in data/asl001/ — it's a single-PLD pseudo-continuous ASL (pCASL)
scan from a GE scanner. Inspect the perf/ folder, the *_aslcontext.tsv file, and the
*_asl.json sidecar so you understand what each volume in the NIfTI is.

Then build a Streamlit app named app.py that:
  1. loads the ASL NIfTI and identifies the perfusion-weighted difference (deltaM) volume
     and the M0 calibration volume,
  2. computes a cerebral blood flow (CBF) map in mL/100g/min using the single-PLD pCASL
     kinetic model from the ASL white paper (Alsop et al. 2015), reading PostLabelingDelay,
     LabelingDuration, etc. from the JSON sidecar and using standard values for the blood
     T1, labeling efficiency (alpha) and blood-brain partition coefficient (lambda),
  3. displays the CBF map with a colorbar (units labeled) and a slider to scroll slices.

As you go, explain the kinetic model and every parameter you choose, and print a few summary
statistics (e.g. mean grey-matter CBF) so we can sanity-check the result. Then run it with
`streamlit run app.py` so I can see it.
```

---

## Stretch prompts (after the core task works)

```
Add a sidebar dropdown to choose between the datasets in data/ (asl001–asl005). Handle
data/asl002 and data/asl005, which store raw control/label pairs instead of a precomputed
deltaM — subtract and average them to get deltaM first. Read DATASETS.md for what differs
between datasets.
```

```
data/asl004 is a MULTI-PLD pCASL acquisition (several post-labeling delays). The single-PLD
equation doesn't apply. Explain the multi-PLD kinetic model, then extend the app to fit CBF
(and, if you can, arterial transit time) across PLDs for this dataset.
```

```
data/asl003 is a PASL (pulsed ASL) acquisition, not pCASL. Explain how the quantification
model differs from pCASL and adapt the CBF computation accordingly.
```
