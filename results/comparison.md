## Main results: paper vs ours

Reproduced = AUC and EER both within ±0.02 of the paper.

| Attack | m | Train packets | Paper AUC | Our AUC | Δ AUC | Paper EER | Our EER | Δ EER | Reproduced? | File |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:-:|---|
| SYN_DoS | 10 | 1,000,000 | 0.95024 | 0.97301 | +0.0228 | 0.07735 | 0.05358 | -0.0238 | ❌ | `main_SYN_DoS_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |
| SYN_DoS | 1 | 1,000,000 | 0.92289 | 0.79766 | -0.1252 | 0.13557 | 0.29031 | +0.1547 | ❌ | `main_SYN_DoS_m1_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |

## Sensitivity runs

| Attack | m | FM grace | AD grace | Learning rate | Hidden ratio | AUC | EER | File |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| *(none yet: run `python scripts/sensitivity.py`)* |||||||||
