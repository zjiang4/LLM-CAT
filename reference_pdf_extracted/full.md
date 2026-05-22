# Article in Press

# Leveraging computerized adaptive testing for cost-effective evaluation of large language models in medical benchmarking

Received: 28 October 2025

Accepted: 14 April 2026

![](images/0a5387bd7a956810d74320ad1e2fa3e729f14f735d130dd4d59b1f39863c11b5.jpg)

Cite this article as: Zheng, T., Jiang, Z., Liu, J.  Leveraging computerized adaptive testing for cost-eective evaluation of large language models in medical benchmarking. (2026). https://doi.org/10.1038/ s41746-026-02671-w

# Tianpeng Zheng, Zhehan Jiang, Jiayi Liu & Shicong Feng

We are providing an unedited version of this manuscript to give early access to its findings. Before final publication, the manuscript will undergo further editing. Please note there may be errors present which affect the content, and all legal disclaimers apply.

If this paper is publishing under a Transparent Peer Review model then Peer Review reports will publish with the final article.

# Leveraging Computerized Adaptive Testing for Cost-effective

# Evaluation of Large Language Models in Medical Benchmarking

Tianpeng Zheng, MS1,2, Zhehan Jiang, PhD1,3, Jiayi Liu, BA4, Shicong Feng, BA4

1 Institute of Medical Education, Health Science Center, Peking University, Beijing, China   
2 School of Public Health, Peking University, Haidian District, Beijing, China   
3 Peking University Health Science Center-Chaoxing Joint Laboratory for Digital and Smart Medical, Peking University, Beijing, China   
4 Graduate School of Education, Peking University, Haidian District, Beijing, China

Correspondence to: Zhehan Jiang; email: jiangzhehan@bjmu.edu.cn

# Leveraging Computerized Adaptive Testing for Cost-effective Evaluation of Large

# Language Models in Medical Benchmarking

# Abstract

Large language models (LLMs) are increasingly applied in healthcare, yet their evaluation relies predominantly on static benchmarks that are costly, contamination-prone, and lack calibrated measurement properties for fine-grained performance tracking. We developed and validated a computerized adaptive testing (CAT) framework grounded in item response theory to enable scalable, psychometrically rigorous assessment of standardized medical knowledge in LLMs. A two-phase study comprising Monte Carlo simulations and empirical evaluation of 38 LLMs was conducted between July and September 2025. The CAT protocol achieved a near-perfect correlation with full-bank results $( r = 0 . 9 8 8 )$ using only 1.3% of items. Evaluation time decreased from 6.85 hours to 8.4 minutes per model, and token usage dropped from 1.77 million to 0.03 million. Model rankings were fully preserved (Spearman’s $\rho = 1 . 0 ) $ . At current API pricing, per-model evaluation costs fell from approximately \$1,475 to under \$5. This adaptive methodology serves as an essential pre- screening and continuous monitoring tool under a standardized testing protocol. Crucially, it is not a substitute for realworld clinical validation or safety-oriented prospective studies; rather, it enables developers and healthcare institutions to implement rigorous, high-frequency, evidence-based evaluation of foundational knowledge prior to more resource-intensive downstream testing.

# Introduction

The integration of large language models (LLMs) into healthcare—ranging from clinical documentation to decision support—holds promise for improving diagnostic accuracy, workflow efficiency, and access to medical expertise1. Yet the responsible deployment of such systems hinges on reliable, scalable methods to evaluate their foundational knowledge. Current practice relies heavily on static, fixed-length benchmarks such as, MedQA2, MMLU-Med3, and MedBench4. While useful for initial comparisons, these benchmarks are poorly suited for ongoing model monitoring in a rapidly evolving technological landscape5.

Three interrelated limitations undermine their utility as routine evaluation tools. First, they are computationally and financially expensive 6–8. Large-scale medical benchmarks often comprise tens of thousands of multiple-choice questions (MCQs) (e.g., MedQA: 12,723 items2; MedMCQA: 6,150 items9; MedBench: 40,041 items4; Med-HALT: 59,254 items10), leading to substantial token consumption and API costs—particularly for proprietary models. At current pricing, a single full-benchmark evaluation can exceed \$1,000. This becomes particularly problematic given that LLMs’ medical performance can improve by nearly 20% within a single year11, necessitating timely and repeated evaluation to accurately track progress—yet the substantial financial and operational burden makes such monitoring difficult to sustain. Second, most widely used benchmarks consist of publicly available items, raising serious concerns about data contamination: if test questions have been included in a model’s training corpus, performance reflects memorization rather than genuine knowledge or reasoning12,13. Third, conventional benchmarks yield only coarse-grained metrics (e.g., overall accuracy), which lack the statistical precision needed to differentiate among highperforming models or detect subtle performance regressions over time12.

Psychometrics theory offers a principled alternative. Item Response Theory (IRT) models the probability of a correct response as a function of an examinee’s latent proficiency (θ) and item characteristics (e.g., difficulty ??, discrimination ??), calibrated on representative human samples. Once calibrated, items form a stable measurement scale, enabling comparable scoring across different subsets—a property essential for adaptive testing. In this work, we adopt an operational interpretation: θ serves as a standardized index of performance on a specific, secure knowledge bank under fixed conditions, without implying equivalence to human cognition14.

Computerized Adaptive Testing (CAT), built upon IRT, is the gold standard in highstakes human assessments (e.g., nursing and medical licensure exams). By selecting items that maximize information about the current ability estimate, CAT achieves equivalent precision with far fewer questions15. Although LLMs differ fundamentally from human testtakers, recent studies suggest their response patterns on structured knowledge tasks exhibit sufficient consistency to support IRT-based modeling16. Another study found that item parameters estimated from LLM responses highly correlated with those from expert predictions (Spearman’s  ?? > 0.8) 17. Moreover, analyses of ChatGPT show structured, nonrandom response patterns consistent with trait-like reasoning abilities18.

To overcome the aforementioned risks of static benchmarks, we introduce a novel framework for CAT grounded in IRT to evaluate standardized medical knowledge in LLMs. This approach leverages a secure, non-public national medical item bank calibrated on real human examinees to eliminate data contamination while enabling psychometrically rigorous measurement—a necessary prerequisite for safe clinical AI deployment.

We pursue a two-phase investigation: (1) Monte Carlo simulations to compare the adaptive item selection strategy against a random selection baseline and characterize tradeoffs between test length and measurement precision under different stopping rules; (2) an empirical evaluation of 38 LLMs. This work establishes the first empirical validation of CAT for medical LLM evaluation, demonstrating that: A psychometrically sound assessment protocol can be achieved with drastically reduced item count while preserving measurement validity; Cost and time barriers to routine bench arking can be o vercome without compromising comparative precision. To corroborate the construct validity of our CATderived proficiency estimates—and to rule out that performance reflects MCQ-specific heuristics rather than genuine medical knowledge—we further validated our framework against an independent benchmark called LLMEval-Med Medical Knowledge subset19 comprising real-world clinical scenarios.

Critically, our framework does not replace clinical validation—it enables it by providing a scalable, protocol-controlled foundation for pre-deployment screening and continuous monitoring. By transforming LLM evaluation from a resource-intensive bottleneck into a routine operational capability, this approach resolves a critical barrier to the responsible development and oversight of medical LLMs.

# Results

# Performance of Stopping Rules in the Simulation Study

Figure 1 presents the performance of all tested stopping rules and item selection methods across four key metrics: Bias, Root Mean Square Error (RMSE), Correlation, and Average Test Length (ATL). The full item bank administration, comprising all 2,815 items, served as the standard for comparison. It established the benchmark for overall accuracy by achieving the lowest RMSE of 0.100 and a near-perfect correlation of 0.9995 with the true ability scores. However, its bias was not the lowest, recorded at -0.0014 (Fig. 1, Panel A).

To strictly isolate the efficiency gains attributable to the adaptive algorithm, we first compared the Maximum Fisher Information (MFI) strategy against a Random Selection (RS) baseline. The results empirically demonstrate that the reported gains stem from algorithmic adaptivity rather than mere test shortening. Under fixed-length conditions, the adaptive approach consistently minimized measurement error more effectively than RS; for instance, at a test length of 50 items, MFI achieved an RMSE of 0.3982, significantly lower than the 0.5061 observed for the RS baseline (Fig. 1, Panel B). Conversely, when targeting a specific precision level (variable-length rules), the non-adaptive random strategy required a substantially larger number of items to meet the stopping criterion. Notably, to achieve a target reliability of $0 . 9 0 \left( \mathrm { S E } \leq 0 . 3 1 6 \right)$ , the MFI algorithm required an average of only 58 items, whereas RS necessitated 89 items (Fig. 1, Panel D), representing a considerable loss in efficiency without adaptivity.

