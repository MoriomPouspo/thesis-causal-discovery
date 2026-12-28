# Baseline Experiment 1: ASIA Dataset

## 1. Objective
Before applying causal structure learning algorithms to the large and complex **Tennessee Eastman Process (TEP)** reference dataset, this baseline experiment validates the code pipeline on a small, well-known synthetic dataset (**ASIA** / Lung Cancer network) where the true causal graph is known.

## 2. Environment & Setup
* **Python:** 3.13
* **Libraries:** `pgmpy` (v1.1.2), `causal-learn`
* **Algorithms Tested:**
  * **PC-Stable** (Constraint-based, using `causal-learn` backend to bypass a `pgmpy` v1.1.2 `PC.fit()` bug)
  * **HillClimbSearch (BIC)** (Score-based, using `pgmpy` `scoring_method="bic-d"`)
* **Dataset:** `asia.bif` simulated into `2,000` samples (`data/asia_samples.csv`, `seed=42`)

### ASIA Network Summary
| Property | Value | Meaning |
| :--- | :---: | :--- |
| Nodes | 8 | `asia`, `tub`, `smoke`, `lung`, `bronc`, `either`, `xray`, `dysp` |
| Arcs (True Edges) | 8 | Known directed causal links (`A -> B`) |
| Parameters | 18 | Independent probability parameters |
| Avg. Markov Blanket Size | 2.5 | Average local neighborhood needed to explain a node |
| Avg. Degree | 2 | Average total connections per node |
| Max In-Degree | 2 | Maximum direct parents for any single node |

*Note:* `either` is a logical/derived node representing `tub OR lung`.

## 3. Quantitative Results
Output saved in `results/asia_comparison.json`.

| Metric | PC-Stable (`causal-learn`) | HillClimbSearch (`pgmpy` BIC) |
| :--- | :---: | :---: |
| **TP** (True Positives) | 5 | 1 |
| **FP** (False Positives) | 0 | 8 |
| **FN** (False Negatives) | 3 | 7 |
| **Precision** | 1.0000 | 0.1111 |
| **Recall** | 0.6250 | 0.1250 |
| **F1-Score** | **0.7692** | **0.1176** |
| **SHD (approx)** | **3** | **9** |

## 4. Disagreement Analysis
* **Exact Directed Agreed Edges:** `[]` (None matched with the exact same direction)
* **PC-only (5 edges):**
  * `bronc -> dysp`
  * `lung -> either`
  * `smoke -> bronc`
  * `smoke -> lung`
  * `tub -> either`
* **HC-only (9 edges):**
  * **Reversed directions (5):** `dysp -> bronc`, `either -> lung`, `bronc -> smoke`, `lung -> smoke`, `either -> tub`
  * **Extra / Spurious edges (4):** `either -> bronc`, `either -> dysp`, `tub -> lung`, `xray -> either`

## 5. Key Takeaways (Before Moving to TEP)
1. **Pipeline Works:** Data simulation, multi-backend causal discovery, metric calculation, and JSON logging all run end-to-end.
2. **Algorithm Behavior:**
   * **PC-Stable** is conservative and accurate (high precision, `FP = 0`).
   * **HillClimbSearch** easily produces reversed directions and extra false-positive edges (`FP = 8`).
3. **Orientation Sensitivity:** Even when both algorithms detect a connection, they can disagree on arrow direction (`Agreed: []` due to reversals).
4. **Derived/Logical Nodes:** Nodes like `either` (`tub OR lung`) create strong dependencies that can confuse score-based algorithms—important to watch out for in industrial OT/TEP data with aggregated status flags.

## 6. Next Steps
* Test 1–2 additional small/medium benchmark datasets (e.g., **Sachs** or **Alarm**) to check scaling and stability.
* Move to a small pilot subset of the **Tennessee Eastman Process (TEP)** dataset.