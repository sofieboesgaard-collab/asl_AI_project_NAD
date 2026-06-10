# ASL → CBF lab — build a perfusion app with Claude Code

Welcome! In this lab you'll use **Claude Code** (an AI coding agent) to build a small
**Streamlit** web app that computes a **cerebral blood flow (CBF)** map from a real
arterial-spin-labeling (ASL) MRI dataset.

Everything you need is already in this repo and pre-installed in your Codespace — a working
Python environment, Claude Code, and the data under [`data/`](data/). You don't write the
app by hand; **you prompt Claude Code to write it**, and you guide, read, and check the result.

---

## 1. Make your own copy, then open a Codespace

This repo is a **template**, so first create your own copy of it:

1. On this repo page, click the green **`Use this template`** button (top right) →
   **Create a new repository**.
2. Give it a name (e.g. `asl-cbf-lab`), choose **Public** or **Private**, and click
   **Create repository**. You now have your own copy under your GitHub account.

Then launch a Codespace **on your new repo**:

3. On *your* repo, click the green **`< > Code`** button → **Codespaces** tab →
   **Create codespace on main**.
4. Wait ~1–2 minutes for it to build. When the editor opens, the Python environment,
   Claude Code, and the datasets are all ready.

You're now in **VS Code running in the browser**, connected to a Linux container in the cloud.
Working on your own copy means your changes are saved and you can commit them to *your* repo.

## 2. Sign in to Claude Code

Open a terminal (**Terminal → New Terminal**, or `` Ctrl+` ``) and run:

```bash
claude
```

Follow the prompt to **sign in with your Claude account** in the browser. If the browser
sign-in finishes but the terminal doesn't continue, copy the code shown in the browser and
paste it at the `Paste code here` prompt.

> **Your AI assistant here is Claude Code, not GitHub Copilot.** Copilot is turned off in
> this Codespace so there's no mix-up. Two ways to use Claude, your choice:
> - **CLI** (recommended for this course): type `claude` in the terminal.
> - **GUI panel**: click the **Claude icon in the left sidebar** (Activity Bar) — the Claude
>   Code extension is pre-installed. Same agent, same files, side-by-side diffs.
>
> (The standalone Claude *desktop app* runs on your own laptop and can't drive a Codespace,
> so use one of the two above.)

## 3. Your task

Build a Streamlit app called `app.py` that:

- loads the dataset in [`data/asl001/`](data/asl001/) — a **single-PLD pCASL** scan from a GE scanner,
- computes a **CBF map** from it, and
- displays the map (with a colorbar and a slice slider).

You drive this with Claude Code. A ready-to-paste starter prompt is in **[`PROMPT.md`](PROMPT.md)** —
open it, copy the prompt, and give it to Claude Code. Then iterate: read what it writes, ask
questions, refine.

Run your app any time with:

```bash
streamlit run app.py
```

Codespaces will pop up a preview of **port 8501** — that's your app.

## 4. Hints (references, not the answer)

The dataset is a single post-labeling-delay (PLD) pseudo-continuous ASL acquisition. To turn
it into CBF you need the **single-PLD pCASL kinetic model** (Alsop et al., *Magn Reson Med*
2015 — the "ASL white paper"). The parameters you need are in the JSON sidecar next to the
data (`PostLabelingDelay`, `LabelingDuration`, `M0Type`, ...). Things to figure out *with
Claude Code*:

- What's in `data/asl001/.../perf/` and what does `*_aslcontext.tsv` tell you about the volumes?
- Which volume is the perfusion-weighted difference (ΔM) and which is the M0 calibration image?
- What are λ (blood–brain partition coefficient), α (labeling efficiency), and T1 of blood,
  and what values does the white paper recommend?

## 5. Finished early? Stretch goals

The repo ships **five** ASL datasets (see [`DATASETS.md`](DATASETS.md)). Once `asl001` works,
point your app at the others — each one is *different* on purpose:

- **`data/asl002`** (Philips) — single-PLD, but stored as raw **control/label pairs**. You'll
  have to do the subtraction yourself.
- **`data/asl005`** (Siemens, 3D GRASE) — single-PLD, control/label pairs. Different vendor/readout.
- **`data/asl004`** (Siemens) — **multi-PLD** pCASL. Your single-PLD equation no longer
  applies — ask Claude Code how the kinetic model changes.
- **`data/asl003`** (Siemens) — **PASL** (a different labeling scheme), multi-TI. Different model again.

Good extension: add a sidebar dropdown to pick the dataset and handle each case.

---

### Troubleshooting
- **`claude` not found?** Rebuild the container: Command Palette (`F1`) →
  *Codespaces: Rebuild Container*.
- **Data missing?** Run `python scripts/fetch_data.py` to re-download it from OSF.
- **App won't start?** Make sure you ran `streamlit run app.py` from the repo root.