Having established the superiority of the MFI strategy, we further analyzed the tradeoffs among its specific stopping rules to identify the optimal configuration. Against the fullbank baseline, all adaptive conditions demonstrated dramatic gains in cost-effectiveness. The mean test length (Fig. 1, Panel D) shows a stark contrast between the full-bank and adaptive tests. Notably, the variable-length rules were extremely efficient: the $\mathrm { S E } \le 0 . 3 1 6$ condition required an average of only 58.3 items, a 97.9% reduction in test length compared to the full bank. Even the most stringent precision rule, $\mathrm { S E } \le 0 . 2 2 4 $ (targeting 0.95 reliability), required only 149.1 items on average. While this reduction in test length naturally incurred an increase in measurement error, with RMSE decreasing systematically from 0.7232 for the most lenient rule $\left( \mathrm { S E } \leq 0 . 5 \right) \mathrm { t o } \ 0 . 1 4 1 7$ for the longest CAT (Length\_500), it did not compromise the system’s ability to evaluate examinees accurately. The correlation with true ability scores remained high across all MFI conditions (Fig. 1, Panel C); even the highly efficient $\mathrm { S E } \le 0 . 5$ condition achieved a correlation of 0.96, offering an optimal balance between precision and cost.

# Performance-Cost Trade-off Analysis in the Simulation Study

Given the demonstrated inferiority of RS strategy across all efficiency and precision metrics in the preliminary comparison, it was excluded from this trade-off analysis.

Consequently, we focused exclusively on the MFI-based configurations to identify the optimal stopping rule that balances measurement fidelity with computational cost. To visualize the trade-off between the cost-effectiveness gains and the corresponding impact on precision, we plotted the Test Length Reduction against three different precision metrics, fitting each with a LOESS smoothing curve to highlight the general trend (Fig. 2). In these plots, the ideal stopping rule would be located in the top-left (e.g., Fig. 2, Panel C) and topright corner (e.g., Fig. 2, Panel A and B), representing the maximum cost-effectiveness gain for the minimum precision cost (or maximum precision improvement). The distribution of the points forms a clear Pareto frontier of optimal choices.

An analysis of the trade-off with the RMSE Improvement Rate (Fig. 2, Panel B) reveals a clear performance hierarchy. The SE-targeted rules consistently define the upper edge of the Pareto frontier, indicating a superior cost-effectiveness for achieving any given level of RMSE improvement. This plot features a distinct “elbow” in the region of Length\_100, $\mathrm { S E } \le 0 . 2 2 4 $ , and $\mathrm { S E } \le 0 . 3 1 6$ , which represents the point of diminishing returns where further gains in cost-effectiveness require a disproportionately larger sacrifice in precision.

In contrast, the trade-off with the Correlation Loss Rate (Fig. 2, Panel C) reveals a different dynamic, showcasing a clear divergence between the two types of stopping rules. The fixed-length rules are clustered in the bottom-left quadrant, offering the highest fidelity (i.e., the lowest correlation loss, approaching zero) at the cost of lower cost-effectiveness. Conversely, the SE-targeted rules are grouped in the top-right quadrant, providing maximal cost-effectiveness but incurring a slightly larger, yet still small, loss in correlation. This highlights a clear strategic choice for practitioners: fixed-length rules are optimal for minimizing correlation loss, while SE-targeted rules are optimal for maximizing costeffectiveness.

Synthesizing the evidence from all plots, the $\mathrm { S E } \le 0 . 3 1 6$ rule solidifies its position as the best overall choice. Its superiority is established on three grounds: First, it is consistently located at the “elbow” of the frontier in the clear and robust RMSE and Correlation trade-off plots, signifying a peak “return on investment”. While it does not offer the absolute lowest correlation loss, its loss is marginal (approx. 1.2%), resulting in a near-perfect correlation of 0.988. Second, it is one of the few conditions to achieve a positive Bias Improvement Rate (Fig. 2, Panel A), demonstrating its unique strength in producing a more accurate, less systematically skewed estimate than even the full-bank test. Third, it achieves these precision benefits while simultaneously delivering a 97.9% reduction in test length, making it a powerful “better, faster, cheaper” solution for practical LLM evaluation.

This multi-faceted evidence strongly supports the adoption of the $\mathrm { S E } \le 0 . 3 1 6$ rule for balancing the competing demands of cost-effectiveness and precision in psychometric-based LLM benchmarking.

# Validation of Measurements in the Empirical Study

Our empirical analysis began by validating the measurement fidelity of the CAT algorithm. A detailed results for each of the 38 LLMs is provided in Table 1. Firstly, Fig. 3 presents a side-by-side comparison of these $\theta _ { F u l l }$ with $\theta _ { C A T }$ . The results reveal a wide spectrum of capabilities within our LLM cohort, with scores ranging from over 2.4 for stateof-the-art models down to nearly -0.9 for smaller models. The $\theta _ { C A T }$ exhibited an exceptionally strong correlation with $\theta _ { F u l l }$ , achieving $r = 0 . 9 8 8$ . As a supplementary validation, the correlation of raw accuracy scores also remained high at $r = 0 . 9 1 2$ . This confirms that the CAT accurately captures the models’ latent abilities.

More strikingly, the CAT achieved a perfect replication of the LLM leaderboard. Spearman’s rank correlation coefficient, which was $\rho \ : = \ : 1 . 0 \ : \ : ( p < 0 . 0 0 1 )$ . Figure 4 reveals a distinct stratification of model capabilities, where the blue data points (CAT estimates) are separated by clear performance gaps. For instance, the distance between the state-of-the-art cluster (?? > 2.0) and the mid-tier models is significantly larger than the measurement deviation. Consequently, the observed estimation noise was insufficient to disrupt the relative ordering of the models, resulting in a robust leaderboard replication. This result indicate that the CAT-based ranking was identical to the one produced by the exhaustive, and computationally expensive, full-bank assessment.

To corroborate the construct validity of our CAT framework and ensure that the estimated proficiency reflects genuine medical knowledge rather than MCQ-specific heuristics, we utilized a supplementary evaluation on the Medical Knowledge subset (141 items) of LLMEval-Med benchmark19, which created from real-world electronic health records and expert-designed clinical scenarios. Detailed protocols for this validation are provided in Supplementary Note 1.

Due to the rapid iteration of LLMs, this analysis was performed on the 34 models that remained accessible via API as of February 2026. As shown in Supplementary Fig. 1, we observed a robust linear relationship between the adaptive MCQ proficiency and generative performance. Notably, this correlation remained high and consistent across two distinct evaluators: r=0.829 when scored by the generalist judge (GPT-5.2), and r=0.831 when scored by the medical specialist judge (Baichuan-M3). This strong agreement indicates that the CAT-derived standardized knowledge proficiency index is strongly associated with performance on an open-ended medical knowledge QA benchmark.

To rigorously isolate the efficiency gains attributable to the adaptive algorithm, we compared the CAT results against a RS baseline. To ensure a robust comparison and minimize stochastic noise, the RS baseline was calculated by averaging  ?? estimates over 100 independent simulation runs for each model, using the same test length as CAT (see Table 1). As illustrated in Fig. 4, although the RS baseline achieved a high correlation with the full-bank truth, it exhibited a significant systematic bias. Specifically, RS demonstrated a negative bias of -0.130, which is nearly four times larger than that of the CAT protocol (Bias = -0.033). This manifested as regression to the mean, where RS consistently underestimated the capabilities of high-performing models (e.g., the red triangles for  ?? > 2 fall notably below the identity line). Furthermore, despite the advantage of averaging 100 runs, the RS baseline still yielded a higher RMSE (0.174) compared to the single-run CAT (RMSE = 0.150). Most critically, RS sampling failed to preserve the ranking of state-of-the-art models. As highlighted in the figure, the true top-performing model (o1) was incorrectly ranked as 3rd by the RS baseline, falling behind Gemini-pro and Gemini-2.5-pro due to the lack of challenging items.

# Quantification of Cost-Effectiveness Gains in the Empirical Study

Having established the exceptional fidelity of the CAT assessment, we next quantified the cost-effectiveness gains it delivers. Fig. 5 collectively presents the average reduction in test length, token consumption, and time consumption achieved by our CAT protocol compared to the full-bank benchmark.

