## Main results: paper vs ours

Reproduced = AUC and EER both within ±0.02 of the paper.

| Attack | m | Train packets | Paper AUC | Our AUC | Δ AUC | Paper EER | Our EER | Δ EER | Reproduced? | File |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:-:|---|
| Mirai | 10 | 55,000 | 0.99919 | 0.94786 | -0.0513 | 0.00317 | 0.09686 | +0.0937 | ❌ | `main_Mirai_m10_train55000_fm5000_ad50000_lr0.1_hr0.75.json` |
| Mirai | 1 | 55,000 | 0.99857 | 0.95156 | -0.0470 | 0.00320 | 0.09733 | +0.0941 | ❌ | `main_Mirai_m1_train55000_fm5000_ad50000_lr0.1_hr0.75.json` |

## Sensitivity runs

| Attack | m | FM grace | AD grace | Learning rate | Hidden ratio | AUC | EER | File |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| *(none yet: run `python scripts/sensitivity.py`)* |||||||||
