# LLM-CAT

## Leveraging Computerized Adaptive Testing for Cost-effective Evaluation of Large Language Models in Medical Benchmarking

**Authors:** Tianpeng Zheng, Zhehan Jiang, Jiayi Liu, Shicong Feng

**Affiliation:** Institute of Medical Education, Peking University Health Science Center

**Published in:** *npj Digital Medicine* (2026)

**DOI:** [https://doi.org/10.1038/s41746-026-02671-w](https://doi.org/10.1038/s41746-026-02671-w)

---

## Purpose

Large language models (LLMs) are increasingly applied in healthcare, yet their evaluation relies predominantly on static benchmarks that are **costly**, **contamination-prone**, and **lack calibrated measurement properties** for fine-grained performance tracking. This study develops and validates a **Computerized Adaptive Testing (CAT) framework** grounded in **Item Response Theory (IRT)** to enable scalable, psychometrically rigorous assessment of standardized medical knowledge in LLMs.

---

## Key Design

### Psychometric Foundation

The framework is built on **Item Response Theory (IRT)** using the two-parameter logistic (2PL) model, which models the probability of a correct response as a function of latent proficiency (theta) and item characteristics (difficulty beta, discrimination alpha).

$$P(Y_j=1 \mid \theta) = \frac{\exp[\alpha_j(\theta - \beta_j)]}{1 + \exp[\alpha_j(\theta - \beta_j)]}$$

### Secure, Human-Calibrated Item Bank

A **secure, non-public item bank** from China's National Center for Health Professions Education Development is used (2,815 MCQs), with item parameters calibrated on **40,000+ real human examinees**. This eliminates benchmark leakage and contamination risks inherent in publicly available benchmarks.

### CAT System Architecture

<p align="center">
  <img src="figures/fig6_cat_flowchart.jpg" width="700" alt="CAT Process Flowchart">
</p>

<p align="center"><b>Fig. 6 | Schematic illustration of the CAT process cycle</b></p>

The CAT system implements a cyclic process with four core components:

1. **Initialization** - Random selection of the first item from the bank
2. **Ability Estimation** - Expected A Posteriori (EAP) method with standard normal prior
3. **Item Selection** - Maximum Fisher Information (MFI) criterion for adaptive selection
4. **Stopping Rule** - SE <= 0.316 (targeting reliability >= 0.90)

### Two-Phase Study Design

| Phase | Method | Objective |
|-------|--------|-----------|
| **Phase 1** | Monte Carlo Simulation (3,600 simulated examinees) | Optimize CAT configurations across 12 stopping rules and 2 selection strategies |
| **Phase 2** | Empirical Evaluation (38 LLMs) | Validate measurement fidelity and cost-effectiveness in real-world evaluation |

---

## Key Findings

### 1. Simulation: Adaptive Selection Dramatically Outperforms Random

<p align="center">
  <img src="figures/fig1_simulation_performance.jpg" width="700" alt="Simulation Performance">
</p>

<p align="center"><b>Fig. 1 | Performance Comparison of CAT from the Simulation Study</b></p>

- The **SE <= 0.316** rule (target reliability >= 0.90) required only **58 items on average** (97.9% reduction vs. full bank of 2,815 items)
- Adaptive MFI strategy achieved RMSE of **0.398** at 50 items vs. **0.506** for random selection
- To achieve reliability >= 0.90, random selection required **89 items** vs. MFI's **58 items**

### 2. Optimal Stopping Rule: SE <= 0.316

<p align="center">
  <img src="figures/fig2b_tradeoff_rmse.jpg" width="350">
  <img src="figures/fig2c_tradeoff_correlation.jpg" width="350">
</p>

<p align="center"><b>Fig. 2 | Performance-Cost Trade-off Analysis</b></p>

The SE <= 0.316 rule represents the "elbow" of the Pareto frontier, achieving:
- **Near-perfect correlation** with true ability (r = 0.988, correlation loss ~1.2%)
- **Positive Bias Improvement Rate** (more accurate than full-bank)
- **97.9% test length reduction**

### 3. Empirical Validation: Perfect Rank Preservation Across 38 LLMs

<p align="center">
  <img src="figures/fig3_ability_comparison.jpg" width="500" alt="Ability Comparison">
</p>

<p align="center"><b>Fig. 3 | Comparison of LLM Ability Estimates (Full-Bank vs. CAT)</b></p>

- **Pearson correlation** between CAT and full-bank estimates: **r = 0.988**
- **Spearman's rank correlation**: **rho = 1.0** (p < 0.001) - perfect leaderboard replication
- Model rankings were **identical** to exhaustive full-bank assessment

<p align="center">
  <img src="figures/fig4_ranking_validation.jpg" width="500" alt="Ranking Validation">
</p>

<p align="center"><b>Fig. 4 | Ranking Preservation and Methodological Validity</b></p>

| Method | Pearson r | Spearman rho | RMSE | Bias |
|--------|-----------|--------------|------|------|
| CAT | 0.988 | 1.000 | 0.150 | -0.033 |
| Random Selection | 0.998 | 0.995 | 0.174 | -0.130 |

Random selection failed to preserve top-model rankings (misranked o1 as 3rd).

### 4. Cost-Effectiveness: ~98% Reduction Across All Metrics

<p align="center">
  <img src="figures/fig5a_item_reduction.jpg" width="250">
  <img src="figures/fig5b_token_reduction.jpg" width="250">
  <img src="figures/fig5c_time_reduction.jpg" width="250">
</p>

<p align="center"><b>Fig. 5 | Cost-Effectiveness Gains Achieved by the CAT Protocol</b></p>

| Metric | Full-Bank | CAT | Reduction |
|--------|-----------|-----|-----------|
| **Items** | 2,815 | 37 (avg) | **98.7%** |
| **Tokens** | 1.77M | 0.03M | **98.3%** |
| **Time** | 6.85 hours | 8.4 minutes | **98.0%** |
| **Cost** | ~$1,475 | <$5 | **~99.7%** |

### 5. Cross-Modality Validity

CAT-derived proficiency correlated strongly with performance on open-ended clinical QA tasks (LLMEval-Med):
- r = 0.829 (scored by GPT-5.2 generalist judge)
- r = 0.831 (scored by Baichuan-M3 medical specialist judge)

This confirms CAT measures genuine medical knowledge rather than MCQ-specific heuristics.

---

## Citation

```bibtex
Zheng, T., Jiang, Z., Liu, J. & Feng, S. Leveraging computerized adaptive testing for 
cost-effective evaluation of large language models in medical benchmarking. 
npj Digit. Med. (2026). https://doi.org/10.1038/s41746-026-02671-w
```

## Contact

Zhehan Jiang - jiangzhehan@bjmu.edu.cn

## Acknowledgements

This work was supported by the National Natural Science Foundation of China (Grant No. 72474004) and Peking University Health Science Center (Grant No. BMU2021YJ010).