The results reveal that the foundational cost-effectiveness gain stems from a drastic reduction in the number of required items. As shown in Fig. 5, Panel A, the CAT protocol required an average of only 37 items to meet the high-reliability stopping criterion. Compared to the 2,815 items in the full bank, this represents an average test length reduction of 98.7%.

This dramatic decrease in test length translated directly into massive savings in computational resources, which are critical for practical LLM evaluation. The average token consumption decreased from over 1.77 million tokens for the full test to just approximately 0.03 million for the CAT, resulting in an Average Token Reduction of 98.3% (Fig. 5, Panel B). Similarly, the average time required for an evaluation was reduced from 24,673 seconds (approximately 6.85 hours) to a mere 505 seconds (approximately 8.4 minutes), yielding an Average Time Reduction of 98.0% (Fig. 5, Panel C).

These findings empirically confirm that our proposed CAT strategy alters the economics of LLM evaluation. It enables a level of measurement fidelity previously achievable only through exhaustive, cost-prohibitive methods, but at a mere 1.3% of the item cost and 2% of the computational and temporal cost.

# Discussion

This study shows that CAT can be operationalized to evaluate LLMs on a nationally calibrated, secure medical item bank with substantial efficiency gains while preserving comparative fidelity. Under a standardized protocol, our optimal CAT reduced evaluation cost by approximately 98% and preserved the full-bank rank-ordering in our evaluated set. These results support the use of psychometrically grounded adaptive evaluation as a scalable measurement layer for standardized medical knowledge benchmarking.

A practical implication is that adaptivity can markedly reduce the marginal cost of benchmarking at scale. Using empirically observed testing characteristics (e.g., an average of

37 items per administration and per-item token usage) and projecting them to a large benchmark scenario (Med-HALT; 59,254 items10), we estimate that the cost of a full-length evaluation would be on the order of \$1,475 under the stated pricing assumptions, whereas the CAT-based evaluation would be under \$5. Because absolute costs depend on prompting details and pricing, this calculation is presented as an illustrative example rather than a fixed claim. Nevertheless, the orders-of-magnitude reduction suggests that more frequent, protocolcontrolled model monitoring (e.g., across versions or updates) becomes feasible compared with exhaustive full-bank testing, enabling evaluation evidence to be accumulated longitudinally within model governance workflows.

At the same time, the scope of inference should be interpreted conservatively. Our evaluation relies on MCQs, which primarily operationalize standardized medical knowledge in an exam-like format and may not fully capture real-world clinical reasoning. Recent studies caution that medical MCQ performance can be inflated by test-taking heuristics and may not reliably indicate clinically meaningful understanding or readiness20,21. While we agree that this is a critical validity concern for general benchmarks, our supplementary crossmodality analysis mitigates this risk within our specific framework. We observed a strong correlation (r ≈ 0.83) between our CAT estimates and performance on open-ended generative tasks. This indicates that, for this rigorously calibrated item bank, MCQ scores serve as a robust proxy for genuine medical knowledge rather than mere artifacts of test-taking heuristics. At the same time, consistent with this literature, we do not interpret CAT-based  ?? as clinical ability; instead,  ?? is an operational proficiency index on a calibrated, secure knowledge bank under a fixed evaluation protocol21. This positioning also aligns with

observed real-world deployments of clinical LLM assistants in electronic health records contexts, where primary use cases emphasize summarization, information retrieval, and documentation support rather than autonomous clinical decision-making22.

Furthermore, LLMs are not human examinees and do not imply a single psychological latent trait. In this study, IRT is used operationally. The human calibration sample defines the ?? scale and item parameters under standard assumptions (supported by essential unidimensionality and minimal local dependence), and LLM’s ?? is interpreted as a standardized proficiency index on this calibrated bank rather than a cognitive construct. We further minimized context-induced dependencies (independent items, temperature = 0), and the concordance between CAT-based and full-bank ordering provides practical evidence that this scoring yields a consistent comparative mapping within this paradigm.

Several limitations motivate future work. First, our findings are anchored in a single nationally calibrated item bank, generalizability may differ under other blueprints such as the USMLE18 or European systems. For example, USMLE Step 1 typically emphasizes foundational biomedical mechanisms (e.g., pathophysiology/pharmacology) whereas Step 2 CK places greater weight on clinical diagnosis and management in vignette-based “single best answer” formats, which can shift item-parameter distributions and information functions. Therefore, CAT stopping rules and content constraints should be re-tuned under each exam blueprint, and cross-bank comparisons require psychometric linking/equating rather than assuming transferability of thresholds. Future work should replicate the framework on USMLE- and European-aligned banks and, where needed, apply psychometric linking/equating to support cross-bank comparability. Second, LLMs can exhibit non-

monotonic failure patterns (e.g., succeeding on complex items while missing basic safetycritical knowledge). Recent analyses have emphasized the persistent gap between strong benchmark results and the scarcity of rigorous clinical trials for medical AI, underscoring the risk of overreliance on offline evaluations when making deployment decisions23. Therefore, we emphasize that the current CAT framework is primarily an efficiency-oriented instrument for quantifying knowledge proficiency, rather than a safety-oriented clearance tool. To address this risk, future adaptive platforms should incorporate safety-aware constraints, such as a mandatory core “safety-and-fundamentals” gate with hard-stop items, and should extend adaptive measurement beyond MCQs toward workflow-aligned task formats with auditable scoring protocols. Until such systems are matured, this adaptive benchmarking must be complemented by dedicated safety evaluations (e.g., adversarial testing or foundational checklists) prior to any real-world deployment.

Overall, our results establish a practical and cost-efficient pathway for adaptive, psychometrically grounded benchmarking of standardized medical knowledge in LLMs, while clarifying the boundaries of what such scores can and cannot support in safety-critical contexts.

# Method

# Overview of the Psychometric Framework and Study Design

To address the critical inefficiencies of static benchmark evaluations for LLMs, we designed a two-phase study. Phase 1 employed Monte Carlo simulations to optimize CAT configurations in silico. Phase 2 empirically validated the selected protocol across a diverse cohort of 38 LLMs under standardized conditions.

# Theoretical Foundation: Item Response Theory

Item Response Theory (IRT), regarded as a modern test theory, models the probability of a correct response as a function of an examinee’s latent proficiency (θ) and item characteristics, independent of the specific test-taker sample—unlike Classical Test Theory, which yields sample-dependent score s24,25. We adopted the two-parameter logistic (2PL) model, which is widely used in well-known assessments worldwide (e.g., Trends in International Mathematics and Science Study, $\mathrm { T I M S S } ^ { 2 6 }$ ; Program for International Student Assessment, $\mathrm { P I S A } ^ { 2 7 } )$ ), for dichotomously scored items. Statistically, 2PL model is defined as:

$$
P \left(Y _ {j = 1} \mid \theta\right) = \frac {\exp \left[ \alpha_ {j} \left(\theta - \beta_ {j}\right) \right]}{1 + \exp \left[ \alpha_ {j} \left(\theta - \beta_ {j}\right) \right]} \tag {1}
$$

where $Y _ { j }$ denotes the response to item j (1 = correct, 0 = incorrect), $\alpha _ { j }$ is the discrimination parameter of item $j ,$ , indicating how well the item can differentiate between examinees with abilities above and below the item’s difficulty. $\beta _ { j }$ is the difficulty parameter of item $j ,$ representing the ability level at which an examiner has a 50% probability of answering the item correctly. IRT places item parameters and examinee ability on a common interval scale (typically Mean = 0, SD = 1). This allows for the direct comparison of abilities even when examinees respond to entirely different sets of items, forming the theoretical basis for Computerized Adaptive Testing28.

# The Computerized Adaptive Testing System

Computerized Adaptive Testing is an algorithmic application of IRT designed to estimate an examinee’s ability with maximal cost-effectiveness and precision by dynamically tailoring the test to their performance level. Our CAT system implemented a cyclic process with four core components demonstrated in Fig. 6:

Initialization: For each test-taker (LLM), the CAT was initiated by randomly selecting a first item from the full bank, ensuring an unbiased starting point15,29.

Ability Estimation: After each response, the current ability estimate  ??̂ was updated using the Expected A Posteriori (EAP) method with a standard normal prior, based on the pattern of all responses given so far30. Technical Details of the EAP method is provided in Supplementary Note 2.

