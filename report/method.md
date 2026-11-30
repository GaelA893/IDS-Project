# 2. Method

**Owner:** Gael

## Data

We use the Kitsune Network Attack Dataset released by the paper's authors (UCI Machine Learning Repository, dataset 516, and Kaggle; CC BY 4.0). It contains nine attack captures, of which we use three: Mirai, SYN DoS and ARP MitM. For each attack we use the authors' pre-extracted feature file (one row of 115 features per packet, in time order) and its labels file, not the raw packet captures. These are the exact features the paper used, so a mismatch cannot come from our own feature extraction. All three files load with exactly the packet counts in the paper's Table III (`results/check_data.txt`, #4).

| Attack | Packets (= Table III) | Features | Malicious | First attack packet |
|---|---:|---:|---:|---:|
| Mirai | 764,137 | 115 | 84.08% | 121,621 |
| SYN DoS | 2,771,276 | 115 | 0.25% | 2,682,349 |
| ARP MitM | 2,504,267 | 115 | 45.73% | 1,300,000 |

## Training and test split

The paper trains Kitsune on "the first million packets" of each capture and evaluates it on the remainder (§V-A). Kitsune learns what normal traffic looks like during training, so the training portion must contain no attacks, and the test portion needs both benign and attack packets for AUC and EER to be defined. We checked both conditions for every capture (`scripts/check_split.py`, `results/split_check.txt`, #12).

For SYN DoS and ARP MitM the paper's rule works: both attacks begin after packet 1,000,000. Mirai cannot follow it. The capture has only 764,137 packets, and its attack runs in a single burst from packet 121,621 to the end. Our first approximation, the first 43.7% of packets (from the train and execute times in Table III), would have trained on 212,306 attack packets. Training on all 121,621 benign packets instead would leave no benign packets to test on. We therefore train Mirai on its first 55,000 packets, the grace periods the authors' own code uses for this capture.

| Attack | Training packets | Feature-mapping grace | Anomaly-detector grace | Test: benign | Test: attack |
|---|---:|---:|---:|---:|---:|
| Mirai | first 55,000 | 5,000 | 50,000 | 66,621 | 642,516 |
| SYN DoS | first 1,000,000 | 100,000 | 900,000 | 1,764,238 | 7,038 |
| ARP MitM | first 1,000,000 | 100,000 | 900,000 | 358,995 | 1,145,272 |

## Detector settings

We run the authors' KitNET implementation from Kitsune-py (MIT license), pinned to commit `7c8ea51e89268d9a20399dca4bf32d663e638eb4` (#5), over the feature files with `src/run_kitnet.py`. We evaluate the ensemble size in the claim, m = 10, and the single-autoencoder variant, m = 1. The paper gives no learning rate or hidden-layer ratio, so we use the code's defaults, 0.1 and 0.75; our sensitivity runs vary both (`report/sensitivity.md`). Training consists of a feature-mapping grace period followed by an anomaly-detector grace period, with the lengths in the table above. One change was needed to run the 2018 code on current libraries: `np.Inf`, removed in NumPy 2.0, is aliased to `np.inf`. This changes no computation (Reproduction-Log, R1).

## Metrics and success criterion

Every packet is scored in order, and metrics are computed on the test packets only. AUC measures how well the anomaly scores rank attack packets above benign ones (1 is perfect, 0.5 is random). EER is the error rate at the threshold where the false-alarm rate equals the missed-attack rate (0 is perfect, 0.5 is random). Both metrics are threshold-free, so we do not need the anomaly threshold the paper leaves unspecified. A result counts as reproduced if both our AUC and our EER are within 0.02 of the values in Fig. 9 (`src/evaluate.py`, `configs/paper_targets.json`).

## Environment

Each attack was run on a different team member's Windows 11 laptop, with Python 3.12 to 3.15, NumPy 2.5.5, scikit-learn 1.9.1 and pandas 3.1.1 (`results/environment.txt`). The random seed is fixed at 0 and recorded in every result file. As a determinism check, the Mirai m = 10 baseline from our sensitivity runs, computed on a second laptop with a different Python version, matched our main Mirai run exactly (AUC 0.94786, EER 0.09686; #40). Run times are listed in `report/sensitivity.md`.
