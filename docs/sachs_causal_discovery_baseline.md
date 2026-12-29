# Sachs Causal Discovery Baseline Report

## 1. Objective & Context
This report documents the baseline causal discovery evaluation on the **Sachs** protein-signaling Bayesian network (`sachs.bif`) as part of the comparative study of constraint-based (**PC-Stable**) and score-based (**HillClimbSearch with BIC**) algorithms prior to the Tennessee Eastman Process (TEP) pilot study.

## 2. Dataset Overview
- **Source:** `sachs.bif` (discrete `bnlearn` Bayesian network, K. Sachs et al., *Science*, 2005)
- **Nodes (11):** `Akt`, `Erk`, `Jnk`, `Mek`, `P38`, `PIP2`, `PIP3`, `PKA`, `PKC`, `Plcg`, `Raf`
- **States:** 3 discrete states per variable (`LOW`, `AVG`, `HIGH`)
- **Ground Truth:** 17 directed true edges (denser branching and higher in-degree than ASIA)
- **Sampling:** Simulated via `BayesianModelSampling.forward_sample` with fixed `seed=42`

## 3. Experimental Setup
- **Constraint-Based Algorithm:** `PC-Stable` (`causal-learn`, `chisq` conditional independence test, `stable=True`)
- **Score-Based Algorithm:** `HillClimbSearch` (`pgmpy`, `BIC` scoring)
- **Evaluation Metrics:** `TP`, `FP`, `FN`, `Precision`, `Recall`, `F1`, `SHD_approx` (`FP + FN`), and runtime (`time.perf_counter()`)
- **Artifacts:**
  - Simulated samples: `data/sachs_samples.csv` / `data/sachs_samples_5000_seed42.csv`
  - Sweep output: `results/sachs_alpha_sweep_5000.json`

## 4. Sample Size Progression (2,000 vs. 5,000 Samples)

| Model | Samples | Precision | F1-Score | Runtime (s) |
| :--- | :---: | :---: | :---: | :---: |
| PC-Stable (`alpha=0.05`) | 2,000 | 0.3571 | 0.3226 | 0.0857 |
| PC-Stable (`alpha=0.05`) | 5,000 | 0.3571 | 0.3226 | 0.1064 |
| HillClimbSearch (BIC) | 2,000 | 0.4667 | 0.4375 | 0.2547 |
| HillClimbSearch (BIC) | 5,000 | 0.5000 | 0.5143 | 0.3205 |

## 5. Final Comparison at 5,000 Samples (`alpha` Sweep)

| Model | Edges | TP | FP | FN | Precision | Recall | F1 | SHD_approx | Time (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **HC-BIC** | 18 | — | — | — | 0.5000 | 0.5294 | **0.5143** | 17 | 0.3485 |
| **PC-Stable (`alpha=0.01`)** | 14 | 7 | 7 | 10 | 0.5000 | 0.4118 | 0.4516 | 17 | 0.1029 |
| **PC-Stable (`alpha=0.05`)** | 14 | 5 | 9 | 12 | 0.3571 | 0.2941 | 0.3226 | 21 | 0.1041 |
| **PC-Stable (`alpha=0.10`)** | 14 | 7 | 7 | 10 | 0.5000 | 0.4118 | 0.4516 | 17 | 0.1088 |

## 6. Key Findings & Cross-Dataset Comparison (ASIA vs. Sachs)
- **Score-based robustness on denser graphs:** Unlike ASIA (where PC-Stable had stronger precision), on the 3-state Sachs network **HillClimbSearch (BIC)** achieved the highest F1-score (`0.5143`) and recall (`0.5294`) at 5,000 samples.
- **Non-monotonic `alpha` sensitivity:** PC-Stable at `alpha=0.01` and `alpha=0.10` both produced `F1=0.4516` (`TP=7, FP=7, FN=10`), whereas `alpha=0.05` dipped to `F1=0.3226` (`TP=5, FP=9, FN=12`).
- **Speed vs. accuracy trade-off:** PC-Stable remained roughly 3x faster (~0.10s vs. ~0.35s), making it attractive for fast screening, while BIC score-based search offered better structural recovery.

## 7. Next Steps for TEP Pilot Study
1. Decide on discretization strategy (quantile vs. domain-based bins) for continuous TEP sensor streams.
2. Verify edge-orientation metrics (including reversed edges) in the evaluation helper before scaling up.
3. Compare `PC-Stable` (across tuned `alpha` values) and `HillClimbSearch` on a controlled TEP variable subset.