Item Selection: We implemented two distinct item selection strategies. As a baseline for comparison, we employed RS method: Uniform sampling without replacement. For the adaptive condition, we utilized the MFI method: Selecting the unused item that maximizes information at the current  ??̂, thereby minimizing the uncertainty of the estimate most effectively31 (see Supplementary Note 3).

Stopping Rule: The test terminated when a pre-defined criterion was met. Our study evaluated two distinct types of rules to explore the trade-offs between test length and measurement precision, thereby identifying the most cost-effective configurations. Fixed-Length Rules means that tests stopped after a pre-set number of items (e.g., 50, 100, 150,

200, 300, 500 items). On the other hand, Variable-Length/Precision-Based Rules denote that tests stopped once the standard error (SE) of the ability estimate fell below a specified threshold. Based on the IRT formula:

$$
\text { reliability } (\theta) = 1 - S E (\theta) ^ {2} \tag {2},
$$

we investigated SE thresholds of 0.500, 0.447, 0.387, 0.316 and 0.224, corresponding to target reliability levels of 0.750, 0.800, 0.850, 0.900 and 0.950, respectively. These levels were chosen based on previous studies15,29.

# Item Bank: A Secure, Human-Calibrated Foundation

The validity of any CAT system hinges on a large, well-calibrated item bank that assesses medical knowledge. To minimize benchmark leakage risk and benchmark contamination issues12,13, we utilized a secure, non-public item bank sourced from China’s National Center for Health Professions Education Development, used for the Competency Test for Clinical Medicine Undergraduates (CTCMU), of which item bank consists of 2,815 high-quality MCQs across multiple subdomains, with item parameters calibrated using responses from 40,000+ examinees at their fourth or fifth year of medical school32.

Adopting MCQs in this study warrants explicit justification. While open-ended or free-response formats may better capture certain aspects of clinical reasoning, our use of MCQs is grounded in four interrelated practical and psychometric considerations: (1) the availability of a large-scale, nationally administered medical examination with rigorous human calibration; (2) the superior suitability of MCQs for precise item parameter estimation under IRT; (3) their established dominance in high-stakes medical assessments worldwide; and (4) empirical evidence that well-constructed MCQs can validly assess higher-order

cognitive competencies. Crucially, our adaptive framework is format-agnostic in principle— it requires only calibrated items on a common θ scale. MCQs were selected not as an ideal endpoint, but as the only currently available format that simultaneously satisfies scalability, psychometric rigor, and contamination resistance at the national level. To support this rationale, we summarize key evidence in Table 2.

We evaluated the appropriateness of key IRT assumptions on the human calibration dataset. Exploratory factor analysis (EFA) supported essential unidimensionality: the first and second eigenvalues were 25.30 and 3.35, respectively (ratio = 7.55), indicating a dominant general factor underlying item responses. Local independence was examined via residual correlations and LD statistics. No item pairs exhibited residual correlations exceeding |0.20|, and no item pairs showed LD statistics above |5|, suggesting minimal evidence of local dependence and that any potential inflation of reliability due to residual item dependencies is likely negligible. This large-scale human calibration provided stable, highly reliable item parameters (i.e.,  ?? and $\beta$ from IRT 2PL model), creating a solid psychometric foundation. Specifically, difficulty parameters were well-centered around the mean ability of the human reference cohort (M = -0.01, SD = 0.20), spanning a range from -1.11 to 1.44. This supports precise measurement around the ability range covered by the item bank. Discrimination parameters indicated high item quality $( M = 1 . 0 1 , S D = 0 . 0 8 )$ , with values ranging from 0.44 to 1.52.

These assumption checks pertain to the human calibration data that define the item bank parameters and the  ?? scale. For each LLM,  ?? is interpreted operationally as a proficiency index on this calibrated item bank under a standardized evaluation protocol, rather than as evidence of a human-like latent cognitive trait. Accordingly, the IRT assumptions support the validity of the calibrated item bank and  ?? scale for comparative benchmarking; they do not imply a human-like latent structure for LLMs.

# Evaluation Metrics

To comprehensively evaluate the performance of the CAT system, we employed a suite of metrics designed to quantify both measurement precision and cost-effectiveness across both study phases. All metrics reported in the Results section are defined as follows.

Bias: The average difference between the estimated and true ability values. An ideal system has a bias close to zero, indicating no systematic over- or underestimation. It is computed as follows:

$$
\text {Bias} = \frac {\sum_ {i = 1} ^ {N} \left(\widehat {\theta} _ {i} - \theta_ {i}\right)}{N} \tag {3},
$$

where $\widehat { \theta _ { \iota } }$ represents the estimated ability for examinee i, $\theta _ { i }$ is the true ability for examinee i, and  ?? is the number of examinees.

Root Mean Square Error (RMSE): The square root of the average squared difference between estimated and true ability, RMSE is a comprehensive measure of overall accuracy, penalizing large errors more heavily. It is computed as follows:

$$
\mathrm{RMSE} = \sqrt {\frac {1}{N} \sum_ {i = 1} ^ {N} \left(\widehat {\theta} _ {i} - \theta_ {i}\right) ^ {2}} \tag {4},
$$

Pearson Correlation (Cor): The correlation coefficient between the estimated and true ability vectors, with values closer to 1.0 indicating a better precision.

Average Test Length (ATL): The mean number of items administered per examinee to meet the stopping rule.

To quantify the cost-benefit of CAT, the following relative metrics were calculated using the full-bank assessment as the benchmark.

Test Length Reduction (TLR): This metric quantifies the percentage reduction in the number of administered items for a CAT condition relative to the full-bank assessment. It serves as a direct proxy for the gains in cost-effectiveness and the reduction in computational cost. A higher TLR value indicates greater cost-effectiveness. It is calculated as:

$$
T L R = \left(1 - \frac {A T L}{T T L}\right) \times 100 \% \tag{5},
$$

where ?????? is the length of the full item bank.

Bias Increase Rate (BIR): To assess the change in systematic error, we calculated the Bias Increase Rate. This metric quantifies the percentage reduction in the magnitude of the bias (the absolute bias) for a CAT condition relative to the full-bank baseline. A positive value indicates that the CAT condition has a smaller absolute bias (an improvement), while a negative value indicates a larger absolute bias (a worsening). Therefore, higher values are better. It is calculated as:

$$
BIR = \left(1 - \left| \frac {Bias_{condition}}{Bias_{full - bank}} \right|\right) \times 100\% \tag{6},
$$

$B i a s _ { c o n d i t i o n }$ and $B i a s _ { f u l l - b a n k }$ be the bias for a given CAT condition and the full-bank test, respectively.

RMSE Increase Rate (RIR): RMSE Increase Rate quantifies the percentage reduction in the magnitude of the RMSE for a CAT condition relative to the fullbank baseline. A positive value indicates that the CAT condition has a smaller absolute bias (an improvement), while a negative value indicates a larger absolute bias (a worsening). Therefore, higher values are better. It is calculated as:

$$
R I R = \left(1 - | \frac {R M S E _ {c o n d i t i o n}}{R M S E _ {f u l l - b a n k}} |\right) \times 100\% \tag{7},
$$

$R M S E _ { c o n d i t i o n }$ and $R M S E _ { f u l l - b a n k }$ be the RMSE for a given CAT condition and the fullbank test, respectively.

Correlation Loss Rate (CLR): Correlation Loss Rate quantifies the percentage loss in correlation between estimated ability and true ability of a CAT administration compared to the full-bank test. Lower values are better. It is calculated as:

$$
C L R = \left(1 - | \frac {C o r _ {c o n d i t i o n}}{C o r _ {f u l l - b a n k}} |\right) \times 100\% \tag{8},
$$

$C o r _ { c o n d i t i o n }$ and $C o r _ { f u l l - b a n k }$ be the Pearson Correlation for a given CAT condition and the full-bank test, respectively.

# Phase 1: Monte Carlo Simulation Design

The objective of the simulation phase was to systematically evaluate the performance and cost-effectiveness of our CAT system across a comprehensive range of ability levels and stopping rules, without the computational expense of running LLMs.

We simulated 3,600 examinees with true ability parameters  ?? drawn from a uniform distribution, spanning 36 discrete ability levels from -3.5 to +3.5 at intervals of 0.2. Each ability level was replicated 100 times. This uniform sampling, as opposed to a normal distribution, provides a more stringent test of the CAT algorithm’s robustness across the entire ability spectrum15,29,33. For each simulated examinee, we generated responses based on the 2PL model and the known item parameters. Each examinee was assessed under 12 stopping rule conditions (7 fixed-length, 5 variable-length) and 2 item selection methods (RS and MFI). All simulations were conducted using the catR package in $\mathbb { R } ^ { 3 4 }$ .

