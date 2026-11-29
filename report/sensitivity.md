# Sensitivity to settings the paper doesn't give

**Owner:** L1PsterGram

All runs are on Mirai with m = 10 and the #12 split (train on the first 55,000 packets: feature-mapping grace 5,000, anomaly-detector grace 50,000), changing one setting at a time (`python scripts/sensitivity.py`, #14).

| Run | Register ID | FM grace | AD grace | Learning rate | Hidden ratio | AUC | Δ AUC | EER | Δ EER |
|---|:-:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline (same as main run) | | 5,000 | 50,000 | 0.1 | 0.75 | 0.94786 | | 0.09686 | |
| Learning rate 0.01 | U4 | 5,000 | 50,000 | 0.01 | 0.75 | 0.94168 | −0.0062 | 0.10734 | +0.0105 |
| Hidden ratio 0.5 | U5 | 5,000 | 50,000 | 0.1 | 0.5 | 0.94738 | −0.0005 | 0.09555 | −0.0013 |
| Old split: first 43.7 % | U1 | 33,392 | 300,535 | 0.1 | 0.75 | n/a | | n/a | |

- **U4, learning rate 0.01** (code default 0.1): AUC fell by 0.006 and EER rose by 0.011, the largest change of the settings we could score.
- **U5, hidden ratio 0.5** (code default 0.75): almost no effect (AUC −0.0005, EER −0.0013).
- **U1, old 43.7 % split** (Table III time ratio): the run could not be scored. It trains on packets 1 to 333,927, which already contains 212,306 attack packets, because the attack starts at packet 121,621 and never stops. That leaves 430,210 test packets that are **all** attacks and 0 benign, so AUC and EER are undefined (the script stopped with "All-NaN slice encountered").

Neither of the two missing hyperparameters explains our Mirai gap: each moves AUC and EER by about 0.01 or less, while our baseline is 0.051 below the paper's AUC (0.99919) and 0.094 above its EER (0.00317). The split matters far more than the hyperparameters. Taken literally, the paper's rule (or the 43.7 % time ratio) trains Kitsune on attack traffic, so the detector learns the attack as "normal", and on Mirai it leaves no benign packets to test against at all. This supports the #12 decision to train on the first 55,000 packets and is a likely reason no one can match Fig. 9 exactly for Mirai. As a check, our baseline reproduced Gael's main Mirai run exactly (AUC 0.94786, EER 0.09686) on a different laptop and Python version, so the code is deterministic across our machines.

## Environment and run time
Sensitivity runs and SYN DoS main runs: ASUS Zenbook Duo, Intel Core Ultra 9 285H, 32 GB RAM, Windows 11, Python 3.12.10, NumPy 2.5.5, scikit-learn 1.9.1, pandas 3.1.1 (full list in `results/environment.txt`). Mirai main runs: Gael's Windows 11 laptop (15.2 GB RAM, Python 3.15.2). ARP MitM main runs: meggy's Windows 11 laptop (Python 3.12.1). All three used the same NumPy, scikit-learn and pandas versions (wiki Reproduction-Log, #3) and Kitsune-py commit 7c8ea51e (#5).

| Main run | Computer | Packets | Seconds | Minutes | Packets/s |
|---|---|---:|---:|---:|---:|
| Mirai m = 10 | Gael | 764,137 | 638.9 | 10.6 | 1,196 |
| Mirai m = 1 | Gael | 764,137 | 3,274.1 | 54.6 | 233 |
| SYN DoS m = 10 | L1PsterGram | 2,771,276 | 674.7 | 11.2 | 4,107 |
| SYN DoS m = 1 | L1PsterGram | 2,771,276 | 3,411.6 | 56.9 | 812 |
| ARP MitM m = 10 | meggy | 2,504,267 | 1,536.3 | 25.6 | 1,630 |
| ARP MitM m = 1 | meggy | 2,504,267 | 7,883.1 | 131.4 | 318 |

Packets/s = packets ÷ seconds (the whole capture, training and test). Each Mirai sensitivity run took 143 to 146 s (about 5,300 packets/s) on the Zenbook, about 4.5× faster than the same run on Gael's laptop, so speed depends heavily on the computer. m = 1 runs were 4 to 5× slower than m = 10 on every machine. All of this is the Python KitNET; the paper's speed test (§V-C, Fig. 10) used a C++ version and reports roughly 7,500 to 37,300 packets/s on a PC, so our numbers are not comparable to it.
