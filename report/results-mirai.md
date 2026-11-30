# Results: Mirai

**Owner:** Gael

## Numbers

| m | Paper AUC | Our AUC | Δ | Paper EER | Our EER | Δ | Reproduced? |
|---|---:|---:|---:|---:|---:|---:|:-:|
| 10 | 0.99919 | 0.94786 | -0.0513 | 0.00317 | 0.09686 | +0.0937 | ❌ |
| 1 | 0.99857 | 0.95156 | -0.0470 | 0.0032 | 0.09733 | +0.0941 | ❌ |

## Figures
![Mirai ROC curve (m = 10)](../figures/main_Mirai_m10_train55000_fm5000_ad50000_lr0.1_hr0.75_roc.png)
![Mirai anomaly-score timeline (m = 10)](../figures/main_Mirai_m10_train55000_fm5000_ad50000_lr0.1_hr0.75_rmse.png)

## What we see
Mirai did not reproduce: with m = 10 we got AUC 0.9479 and EER 0.0969, against the paper's 0.9992 and 0.0032, a gap well outside our ±0.02 rule. The m = 1 run gave almost the same result (AUC 0.9516, EER 0.0973), so ensemble size makes little difference on this capture. The timeline shows why the gap is not a weak detector: once the infection starts at packet 121,621, about 88% of attack packets score far above every benign packet (two bands near RMSE 7 and 35), and at zero false alarms the detector already catches 87.7% of them (the vertical start of the ROC curve). The remaining ~12% of "attack" packets score in the same range as normal traffic. The labels mark every packet from 121,621 to the end as malicious in one continuous burst, so this band is likely ordinary traffic that kept flowing during the infection; if so, no detector could separate it, and it alone would cap AUC near 0.95. Mirai is also the only attack where we could not follow the paper's training rule (first 1M packets; see `report/method.md` and #12), so a different split or labelling in the original evaluation may account for the rest. Settings: train on the first 55,000 packets (feature-mapping grace 5,000, anomaly-detector grace 50,000), learning rate 0.1, hidden ratio 0.75; 709,137 test packets (90.6% labelled malicious); the m = 10 run took 638.9 s (10.6 min) and the m = 1 run 3,274.1 s (54.6 min).