# Phase 2: Empirical Evaluation with LLMs

To ensure robust generalizability of our findings, we evaluated a diverse cohort of 38 LLMs. This included both proprietary API-based models (e.g., GPT-4, Claude-4-Sonnet-Thinking) and open-source models (e.g., Qwen series and MedGemma), spanning a wide range of scales (from 0.5B to over 120B parameters) and specializations (general-purpose and medical-domain). Each model underwent two distinct evaluations: (1) Full-Bank Assessment $( \theta _ { F u l l } )$ : Each model was evaluated on the entire item bank to establish a highfidelity ground truth ability estimate via EAP estimation; (2) CAT Assessment $( \theta _ { C A T } )$ : Based on the optimal rule identified in Phase 1, each model underwent a separate CAT administration. The CAT was configured with random item initialization.

We accessed the LLMs through their publicly available API platforms, while for open-source models, we used either API access or local deployment to generate responses. The temperature parameter was fixed at 0.0 to ensure deterministic outputs. The top-p value was set to 1.0 to allow sampling from the full probability distribution without truncation. Recognizing the significant influence of prompt engineering on the outputs of generative models, we standardized the input format across all datasets. A detailed list of all evaluated models with their specifications, along with the prompt and illustrative examples of questions and corresponding LLM responses, is provided in Supplementary Table 1 and

# Supplementary Note 4.

For the empirical evaluation, we focused on two primary analyses: (1) Measurement Fidelity: We assessed the agreement between the full-bank and CAT assessments by calculating: (a) Pearson correlation Cor between $\theta _ { F u l l }$ and $\theta _ { C A T } ;$ ; (b) Spearman’s rank

correlation  ?? between the resulting model rankings; (2) Cost-effectiveness Gains from costeffectiveness perspective: We quantified the practical resource savings by computing the TLR, total token consumption, and total wall-clock time required for the CAT evaluation compared to the full-bank baseline.

In addition, to examine the content validity of the proposed CAT framework— namely, whether it meaningfully reflects LLMs’ underlying medical knowledge rather than exploiting heuristics specific to multiple-choice formats—we conducted a supplementary validation using the Medical Knowledge subset (141 items) of the LLMEval-Med benchmark19. This subset consists of open-ended question-answering tasks derived from realworld electronic health records, requiring free-text responses rather than option selection. By evaluating the same cohort of models on this independent, open-ended benchmark, we aimed to assess the extent to which CAT-derived ability estimates correspond to performance on authentic clinical reasoning tasks beyond structured MCQs. Detailed protocols for this validation are provided in Supplementary Note 1.

This study did not involve human participants, animals, or patient data. Ethical approval and informed consent were therefore not required. Testing was conducted on LLMs in accordance with their respective API terms and licenses.

# Declaration Statements

# Data Availability

The datasets analyzed during the current study are not publicly available due to confidentiality agreements but are available from the corresponding author upon reasonable request.

# Code Availability

The code for the computerized adaptive testing system developed in this study is available at https://github.com/zjiang4/LLM-CAT.

# Acknowledgements

This work was supported by the National Natural Science Foundation of China (Grant No. 72474004) and Peking University Health Science Center (Grant No. BMU2021YJ010).

# Author Contributions

T.Z. and Z.J. contributed equally to this work. T.Z. conducted the simulation and empirical studies and drafted the manuscript. Z.J. conceived the study, developed the CAT program, and contributed to manuscript writing and revision. J.L. performed model evaluation and contributed to manuscript writing. S.F. contributed to manuscript writing. All authors reviewed and approved the final manuscript.

# Competing Interests

The authors declare no competing financial or non-financial interests.

# References

1. Park, Y. J., Pillai, A., Deng, J. et al. Assessing the research landscape and clinical utility of large language models: a scoping review. BMC Med. Inform. Decis. Mak. 24, 72 (2024). https://doi.org/10.1186/s12911-024-02459-6   
2. Jin, D. et al. What disease does this patient have? A large-scale open domain question answering dataset from medical exams. Preprint at https://doi.org/10.48550/arXiv.2009.13081 (2020).   
3. Hendrycks, D. et al. Measuring massive multitask language understanding. Proc. Int. Conf. Learn. Represent. (2021).   
4. Cai, Y., Wang, L., Wang, Y., de Melo, G. et al. MedBench: a large-scale Chinese benchmark for evaluating medical large language models. Proc. AAAI Conf. Artif. Intell. 38, 17709–17717 (2024). https://doi.org/10.1609/aaai.v38i16.29723   
5. Zeng, D., Qin, Y., Sheng, B. & Wong, T. Y. DeepSeek’s “low-cost” adoption across China’s hospital systems: too fast, too soon? JAMA 333, 1866–1869 (2025). https://doi.org/10.1001/jama.2025.6571   
6. Bommasani, R., Liang, P. & Lee, T. Holistic evaluation of language models. Ann. N. Y. Acad. Sci. 1525, 140–146 (2023). https://doi.org/10.1111/nyas.15007   
7. Hugging Face. Open LLM leaderboard. https://huggingface.co/spaces/HuggingFaceH4/open\_llm\_leaderboard (accessed 2023).

8. Srivastava, A. et al. Beyond the imitation game: quantifying and extrapolating the capabilities of language models. Preprint at https://doi.org/10.48550/arXiv.2206.04615 (2023).   
9. Pal, A., Umapathi, L. K. & Sankarasubbu, M. MedMCQA: a large-scale multi-subject multi-choice dataset for medical domain question answering. Proc. Mach. Learn. Res. 174, 248–260 (2022).   
10. Pal, A., Umapathi, L. K. & Sankarasubbu, M. Med-HALT: medical domain hallucination (2023).   
11. Singhal, K. et al. Large language models encode clinical knowledge. Nature 620, 172– 180 (2023).   
12. Ye, H., Jin, J., Xie, Y., Zhang, X. & Song, G. Large language model psychometrics: a systematic review of evaluation, validation, and enhancement. Preprint at https://doi.org/10.48550/arXiv.2505.08245 (2025).   
13. Zhuang, Y. et al. Position: AI evaluation should learn from how we test humans. Proc. Mach. Learn. Res. 267, 82483–82508 (2025).   
14. Gyamfi, A. & Acquaye, R. Parameters and models of item response theory (IRT): a review of literature. Acta Educ. Gen. 13, 68–78 (2023).   
15. Xu, L., Jiang, Z., Han, Y., Liang, H. & Ouyang, J. Developing computerized adaptive testing for a national health professionals exam: an attempt from psychometric simulations. Perspect. Med. Educ. 12, 462–471 (2023).

16. Polo, F. M. et al. tinyBenchmarks: evaluating LLMs with fewer examples. Preprint at https://doi.org/10.48550/arXiv.2402.14992 (2024).   
17. Liu, Q. et al. Survey of computerized adaptive testing: a machine learning perspective. Preprint at https://doi.org/10.48550/arXiv.2404.00712 (2024).   
18. Gilson, A. et al. How does ChatGPT perform on the United States Medical Licensing Examination (USMLE)? The implications of large language models for medical education and knowledge assessment. JMIR Med. Educ. 9, e45312 (2023).   
19. Zhang, M. et al. LLMEval-Med: a real-world clinical benchmark for medical LLMs with physician validation. Findings Assoc. Comput. Linguist. EMNLP 4888–4914 (2025). https://doi.org/10.18653/v1/2025.findings-emnlp.263   
20. Griot, M., Vanderdonckt, J. & Yuksel, D. Implementation of large language models in electronic health records. PLOS Digit. Health 4, e0001141 (2025).   
21. Gu, Y. et al. The illusion of readiness in health AI. Preprint at https://doi.org/10.48550/arXiv.2509.18234 (2025).   
22. Griot, M., Vanderdonckt, J., Yuksel, D. & Hemptinne, C. Pattern recognition or medical knowledge? The problem with multiple-choice questions in medicine. Proc. Annu. Meet. Assoc. Comput. Linguist. 5321–5341 (2025). https://doi.org/10.18653/v1/2025.acllong.266   
23. Bedi, S. et al. Testing and evaluation of health care applications of large language models. JAMA 333, 319–328 (2025).

