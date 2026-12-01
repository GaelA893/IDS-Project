# Comparison: paper vs ours

**Owner:** meggy

Reproduced = AUC and EER both within ±0.02 of the paper.

| Attack | m | Train packets | Paper AUC | Our AUC | Δ AUC | Paper EER | Our EER | Δ EER | Reproduced? | File |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:-:|---|
| ARP_MitM | 10 | 1,000,000 | 0.58423 | 0.62454 | +0.0403 | 0.45239 | 0.42027 | -0.0321 | ❌ | `main_ARP_MitM_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |
| ARP_MitM | 1 | 1,000,000 | 0.79499 | 0.53149 | -0.2635 | 0.23152 | 0.48990 | +0.2584 | ❌ | `main_ARP_MitM_m1_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |
| Mirai | 10 | 55,000 | 0.99919 | 0.94786 | -0.0513 | 0.00317 | 0.09686 | +0.0937 | ❌ | `main_Mirai_m10_train55000_fm5000_ad50000_lr0.1_hr0.75.json` |
| Mirai | 1 | 55,000 | 0.99857 | 0.95156 | -0.0470 | 0.00320 | 0.09733 | +0.0941 | ❌ | `main_Mirai_m1_train55000_fm5000_ad50000_lr0.1_hr0.75.json` |
| SYN_DoS | 10 | 1,000,000 | 0.95024 | 0.97301 | +0.0228 | 0.07735 | 0.05358 | -0.0238 | ❌ | `main_SYN_DoS_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |
| SYN_DoS | 1 | 1,000,000 | 0.92289 | 0.79766 | -0.1252 | 0.13557 | 0.29031 | +0.1547 | ❌ | `main_SYN_DoS_m1_train1000000_fm100000_ad900000_lr0.1_hr0.75.json` |

## Summary of findings

Across all six main configurations, zero out of six runs reproduced the paper's targets within the strict ±0.02 tolerance on both metrics simultaneously. SYN DoS at m = 10 came closest to the paper, missing the strict threshold by only ~0.003 (ΔAUC = +0.0228, ΔEER = -0.0238) while actually outperforming the paper's accuracy. ARP MitM at m = 1 was the furthest off (ΔAUC = -0.2635, ΔEER = +0.2584): both ARP MitM and SYN DoS degraded sharply at m = 1, whereas Mirai at m = 1 actually scored slightly higher in AUC than Mirai at m = 10 (0.95156 vs. 0.94786).
