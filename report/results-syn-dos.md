# Results: SYN DoS

**Owner:** L1PsterGram

## Numbers

| m | Paper AUC | Our AUC | Δ | Paper EER | Our EER | Δ | Reproduced? |
|---|---:|---:|---:|---:|---:|---:|:-:|
| 10 | 0.95024 | 0.97301 | +0.0228 | 0.07735 | 0.05358 | -0.0238 | ❌ |
| 1 | 0.92289 | 0.79766 | -0.1252 | 0.13557 | 0.29031 | +0.1547 | ❌ |

## Figures
![SYN DoS ROC curve (m = 10)](../figures/main_SYN_DoS_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75_roc.png)
![SYN DoS anomaly-score timeline (m = 10)](../figures/main_SYN_DoS_m10_train1000000_fm100000_ad900000_lr0.1_hr0.75_rmse.png)

## What we see
With m = 10, Kitsune reached AUC 0.9730 and EER 0.0536 on SYN DoS. That is slightly *better* than Mirsky et al. (2018), but both values miss our ±0.02 rule by about 0.003, so this run does not formally reproduce. With m = 1 the gap is large: AUC fell to 0.7977 and EER rose to 0.2903, against the paper's 0.9229 and 0.1356, so the small drop from m = 10 to m = 1 that the paper reports did not hold for us. In the m = 10 timeline the attack packets (red, starting at packet 2,682,349 and only 0.40% of the 1,771,276 test packets) sit above most benign traffic (median score 0.137 vs 0.0065 for benign), but they overlap the noisiest benign packets: 2.8% of benign packets score higher than the median attack packet, and only 25% of attack packets score above the top 1% of benign ones. We also saw 15 packets near packet 2.71M with scores around 10¹¹ in both runs, a numerical spike that hit 10 benign and 5 attack packets and does not change the ranking much. Settings: train on the first 1,000,000 packets (feature-mapping grace 100,000, anomaly-detector grace 900,000), learning rate 0.1, hidden ratio 0.75 (#31); the m = 10 run took 674.7 s (11.2 min) and the m = 1 run 3,411.6 s (56.9 min).