24. Embretson, S. E. & Reise, S. P. Item response theory for psychologists. (Lawrence Erlbaum Associates, 2000).   
25. Hambleton, R. K. & Swaminathan, H. Estimation of ability. in Item response theory: principles and applications 85–106 (Springer, 1985).   
26. Mullis, I. V. S., Martin, M. O., Kennedy, A. M., Trong, K. L. & Sainsbury, M. PIRLS 2011 assessment framework. (TIMSS & PIRLS International Study Center, 2009).   
27. OECD. PISA 2022 technical report. https://www.oecd.org/en/publications/pisa-2022- technical-report\_01820d6d-en.html (2024).   
28. van der Linden, W. J. & Glas, C. A. W. Capitalization on item calibration error in adaptive testing. Appl. Meas. Educ. 13, 35–53 (2000).   
29. Wu, Y., Cai, Y. & Tu, D. A computerized adaptive testing advancing the measurement of subjective well-being. J. Pac. Rim Psychol. 13, e6 (2019).   
30. Bock, R. D. & Mislevy, R. J. Adaptive EAP estimation of ability in a microcomputer environment. Appl. Psychol. Meas. 6, 431–444 (1982).   
31. Chang, H.-H. Psychometrics behind computerized adaptive testing. Psychometrika 80, 1– 20 (2015).   
32. Zheng, T., Liu, J., Feng, S. & Jiang, Z. Fine-grained evaluation of large language models in medicine using non-parametric cognitive diagnostic modeling. Sci. Rep. 16, 6460 (2026).   
33. Magis, D. Efficient standard error formulas of ability estimators with dichotomous item response models. Psychometrika 81, 184–200 (2016).

34. Magis, D. & Raîche, G. CatR: an R package for computerized adaptive testing. Appl. Psychol. Meas. 35, 576–577 (2011).   
35. Coderre, S. P., Harasym, P., Mandin, H. & Fick, G. The impact of two multiple-choice question formats on the problem-solving strategies used by novices and experts. BMC Med. Educ. 4, 23 (2004).   
36. Heist, B. S., Gonzalo, J. D., Durning, S., Torre, D. & Elnicki, D. M. Exploring clinical reasoning strategies and test-taking behaviors during clinical vignette style multiplechoice examinations: a mixed methods study. J. Grad. Med. Educ. 6, 709–714 (2014).   
37. Surry, L. T., Torre, D. & Durning, S. J. Exploring examinee behaviours as validity evidence for multiple-choice question examinations. Med. Educ. 51, 1075–1085 (2017).

Figures   
![](images/22eca6c460f1f9b8a58972cfd832c834b83ce1906f96b3d6c6d94ecd40b8bddc.jpg)  
Strategy MFIRandom Full Bank   
Stopping Rule

Fig. 1 | Performance Comparison of CAT from the Simulation Study

Each panel displays a key performance metric for various stopping rules and item selection methods compared to the full item bank. Metrics shown are (A) Bias, (B) Root Mean Square Error (RMSE), (C) Pearson Correlation with true ability, and (D) Mean Test Length.

![](images/8442457d9612c41b75c08878cbf1f31b41c3a2cc4b66b0069b65594740d47ba0.jpg)

<details>
<summary>scatter</summary>

(A)
| Stopping Rule | Bias Increase Rate (%) | Test Length Reduction (%) | Composite Score | SE Value |
| :--- | :--- | :--- | :--- | :--- |
| Length_100 | -600 | 93 | -1 | 0 |
| Length_300 | -420 | 90 | -1 | 0 |
| Length_150 | -180 | 92 | -1 | 0 |
| Length_50 | -50 | 94 | -1 | 0 |
| Length_200 | -50 | 91 | -1 | 0 |
| Length_500 | -180 | 87 | -1 | 0 |
| Length_100 | 50 | 93 | -1 | 0 |
| Length_300 | -420 | 93 | -1 | 0 |
| Length_500 | -180 | 93 | -1 | 0 |
| Length_200 | -50 | 92 | -1 | 0 |
| Length_500 | -180 | 93 | -1 | 0 |
| Length_150 | -180 | 93 | -1 | 0 |
| Length_300 | -420 | 93 | -1 | 0 |
| Length_100 | 50 | 93 | -1 | 0 |
| Length_300 | -420 | 93 | -1 | 0 |
| Length_150 | -180 | 93 | -1 | 0 |
| Length_500 | -180 | 93 | -1 | 0 |
| Length_200 | -50 | 93 | -1 | 0 |
| Length_500 | -180 | 93 | -1 | 0 |
| Length_150 | -180 | 93 | -1 | 0 |
| Length_300 | -420 | 93 | -1 | 0 |
| Length_500 | -180 | 93 | -1 | 0 |
| Length_200 | -50 | 93 | -1 | 0 |
| Length_500 | -180 | 93 | -1 | 0 |
| Length_150 | -180 | 93 | -1 | 0 |
|
| Length_300 | -420 | 93 | -1 | 0 |
| Length_150 | -180 | 93 | -1 | 0 |
| Length_500 | -180 | 93 | -1 | 0 |
| Length_200 | -50 | 93 | -1 | 0 |
| Length_500 | -180 |<fcel>-94.5% (with SE=0.447) indicated by the red line, suggesting a negative bias for the first step. The chart displays a scatter plot with error bars and a shaded confidence band around the trend line. <|caption_end|>
<|content_start|>| Stopping Rule / Composite Score / SE Value |
|---|
| Length_150: SE<0.224, Length_50: SE<0.316, Length_200: SE<0.5, Length_50: SE<0.387 |
| Length_300: SE<0.224, Length_50: SE<0.316, Length_200: SE<0.387 |
| Length_150: SE<0.224, Length_50: SE<0.316, Length_200: SE<0.387 |
| Length_300: SE<0.224, Length_50: SE<0.316, Length_200: SE<0.387 |
| Length_150: SE<0.224, Length_50: SE<0.316, Length_200: SE<0.387 |
| Length_50: SE<0.447, Length_50: SE<1. |
| Length_50: SE<1. |
| Length_50: SE<1. |
| Length_50: SE<1. |
| Length_50: SE<1. |
| Length_50: SE<1. |
| Length_50: SE<1. |
| Length_50: SE<1. |
| Length_50: SE<1. |
| Length_50: SE<1. |
| Longer than zero (SE=1) or zero (SE=2) |
| Longer than zero (SE=2) or zero (SE=3) |
| Longer than zero (SE=3) or zero (SE=4) |
| Longer than zero (SE=4) or zero (SE=5) |
| Longer than zero (SE=5) or zero (SE=6) |
| Longer than zero (SE=6) or zero (SE=7) |
| Longer than zero (SE=7) or zero (SE=8) |
| Longer than zero (SE=8) or zero (SE=9) |
| Longer than zero (SE=9) or zero (SE=1.)
</details>

![](images/e2f31c49ede7d6cdcea56350b954d1803de1d829bca811af7a02c6e82115cc3f.jpg)

![](images/741d7250688f5875a4447b2a11025f780f37f07a41042f1cdad4ffcac75e35b5.jpg)  
Fig. 2 | Performance-Cost Trade-off Plots   
(A) Test Length Reduction vs. Bias Increase; (B) Test Length Reduction vs. RMSE Increase; (C) Test Length Reduction vs. Correlation Loss.

![](images/c6c1fad84aef1887d9383ba72b8dafb5b00d57e452a638150473ab0040fe477e.jpg)

<details>
<summary>bar</summary>

