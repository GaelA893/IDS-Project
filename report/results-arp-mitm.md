# Results: ARP MitM

**Owner:** meggy

## Numbers
| m | Paper AUC | Our AUC | Δ | Paper EER | Our EER | Δ | Reproduced? |
|---|---:|---:|---:|---:|---:|---:|:-:|
| 10 | 0.58423 | 0.62454 | +0.0403 | 0.45239 | 0.42027 | -0.0321 | ❌ |
| 1 | 0.79499 | 0.53149 | -0.2635 | 0.23152 | 0.48990 | +0.2584 | ❌ |

## Figures

### Ensemble Size m = 10
![ARP MitM ROC Curve (m=10)](../figures/main_ARP_MitM_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75_roc.png)
![ARP MitM Anomaly Scores Timeline (m=10)](../figures/main_ARP_MitM_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75_rmse.png)

### Ensemble Size m = 1 (Single Autoencoder)
![ARP MitM ROC Curve (m=1)](../figures/main_ARP_MitM_m1_train1000000_fm100000_ad900000_lr0.1_hr0.75_roc.png)
![ARP MitM Anomaly Scores Timeline (m=1)](../figures/main_ARP_MitM_m1_train1000000_fm100000_ad900000_lr0.1_hr0.75_rmse.png)

## What we see
For ensemble size $m = 10$, Kitsune achieved an AUC of 0.6245 and EER of 0.4203 on ARP MitM, slightly outperforming the paper's target AUC of 0.5842 and a lower EER than the paper (0.4203 vs 0.4524). While neither run met our strict $\pm 0.02$ reproduction threshold, the $m = 10$ result confirms the paper's baseline finding that ARP MitM produces weak anomaly separation compared to volumetric attacks like Mirai or SYN DoS. For $m = 1$, the paper's finding that $m = 1$ does much better on ARP MitM (AUC 0.7950) did not hold for us: we got 0.5315, close to random guessing. In the RMSE timeline, malicious ARP packets (red) overlap heavily with the benign traffic baseline (blue), explaining the low detection performance. The official $m = 10$ run took 25.6 minutes (1,536.3 s) and the $m = 1$ run took 131.4 minutes (7,883.1 s).
