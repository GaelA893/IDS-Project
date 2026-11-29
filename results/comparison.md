## Main results: paper vs ours

Reproduced = AUC and EER both within ±0.02 of the paper.

| Attack | m | Train packets | Paper AUC | Our AUC | Δ AUC | Paper EER | Our EER | Δ EER | Reproduced? | File |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:-:|---|
| ARP_MitM | 10 | 1,000,000 | 0.58423 | 0.62454 | +0.0403 | 0.45239 | 0.42027 | -0.0321 | ❌ | `main_ARP_MitM_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |
| ARP_MitM | 1 | 1,000,000 | 0.79499 | 0.53149 | -0.2635 | 0.23152 | 0.48990 | +0.2584 | ❌ | `main_ARP_MitM_m1_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |

## Sensitivity runs

| Attack | m | FM grace | AD grace | Learning rate | Hidden ratio | AUC | EER | File |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| *(none yet: run `python scripts/sensitivity.py`)* |||||||||