| Model | Full Test | CAT |
|---|---|---|
| ol | 2.3 | 2.5 |
| gemini-pro | 2.3 | 2.4 |
| gemini-2.5-pro | 2.2 | 2.4 |
| deeppack-1-0528 | 2.0 | 2.3 |
| claade-4-somee-thinking | 1.9 | 2.2 |
| gemini-2.5-flash | 1.9 | 2.1 |
| gpe-osu-120b | 1.8 | 1.9 |
| min/max-mi | 1.7 | 1.8 |
| gpt-4o | 1.7 | 1.7 |
| glm-4.4-air | 1.7 | 1.6 |
| qwen1-30b-a3b | 1.6 | 1.6 |
| ol-mini | 1.6 | 1.5 |
| kima-42 | 1.6 | 1.5 |
| gemini-2.6-flash | 1.6 | 1.5 |
| gpt-osu-20b | 1.4 | 1.4 |
| gpt-4 | 1.3 | 1.3 |
| glm-3-turbo | 1.0 | 1.0 |
| yi-lighturing | 1.0 | 1.0 |
| yi-spark | 1.0 | 0.9 |
| qwen2.5-72b-instruct | 1.0 | 0.9 |
| qwen-max | 1.0 | 0.8 |
| yi-medium | 0.9 | 0.7 |
| hayan-e-standard | 0.8 | 0.7 |
| qwen2.5-72b-instruct | 0.8 | 0.7 |
| gpt-4o-mini | 0.8 | 0.6 |
| glm-4.4-1v-9b-thinking | 0.8 | 0.6 |
| glm-4-air | 0.8 | 0.5 |
| medgemini-27b | 0.7 | 0.5 |
| qwen2.5-14b-instruct | 0.6 | 0.5 |
| phi-4 | 0.6 | 0.5 |
| glm-4 | 0.5 | 0.5 |
| gpt-3-turbo | 0.3 | -0.2 |
| interm2-20b | 0.2 | -0.3 |
| qwen2.5-7b-instruct | 0.1 | -0.4 |
| qwen2.5-7b-instruct | -0.1 | -0.5 |
| interm2-7b | -0.2 | -0.6 |
| qwen2.5-1.5b-instruct | -0.5 | -0.8 |
| qwen2.5-6b-instruct | -0.8 | -1.0 |
</details>

Fig. 3 | Comparison of LLM Ability Estimates from Full-Bank and CAT Assessments

![](images/60deb4ec8d31f1a65750ced05bbaa082b9af24b024457847613de7ded2fb0604.jpg)

<details>
<summary>scatter</summary>

| Method        | Pearson r | Spearman q | RMSE   | Bias    |
| ------------- | --------- | ---------- | ------ | ------- |
| CAT Theta     | 0.988     | 1.000      | 0.150  | -0.033  |
| Random Theta  | 0.998     | 0.995      | 0.174  | -0.130  |
</details>

Fig. 4 | Comparison of Ability Estimates (??) and Methodological Validity

(A) Average Item Length Comparison

↓Item Reduction: 98.7%

![](images/5c518708f1bc30b66be65c81821b1af5ef8113072f359497497aef20092fe6b8.jpg)

<details>
<summary>bar</summary>

| Category | Number of Items |
| :--- | :--- |
| Full Test | 2815 |
| CAT Test | 37 |
</details>

(B) Average Token Consumption Comparison   
↓ Token Reduction: 98.3%

![](images/8c9088cb945e17ee7bbd0edf5fe3f5c7cd0afc970db50f56b74c50f487df347f.jpg)

<details>
<summary>bar</summary>

| Category | Token Count |
| :--- | :--- |
| Full Test | 1,767,146.237 |
| CAT Test | 30,727.737 |
</details>

(C) Average Time Consumption Comparison   
↓ Time Reduction: 98.0%

![](images/06797dffa09dad94ae2883aa1f60c47b690a34ad86678ee78537da6e37e5e922.jpg)

<details>
<summary>bar</summary>

| Test Type | Time (seconds) |
| :--- | :--- |
| Full Test | 24,672.726 |
| CAT Test | 505.358 |
</details>

Fig. 5 | Cost-Effectiveness Gains Achieved by the CAT Protocol

# CAT for LLM Evaluation

AvisualrepresentationoftheComputerizedAdaptiveTestingprocessforevaluatingLargeLanguageModels

