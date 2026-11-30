# Kitsune Paper Reproduction Targets

> **Reference Paper:** Y. Mirsky, T. Doitshman, Y. Elovici, and A. Shabtai, *"Kitsune: An Ensemble of Autoencoders for Online Network Intrusion Detection,"* NDSS 2018.

## 1. One-Sentence Reproduction Claim
> "We reproduce Kitsune's detection performance (AUC and EER, Fig. 9) with ensemble size m = 10 and m = 1 on three attacks from the Kitsune dataset: Mirai, SYN DoS, and ARP MitM under identical 115-feature incremental extraction, targeting results within ±0.02 of the paper."

## 2. Target Numbers Recorded from the Paper (Figure 9, Page 13)
*Read from the bar labels in Figure 9 (AUC bottom-left, EER bottom-right). 6th bar = Kitsune m=10, 7th bar = Kitsune m=1.*

| Attack | AUC (m=10) | EER (m=10) | AUC (m=1) | EER (m=1) | Baselines in Fig. 9 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Mirai Botnet** | 0.99919 | 0.00317 | 0.99857 | 0.00320 | Suricata, IsoForest, GMM, Inc. GMM, pcStream |
| **SYN DoS** | 0.95024 | 0.07735 | 0.92289 | 0.13557 | Suricata, IsoForest, GMM, Inc. GMM, pcStream |
| **ARP MitM** | 0.58423 | 0.45239 | 0.79499 | 0.23152 | Suricata, IsoForest, GMM, Inc. GMM, pcStream |

## 3. Dataset Packet Counts & Execution Times (Table III, Page 11)
| Attack | Total Packets | Train Time (min) | Execute Time (min) |
| :--- | :---: | :---: | :---: |
| **Mirai** | 764,137 | 52.0 | 66.9 |
| **SYN DoS** | 2,771,276 | 18.7 | 34.1 |
| **ARP MitM** | 2,504,267 | 8.05 | 20.1 |

## 4. Paper vs. Ours Comparison Plan
An attack counts as reproduced if our reproduction AUC and EER are each within ±0.02 of the paper's target values.