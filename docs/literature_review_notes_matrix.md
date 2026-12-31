# Literature Review Notes & Comparison Matrix

**Thesis Context:** Scalability of Causal Discovery in Industrial Systems (TEP & ESS ACCP Benchmarks)

**Focus Areas:** Time-Series / Continuous Data, Prior / Expert Knowledge, Human-in-the-Loop (HitL), and Disagreement-Aware Dual Validation.

## 1. Comparison Matrix (Core Papers)

| \# | Paper (Author, Year) | Data Type (Static / Time-Series) | Prior / Expert Knowledge? | HitL (Human-in-the-Loop)? | Main Contribution | Key Limitation / Gap | How My Thesis Upgrades / Connects |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | **Mogensen et al. (2024)** — ESS ACCP | Real Industrial Time-Series (\~14 Hz OT telemetry) | Yes — engineer-drawn subsystem-level rolled graph with weak/strong edges | No — static expert reference rather than an interactive review loop | Provides a realistic industrial benchmark capturing raw sensor noise, operating regimes, and subsystem interactions | Irregular sampling, closed-loop cyclic flows, HS/TS partial observability, and no single ground-truth graph | Uses ACCP alongside TEP to test real-world robustness and treats the expert graph as a *flexible prior* rather than ground truth |
| 2 | **Kitson et al. (2023)** — BN Survey | Static / Tabular (primarily DAG structure learning) | Yes — categorizes soft vs. hard structural constraints and prior encoding | No — focuses on automated search and evaluation rather than HITL workflows | Synthesizes 74 structure-learning methods (constraint, score, hybrid) and standard metrics (SHD, F1, structural errors) | Limited focus on continuous time-series lags, sampling artifacts, and cyclic feedback loops | Anchors baseline families (PC-Stable, HC/GES) and frames error taxonomies (reversals vs. spurious/extra edges) |
| 3 | **Pamfil et al. (2020)** — DYNOTEARS | Multivariate Time-Series (dynamic structural VAR) | No / Minimal — primarily data-driven continuous optimization | No — lacks interactive conflict auditing or expert reconciliation | Scales dynamic DAG discovery using smooth continuous acyclicity optimization over lagged and contemporaneous terms | Enforces strict acyclicity (DAG), risking distorted representations under fast closed-loop PID/cascade feedback | Benchmarks runtime scaling and evaluates where DAG assumptions break under lower-frequency telemetry |
| 4 | **Runge et al. (2019/2020)** — PCMCI / PCMCI+ | Multivariate Time-Series (autocorrelated processes) | Optional — supports lag-window and link-level domain assumptions | No — statistical discovery pipeline without structured HITL triage | Reduces false positives in autocorrelated, high-dimensional series via condition selection (PC) and MCI testing | Assumes causal sufficiency (unless extended) and can become computationally heavy as variables and lags grow | Serves as a strong time-series baseline to compare runtime, lag sensitivity, and spurious links against Granger and PC |
| 5 | **Chen et al. (2026)** — SCD (Physics-informed) | Continuous Dynamical Systems (SDE trajectories) | Yes — embeds partial mechanistic/physics priors in the drift formulation | No — relies on predefined mathematical structure rather than operator feedback | Improves support recovery by combining partial physical equations with data-driven dynamical learning | Depends on specified SDE/drift assumptions, making generalization across diverse OT plants non-trivial | Motivates physical/structural pruning rules while keeping a fallback for unmodeled industrial subsystems |
| 6 | **Reinartz et al. (2021)** — Extended TEP | Simulated Industrial Time-Series (multi-mode chemical plant) | N/A — benchmark fault-detection dataset rather than a prior-learning study | No — no human-in-the-loop reconciliation mechanism | Expands Tennessee Eastman Process coverage (multiple modes, faults, magnitudes) for reproducible FDI benchmarking | Simulated dynamics can under-represent messy OT artifacts such as irregular polling, drift, and ad-hoc roll-ups | Provides a controlled scalability and fault-regime testbed to separate simulation behavior from ACCP artifacts |
| 7 | **KG-SoftMAP** (arXiv: 2606.10358) | Tabular / BN (sparse & missing-data regimes) | Yes — encodes imperfect/weighted KG as finite-strength log-odds soft priors in BDeu scoring | Indirect — source-agnostic (KG/LLM) rather than a full interactive review loop | Lets strong empirical evidence override noisy/incomplete domain priors instead of forcing hard edge bans/requirements | Centered on static BN/DAG scoring; lacks continuous/irregular OT time-series handling, feedback loops, and conflict provenance | Adapts soft-prior weight sensitivity to TEP/ACCP so `ASIA`-style reversals & extra edges are separated by evidence vs. prior strength |
| 8 | **CausalTrace** (Shyalika et al., 2025) | Multivariate sensor & manufacturing process data | Yes — grounds variables and relations in industrial ontologies / KGs | Yes — supports expert alignment, explanation grounding & RCA workflows | Integrates causal discovery, ontology/KG context, root-cause analysis, and counterfactual explanations into a neurosymbolic pipeline | Prioritizes agent/explanation workflows over systematic prior-vs-data conflict provenance and high-dim OT stress-testing | Shapes targeted secondary HitL so engineers only audit flagged high-conflict edges with provenance instead of full graphs |

## 2. 7–10 Day Workplan

* **Step 1 (Days 1–2): Finalize the table**
  * Stop searching for too many new papers right now. Verify metadata/BibTeX for rows 1–8 before citing.
* **Step 2 (Days 3–4): Extract 3 lines per paper**
  * Do not read every page end-to-end. Focus on the **Abstract**, the end of the **Introduction**, and **Limitations/Conclusion** to refine `Main Contribution`, `Key Limitation / Gap`, and `How My Thesis Upgrades / Connects`.
* **Step 3 (Days 5–6): Draft a 2-paragraph "Research Gap"**
  * Combine the `Key Limitation / Gap` column to frame your novelty:
    1. Time-series methods (e.g., DYNOTEARS, PCMCI) face **scalability** and **closed-loop cyclic** challenges.
    2. Prior-guided methods often treat expert knowledge as rigid *hard constraints*.
    3. Resolving **disagreements/conflicts** between data and expert knowledge via **targeted HitL** across both simulated (TEP) and real OT (ACCP) benchmarks remains underexplored.
* **Step 4 (Day 7+): Supervisor Update**
  * Share this matrix in your next meeting to clearly demonstrate how your thesis differentiates itself from prior work.

## 3. Research Gap & Positioning Notes

*Draft your 1-sentence thesis positioning here:*

> Existing time-series and prior-guided methods rarely unify (1) scalability under control-loop/sampling artifacts, (2) soft expert priors without forcing DAG acyclicity blindly, and (3) conflict-driven HitL provenance—so my thesis focuses on a disagreement-aware Dual Validation evaluation across TEP and ACCP.