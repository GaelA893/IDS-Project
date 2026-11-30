## Main results: paper vs ours

Reproduced = AUC and EER both within ±0.02 of the paper.

| Attack | m | Train packets | Paper AUC | Our AUC | Δ AUC | Paper EER | Our EER | Δ EER | Reproduced? | File |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:-:|---|
| ARP_MitM | 10 | 1,000,000 | 0.58423 | 0.62454 | +0.0403 | 0.45239 | 0.42027 | -0.0321 | ❌ | `main_ARP_MitM_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |
| ARP_MitM | 1 | 1,000,000 | 0.79499 | 0.53149 | -0.2635 | 0.23152 | 0.48990 | +0.2584 | ❌ | `main_ARP_MitM_m1_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |
| Mirai | 10 | 55,000 | 0.99919 | 0.94786 | -0.0513 | 0.00317 | 0.09686 | +0.0937 | ❌ | `main_Mirai_m10_train55000_fm5000_ad50000_lr0.1_hr0.75.json` |
| Mirai | 1 | 55,000 | 0.99857 | 0.95156 | -0.0470 | 0.00320 | 0.09733 | +0.0941 | ❌ | `main_Mirai_m1_train55000_fm5000_ad50000_lr0.1_hr0.75.json` |
| SYN_DoS | 10 | 1,000,000 | 0.95024 | 0.97301 | +0.0228 | 0.07735 | 0.05358 | -0.0238 | ❌ | `main_SYN_DoS_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |
| SYN_DoS | 1 | 1,000,000 | 0.92289 | 0.79766 | -0.1252 | 0.13557 | 0.29031 | +0.1547 | ❌ | `main_SYN_DoS_m1_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |

## Sensitivity runs

| Attack | m | FM grace | AD grace | Learning rate | Hidden ratio | AUC | EER | File |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Mirai | 10 | 5,000 | 50,000 | 0.01 | 0.75 | 0.94168 | 0.10734 | `sensitivity_Mirai_m10_train55000_fm5000_ad50000_lr0.01_hr0.75.json` |
| Mirai | 10 | 5,000 | 50,000 | 0.1 | 0.5 | 0.94738 | 0.09555 | `sensitivity_Mirai_m10_train55000_fm5000_ad50000_lr0.1_hr0.5.json` |
| Mirai | 10 | 5,000 | 50,000 | 0.1 | 0.75 | 0.94786 | 0.09686 | `sensitivity_Mirai_m10_train55000_fm5000_ad50000_lr0.1_hr0.75.json` |
