# Literature Review Notes & Comparison Matrix

**Thesis Context:** Scalability of Causal Discovery in Industrial Systems (TEP & ESS ACCP Benchmarks)  
**Focus Areas:** Time-Series / Continuous Data, Prior / Expert Knowledge, Human-in-the-Loop (HitL), and Disagreement-Aware Dual Validation.

---

## 1. Comparison Matrix (Core Papers)

| # | Paper (Author, Year) | Data Type (Static / Time-Series) | Prior / Expert Knowledge? | HitL (Human-in-the-Loop)? | Main Contribution | Key Limitation / Gap | How My Thesis Upgrades / Connects |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Mogensen et al. (2024)** — ESS ACCP | Real Industrial Time-Series (~14 Hz) | Yes (Engineer-drawn rolled graph) | No | Provides real noisy OT data with weak/strong subsystem edges | Irregular sampling, cyclic flows, HS/TS partial observability; no single "true" graph | Use as real-world benchmark alongside TEP; treat expert graph as a *flexible prior*, not absolute truth |
| 2 | **Kitson et al. (2023)** — BN Survey | Static / Tabular (mainly DAGs) | Yes (Soft vs. Hard constraints) | No | Comprehensive survey of 74 methods (Constraint, Score, Hybrid) & metrics (SHD, F1) | Not focused on continuous time-series lag or cyclic feedback loops | Provides core baseline families (PC-Stable, HC/GES) & soft-constraint framing |
| 3 | **Pamfil et al. (2020)** — DYNOTEARS | Multivariate Time-Series | No / Minimal | No | Scalable continuous optimization for dynamic time-series DAGs | Enforces strict acyclicity (DAG), struggles with fast closed-loop PID cycles | Compare against cyclic/prior-aware settings; test scalability as variables grow |
| 4 | **Runge et al. (2019/2020)** — PCMCI / PCMCI+ | Time-Series | Optional (lag/link assumptions) | No | Handles autocorrelation & high-dim time-series better than Granger | Assumes causal sufficiency (unless extended); computationally heavy with many variables | Strong time-series baseline to test runtime & false positives vs. PC/Granger |
| 5 | **Chen et al. (2026)** — SCD (Physics-informed) | Continuous Dynamical Systems (SDE) | Yes (Partial physics/mechanistic model) | No | Integrates partial physics prior in drift term for exact support recovery | Relies on specified SDE/drift formulations; hard to generalize to arbitrary OT plants | Motivates adding physical/structural constraints to prune impossible edges |
| 6 | **Reinartz et al. (2021)** — Extended TEP | Simulated Industrial Time-Series | N/A (Benchmark dataset) | No | 6 modes, 28 faults at 4 magnitudes; standard benchmark for FDI | Simulated data may hide real OT artifacts (noise, irregular sampling) | Controlled benchmark to test scalability & compare with real ACCP data |
| 7 | *[Paper 7 — যেমন KG-SoftMAP বা HitL পেপার]* | *(Static / Time-Series)* | *(Yes / No)* | *(Yes / No)* | *(পেপার পড়ে ২ লাইন লিখবে)* | *(পেপার পড়ে ২ লাইন লিখবে)* | *(কীভাবে Dual Validation-এ কাজে লাগবে)* |
| 8 | *[Paper 8 — যেমন LLM-assisted / Closed-loop পেপার]* | *(Static / Time-Series)* | *(Yes / No)* | *(Yes / No)* | *(পেপার পড়ে ২ লাইন লিখবে)* | *(পেপার পড়ে ২ লাইন লিখবে)* | *(কীভাবে Dual Validation-এ কাজে লাগবে)* |

---

## 2. 7–10 Day Workplan

- **Step 1 (Days 1–2): Finalize the table**
  - Stop searching for too many new papers right now. Find only **2 additional papers** to fill rows 7 and 8:
    - 1 paper on **HitL / Expert Conflict Resolution**
    - 1 paper on **Closed-loop / Cyclic control**
- **Step 2 (Days 3–4): Extract 3 lines per paper**
  - Do not read every page end-to-end. Focus on the **Abstract**, the end of the **Introduction**, and **Limitations/Conclusion** to fill in `Main Contribution`, `Key Limitation / Gap`, and `How My Thesis Upgrades / Connects`.
- **Step 3 (Days 5–6): Draft a 2-paragraph "Research Gap"**
  - Combine the `Key Limitation / Gap` column to frame your novelty:
    1. Time-series methods (e.g., DYNOTEARS, PCMCI) face **scalability** and **closed-loop cyclic** challenges.
    2. Prior-guided methods often treat expert knowledge as rigid *hard constraints*.
    3. Resolving **disagreements/conflicts** between data and expert knowledge via **targeted HitL** across both simulated (TEP) and real OT (ACCP) benchmarks remains underexplored.
- **Step 4 (Day 7+): Supervisor Update**
  - Share this matrix in your next meeting to clearly demonstrate how your thesis differentiates itself from prior work.

---

## 3. Research Gap & Positioning Notes

*Draft your 1-sentence thesis positioning here:*

> Existing time-series and prior-guided methods rarely unify (1) scalability under control-loop/sampling artifacts, (2) soft expert priors without forcing DAG acyclicity blindly, and (3) conflict-driven HitL provenance—so my thesis focuses on a disagreement-aware Dual Validation evaluation across TEP and ACCP.