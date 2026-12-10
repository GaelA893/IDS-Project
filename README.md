# IDS Capstone: Reproducing Kitsune (NDSS 2018)

We reproduce the detection results of **Kitsune**, an online, unsupervised network intrusion detector:

> Y. Mirsky, T. Doitshman, Y. Elovici, A. Shabtai. *Kitsune: An Ensemble of Autoencoders for Online Network Intrusion Detection.* NDSS 2018.
> [Paper (PDF)](https://www.ndss-symposium.org/wp-content/uploads/2018/02/ndss2018_03A-3_Mirsky_paper.pdf) · [Authors' code](https://github.com/ymirsky/Kitsune-py) · [Dataset (UCI)](https://archive.ics.uci.edu/dataset/516/kitsune+network+attack+dataset)

## The claim we are testing

Kitsune with ensemble size *m* = 10 reaches the AUC and EER in **Fig. 9** on three attacks:

| Attack | Packets | Paper AUC | Paper EER |
|---|---:|---:|---:|
| Mirai botnet | 764,137 | 0.99919 | 0.00317 |
| SYN DoS | 2,771,276 | 0.95024 | 0.07735 |
| ARP MitM | 2,504,267 | 0.58423 | 0.45239 |

An attack counts as **reproduced** if our AUC and our EER are each within **0.02** of the paper's value.
Targets live in [`configs/paper_targets.json`](configs/paper_targets.json). The *m* = 1 values are recorded there too.

## Results

**None of the six configurations reproduced** within ±0.02 on both AUC and EER. SYN DoS with *m* = 10 came closest (and beat the paper); the *m* = 1 runs on SYN DoS and ARP MitM fell furthest short.

| Attack | *m* | Paper AUC | Our AUC | Paper EER | Our EER | Reproduced? |
|---|---:|---:|---:|---:|---:|:-:|
| Mirai | 10 | 0.99919 | 0.94786 | 0.00317 | 0.09686 | ❌ |
| Mirai | 1 | 0.99857 | 0.95156 | 0.00320 | 0.09733 | ❌ |
| SYN DoS | 10 | 0.95024 | 0.97301 | 0.07735 | 0.05358 | ❌ (by 0.003) |
| SYN DoS | 1 | 0.92289 | 0.79766 | 0.13557 | 0.29031 | ❌ |
| ARP MitM | 10 | 0.58423 | 0.62454 | 0.45239 | 0.42027 | ❌ |
| ARP MitM | 1 | 0.79499 | 0.53149 | 0.23152 | 0.48990 | ❌ |

Full report (claim, method, results with figures, sensitivity, discussion): the **[GitHub wiki](https://github.com/GaelA893/IDS-Project/wiki)**, copied from [`report/`](report/). Table source: [`results/comparison.md`](results/comparison.md).

**Reproduce one number yourself** (Mirai, *m* = 10, about 4 minutes on a recent laptop; needs the Mirai files in `data/raw/Mirai/` and step 7 of Getting Started). It prints AUC 0.94786 and EER 0.09686, the first row above (#46):
```bash
python src/run_kitnet.py --attack Mirai --train-packets 55000 --fm-grace 5000 --ad-grace 50000 --group demo
```

## New here? Start with these
1. **[docs/GETTING_STARTED.md](docs/GETTING_STARTED.md)**: install everything and run your first test, step by step (Windows and Mac).
2. **[docs/HOW_TO_CONTRIBUTE.md](docs/HOW_TO_CONTRIBUTE.md)**: branch, commit, pull request, review.
3. Open **your issue** on the [Issues tab](https://github.com/GaelA893/IDS-Project/issues) and follow its numbered steps.

## Main commands

```bash
python scripts/check_data.py              # proof the data loads
python scripts/check_split.py             # where each attack starts; checks the training split (#12)
python scripts/run_all.py Mirai           # official runs (m=10 and m=1) for one attack
python scripts/sensitivity.py             # vary the settings the paper doesn't give
python scripts/compare_results.py         # paper-vs-ours table (Markdown, ready for the wiki)
python scripts/make_figures.py            # ROC and anomaly-score plots into figures/
pytest -q                                 # metric unit tests
```

Each run writes `results/<group>_<attack>_m<m>_...json` (settings, metrics, comparison to the paper) and the raw anomaly scores (`.npy`, not committed).

## Repository layout

```
configs/paper_targets.json   numbers from the paper we compare against
src/data.py                  loads <Attack>_dataset.csv + <Attack>_labels.csv
src/run_kitnet.py            runs the authors' KitNET over the packets, scores the test part
src/evaluate.py              AUC, EER, TPR at FPR = 0 / 0.001, and paper comparison
scripts/check_data.py        data-loading proof for the proposal
scripts/check_split.py       attack start per capture; checks train/test split (#12)
scripts/run_all.py           official m=10 and m=1 runs with the agreed split
scripts/sensitivity.py       one-setting-at-a-time variations
scripts/compare_results.py   builds the paper-vs-ours table
scripts/make_figures.py      ROC + anomaly-score figures
scripts/get_kitsune_code.sh  fetches the reference implementation
results/                     one JSON per run (committed) + comparison.md, split and environment records
figures/                     ROC and anomaly-score plots for every main run
report/                      the written report, one file per section (copied into the wiki)
docs/                        beginner setup and Git guides
tests/                       unit tests for the metrics
setup/                       scripts that created labels, issues, board and wiki; backups
data/ external/              git-ignored (dataset and the authors' code are fetched, not committed)
results/*.npy                git-ignored (raw anomaly scores, ~20 MB each)
```

## Team and plan

Three people, one phase: presentation on **Tue Dec 1, 2026**, deliverables due **Thu Dec 3, 2026**. Each person owns one attack from start to finish
(runs, figures, results section, slides) plus one cross-cutting task, so the work is split evenly. Tasks are GitHub issues.

| Person | Attack | Cross-cutting task | Report sections |
|---|---|---|---|
| Gael (@GaelA893) | Mirai | Training split per attack (#12) | intro, method, results-mirai |
| L1PsterGram (@L1PsterGram) | SYN DoS | Smoke test (#5), sensitivity + environment (#14), wiki report (#45), live demo (#46) | results-syn-dos, sensitivity |
| meggy (@megifrausto-design) | ARP MitM | Paper targets (#6), metrics + comparison (#11) | results-arp-mitm, comparison, discussion |

Status on **Mon Nov 30**: all six main runs, figures, the comparison table, sensitivity runs and the environment record are merged,
and nothing was cut. Still open: slides (#17) for the presentation on **Tue Dec 1**; discussion (#16), the wiki report's Discussion page (#45)
and the contribution table (#41), all due with the deliverables on **Thu Dec 3**.

Working rules: one branch and one pull request per issue, PR description says `Closes #N`, and someone other than the author
reviews it (Gael reviews L1PsterGram, L1PsterGram reviews meggy, meggy reviews Gael). Commits are our record of effort.

## Known reproduction issues (details in the wiki)

* **Mirai can't use the paper's "first 1M packets" training rule**: it has 764,137 packets and its attack runs from packet 121,621 to the end. We train on its first 55,000 packets (the authors' own Kitsune-py settings), which are all benign and leave benign packets for testing (#12).
* Our first Mirai approximation, training on the first 43.7 % (from the Table III times, #12), includes 212,306 attack packets and leaves **zero** benign test packets, so AUC and EER can't even be computed (#14).
* The paper gives no numeric learning rate, grace periods, or threshold; we use the authors' code defaults. Changing the learning rate (0.1 → 0.01) or hidden ratio (0.75 → 0.5) moves Mirai's AUC by at most 0.006, far less than our 0.05 gap (#14).
* The authors' code uses `np.Inf`, which was removed in NumPy 2.0; `run_kitnet.py` adds a one-line shim.

## Licenses and citation

Dataset: CC BY 4.0, cite the paper. KitNET code: MIT, © Yisroel Mirsky; fetched, not vendored.

## Individual Contribution Summary

Each piece of work is a user story (a GitHub issue) sized in **story points**; the points are on each issue (`sp:N` label and the story line at the top) and on the Project board. A member's contribution is their story points divided by the team total. **Earned** counts closed stories; **Planned** includes stories still open.

Points were assigned on **Nov 30, 2026**. For stories already finished by then, they were sized after the work was done. Earned last updated **Dec 9, 2026**; still open: #41 (1 point each, closes when the AI lines are in).

| Member | Stories: issue (points), ✓ = done | Earned | Planned | Contribution (planned) |
|---|---|---:|---:|---:|
| Gael Angulo (@GaelA893) | #2 (1) ✓, #3 (1) ✓, #4 (3) ✓, #12 (5) ✓, #30 (5) ✓, #33 (5) ✓, #17 (2) ✓, #41 (1) | 22 | 23 | 34.8% |
| L1PsterGram (@L1PsterGram) | #2 (1) ✓, #5 (2) ✓, #14 (5) ✓, #31 (5) ✓, #46 (2) ✓, #45 (3) ✓, #17 (2) ✓, #41 (1) | 20 | 21 | 31.8% |
| meggy (@megifrausto-design) | #2 (1) ✓, #6 (2) ✓, #7 (3) ✓, #11 (3) ✓, #16 (5) ✓, #32 (5) ✓, #17 (2) ✓, #41 (1) | 21 | 22 | 33.3% |
| **Team** | | **63** | **66** | **100%** |

**AI assistance** (each member fills in their own line, #41):
- Gael: Used Claude to outline the project scope, user stories, issues, and milestones, as well as to assist with pull requests, GitHub organization, and proofreading reports and slides.
- L1PsterGram: Used Claude to help with pull requests, proofreading, and with the experiments.
- meggy: Used an AI assistant (Antigravity) to troubleshoot Git/Python setup, verify the metric unit test, and help draft/edit markdown write-ups and slide notes; ran all ARP MitM experiments locally and reviewed every change.