CAT Process Flowchart   
![](images/efe4e61990be532bf13c7cca1e8ca00029d94ccb09f0e98d2db4a5925e6f3506.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["Start CAT Session\nInitialize LLM Ability Estimate (θ) Prior"] --> B["Select Optimal Item\nBased on Current θ & MFI Criterion"]
    B --> C["Administer Item to LLM\nRecord Response & Token Usage"]
    C --> D["Update LLM Ability Estimate (θ)\nUsing EAP Estimation and Response History"]
    D -->|Yes| E{Stopping Rule Met?\nSE(θ) < Threshold\norMax Items Reached}
    E -->|No| B
    E -->|Yes| F["Final Ability Estimate (θcat) Recorded\nSession Terminates"]
```
</details>

Process Explanation   
![](images/12a04e94e7a56f5d0f4a614e576234747d2e3b6e4f10231b5aae622ec05727d1.jpg)

InitializeSession

TheCATsessionbegins bysetting aninitial ability estimate(0)for theLLM,often based onprior knowledge or a default value.

![](images/3a681a6eadaf83c008f19361e429e6b5fe4c60783ee080a7fd9a295e6f5caa88.jpg)

Thealgorithmselectstheoptimalitemfrom thebank using Maximum Fisher Information(MFI)criterion basedon the current 0 estimate.

![](images/051ac3edc30e9641789d00b8471f6cf0492ec52aabf30dc24c102d63dc2bdf4a.jpg)

AdministerItem

Theselected item ispresented to the LLM, andtheresponse is recorded along with token usage metrics.

![](images/2c91618244e92901e820fa4020957389cf7f75e5e70d08f37fa520dc021145ee.jpg)

TheLLM'sability estimate(0) is updated using Expected APosteriori(EAP) estimation based on the response history.

![](images/a4407329bfd57ab5a4bbbc52bf4a4164f9bd4f8701a4841279e31839f700c838.jpg)

Check Stopping Rule

The system checks if a stopping criterion is met(e.g.,SE(0)<threshold ormaximum items reached).

![](images/7d7462c5ca479549bb6c71e438066592854f4464a97c9735cba491446192c3c1.jpg)

FinalizeAssessment

Once stopping criteria are met,the final abilityestimate(0c)isrecordedand the session terminates.

Fig. 6 | Schematic illustration of the CAT process cycle

# Tables

Table 1 | Detailed Results for Each of the 38 LLMs. 

<table><tr><td rowspan="2">Model</td><td colspan="4">Full item bank (2815 items)</td><td colspan="5">CAT</td></tr><tr><td>The ta</td><td>Accuracy</td><td>Total Tokens</td><td>Total Time(s)</td><td>Test Length</td><td>The ta</td><td>Accuracy</td><td>Total Tokens</td><td>Total Time(s)</td></tr><tr><td>o1</td><td>2.25</td><td>90.69%</td><td>2262040</td><td>21948.43</td><td>73</td><td>2.42</td><td>90.41%</td><td>75008</td><td>790.05</td></tr><tr><td>gemini-pro</td><td>2.24</td><td>90.66%</td><td>4199151</td><td>43261.89</td><td>69</td><td>2.36</td><td>89.86%</td><td>107350</td><td>1043.98</td></tr><tr><td>gemini-2.5-pro</td><td>2.17</td><td>90.05%</td><td>4150473</td><td>41674.90</td><td>70</td><td>2.34</td><td>87.14%</td><td>108122</td><td>1116.99</td></tr><tr><td>deepseek-r1</td><td>2.00</td><td>88.41%</td><td>4623837</td><td>127313.89</td><td>59</td><td>2.25</td><td>89.83%</td><td>107159</td><td>3241.27</td></tr><tr><td>claude-4-sonnet-thinking</td><td>1.91</td><td>87.46%</td><td>2012822</td><td>47918.66</td><td>54</td><td>2.17</td><td>85.19%</td><td>39635</td><td>1068.06</td></tr><tr><td>gemini-2.5-flash</td><td>1.91</td><td>87.35%</td><td>3786735</td><td>23407.74</td><td>55</td><td>2.09</td><td>89.09%</td><td>68188</td><td>429.80</td></tr><tr><td>gpt-oss-120b</td><td>1.82</td><td>86.32%</td><td>1624119</td><td>26510.19</td><td>50</td><td>1.97</td><td>80.00%</td><td>39114</td><td>932.48</td></tr><tr><td>minimax-m1</td><td>1.75</td><td>85.58%</td><td>7131754</td><td>316596.65</td><td>48</td><td>1.83</td><td>75.00%</td><td>133680</td><td>6566.40</td></tr><tr><td>gpt-4o</td><td>1.75</td><td>85.47%</td><td>726135</td><td>2664.20</td><td>52</td><td>1.70</td><td>86.54%</td><td>13003</td><td>48.47</td></tr><tr><td>glm-4.5-air</td><td>1.73</td><td>85.33%</td><td>5246139</td><td>112054.24</td><td>49</td><td>1.57</td><td>83.67%</td><td>94582</td><td>1756.69</td></tr><tr><td>qwen3-30b-a3b</td><td>1.56</td><td>82.91%</td><td>6190960</td><td>48662.88</td><td>45</td><td>1.55</td><td>75.56%</td><td>111964</td><td>886.19</td></tr><tr><td>o1-mini</td><td>1.53</td><td>82.63%</td><td>2010210</td><td>11702.52</td><td>42</td><td>1.43</td><td>88.10%</td><td>30748</td><td>158.63</td></tr><tr><td>kimi-k2</td><td>1.50</td><td>82.24%</td><td>777343</td><td>6241.36</td><td>41</td><td>1.43</td><td>75.61%</td><td>10809</td><td>101.51</td></tr><tr><td>gemini-2.0-flash</td><td>1.49</td><td>81.99%</td><td>755259</td><td>2555.54</td><td>41</td><td>1.43</td><td>75.61%</td><td>10811</td><td>36.51</td></tr><tr><td>gpt-oss-20b</td><td>1.33</td><td>79.57%</td><td>1868072</td><td>9763.62</td><td>37</td><td>1.37</td><td>78.38%</td><td>27882</td><td>138.60</td></tr><tr><td>gpt-4</td><td>1.29</td><td>78.72%</td><td>734656</td><td>6520.99</td><td>38</td><td>1.31</td><td>78.95%</td><td>9688</td><td>65.76</td></tr><tr><td>glm-3-turbo</td><td>0.99</td><td>73.18%</td><td>740403</td><td>2842.69</td><td>30</td><td>1.03</td><td>73.33%</td><td>7693</td><td>32.33</td></tr><tr><td>yi-lightning</td><td>0.98</td><td>72.93%</td><td>861252</td><td>3906.47</td><td>30</td><td>1.00</td><td>73.33%</td><td>9045</td><td>40.46</td></tr><tr><td>yi-spark</td><td>0.98</td><td>72.86%</td><td>861252</td><td>3763.33</td><td>30</td><td>0.85</td><td>63.33%</td><td>9045</td><td>43.31</td></tr><tr><td>qwen2.5-72b-instruct</td><td>0.97</td><td>72.82%</td><td>756202</td><td>2008.90</td><td>32</td><td>0.84</td><td>56.25%</td><td>8448</td><td>13.64</td></tr><tr><td>qwen-max</td><td>0.97</td><td>72.82%</td><td>756063</td><td>1233.18</td><td>31</td><td>0.73</td><td>64.52%</td><td>8076</td><td>22.05</td></tr><tr><td>yi-medium</td><td>0.93</td><td>72.18%</td><td>861252</td><td>4138.59</td><td>29</td><td>0.66</td><td>68.97%</td><td>8521</td><td>47.81</td></tr><tr><td>hunyuan-standard</td><td>0.81</td><td>69.95%</td><td>775802</td><td>4237.40</td><td>28</td><td>0.65</td><td>57.14%</td><td>7473</td><td>43.50</td></tr><tr><td>qwen2.5-32b-instruct</td><td>0.80</td><td>69.45%</td><td>756063</td><td>1403.71</td><td>28</td><td>0.63</td><td>60.71%</td><td>7321</td><td>13.82</td></tr><tr><td>gpt-4o-mini</td><td>0.74</td><td>68.24%</td><td>726085</td><td>2151.43</td><td>27</td><td>0.58</td><td>66.67%</td><td>6909</td><td>20.01</td></tr><tr><td>glm-4.1v-9b-thinking</td><td>0.74</td><td>68.17%</td><td>2774268</td><td>21472.27</td><td>27</td><td>0.57</td><td>62.96%</td><td>23438</td><td>178.56</td></tr><tr><td>glm-4-air</td><td>0.71</td><td>67.71%</td><td>734857</td><td>3007.70</td><td>28</td><td>0.47</td><td>53.57%</td><td>7257</td><td>36.32</td></tr><tr><td>medgemma-27b</td><td>0.70</td><td>67.28%</td><td>784768</td><td>6574.93</td><td>26</td><td>0.45</td><td>57.69%</td><td>7043</td><td>60.00</td></tr><tr><td>qwen2.5-14b-instruct</td><td>0.55</td><td>63.87%</td><td>756063</td><td>1531.09</td><td>25</td><td>0.43</td><td>72.00%</td><td>6706</td><td>13.36</td></tr><tr><td>phi-4</td><td>0.54</td><td>63.80%</td><td>761525</td><td>5351.81</td><td>26</td><td>0.42</td><td>65.38%</td><td>7025</td><td>43.18</td></tr><tr><td>glm-4</td><td>0.44</td><td>61.46%</td><td>734960</td><td>3154.80</td><td>24</td><td>0.41</td><td>62.50%</td><td>6272</td><td>26.29</td></tr><tr><td>gpt-3.5-turbo</td><td>0.25</td><td>56.70%</td><td>734447</td><td>2188.45</td><td>23</td><td>0.36</td><td>56.52%</td><td>6116</td><td>16.01</td></tr><tr><td>internlm2-20b</td><td>0.15</td><td>54.21%</td><td>795604</td><td>6220.29</td><td>23</td><td>0.35</td><td>60.87%</td><td>6568</td><td>50.98</td></tr><tr><td>qwen2.5-7b-instruct</td><td>0.10</td><td>53.00%</td><td>756063</td><td>2178.52</td><td>23</td><td>-0.10</td><td>43.48%</td><td>6383</td><td>19.07</td></tr><tr><td>qwen2.5-3b-instruct</td><td>-0.18</td><td>46.11%</td><td>756063</td><td>1404.76</td><td>24</td><td>-0.24</td><td>62.50%</td><td>6716</td><td>11.44</td></tr><tr><td>internlm2-7b</td><td>-0.20</td><td>45.15%</td><td>856734</td><td>6762.02</td><td>24</td><td>-0.34</td><td>37.50%</td><td>7798</td><td>57.62</td></tr><tr><td>qwen2.5-1.5b-instruct</td><td>-0.60</td><td>35.45%</td><td>756063</td><td>1621.23</td><td>27</td><td>-0.60</td><td>25.93%</td><td>7623</td><td>15.73</td></tr><tr><td>qwen2.5-0.5b-instruct</td><td>-0.79</td><td>31.55%</td><td>756063</td><td>1612.30</td><td>29</td><td>-0.86</td><td>34.48%</td><td>8435</td><td>16.74</td></tr></table>

Table 2 | Rationale for Using MCQs as the Primary CAT Benchmark 

<table><tr><td>MethodologicalArgument</td><td>Supporting Evidence</td></tr><tr><td>Authoritative source with human calibration</td><td>To mitigate benchmark leakage and contamination risks, we employed a secure, non-public item bank sourced from China&#x27;s National Center for Health Professions Education Development. The bank contains 2,815 high-quality MCQs spanning multiple medical subdomains, with IRT-calibrated item parameters based on responses from 40,000+ senior medical students (4th/5th year)—providing the stable discrimination ( $\alpha$ ) and difficulty ( $\beta$ ) estimates required for CAT.</td></tr><tr><td>Psychometric suitability for adaptive testing</td><td>CAT depends on IRT-derived item information and requires reliable item parameter estimates. Dichotomously scored MCQs support objective scoring and statistically stable parameter estimation relative to rubric-scored open-ended responses, where scoring subjectivity and rater effects can introduce additional noise and threaten parameter stability. This reliability is critical for maintaining the validity of adaptive item selection and ability estimation.</td></tr><tr><td>Global standard in high-stakes medical assessment</td><td>All major licensing exams use MCQs as their primary format: USMLE Step 1/2CK (USA), PLAB 1 (UK), MCCQE (Canada), AMC CAT (Australia), and China&#x27;s National Competency Test for Clinical Medicine Undergraduates. Leading medical LLM benchmarks also rely on MCQs: MedQA $^{2}$ , MMLU-Med $^{3}$ , MedMCQA $^{9}$ , and MedBench $^{4}$ .</td></tr><tr><td>Capability to assess higher-order cognition when well-designed</td><td>Well-designed MCQs can validly assess higher-order clinical reasoning $^{35}$ . Prior research indicates that when responding to high-quality clinical vignette-based MCQs, examinees engage cognitive processes equivalent to those involved in authentic clinical reasoning $^{36,37}$ .</td></tr><tr><td>Framework is extensible beyond MCQs</td><td>Our CAT protocol depends only on calibrated item parameters—not response format. In principle, it could be applied to any scored item type (e.g., short answer, script concordance) once a sufficiently large, human-calibrated bank becomes available. We demonstrate this generality via construct validity testing on LLMEval-Med&#x27;s clinical scenario subset (Supplementary Note 1).</td></tr></table>