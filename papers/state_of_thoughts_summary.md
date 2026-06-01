# STATe-of-Thoughts: Structured Action Templates for Tree-of-Thoughts

**Authors:** Zachary E. Bamberger, Till R. Saenger, Gilad Morad, Ofra Amir, Brandon M. Stewart, Amir Feder
**Venue:** arXiv preprint (submitted 2026; pending patent application)
**DOI / arXiv:** arXiv:2602.14265v2 [cs.CL], 30 Mar 2026

---

## 1. Research Question

Can replacing stochastic temperature-based sampling in Tree-of-Thoughts (ToT) with discrete, interpretable *action templates* improve both output diversity and quality in inference-time compute (ITC) frameworks? And can the resulting logged action sequences be used to (a) explain which reasoning patterns drive output quality, and (b) guide targeted generation toward high-quality, previously unexplored regions of the action space?

This matters because standard ITC methods — Best-of-N, Chain-of-Thought, Tree-of-Thoughts — rely on temperature sampling to diversify outputs, but this yields semantically homogeneous candidates because it operates at the token level. Decisions about *what* to say remain implicit in the decoding process, limiting interpretability and control.

## 2. Audience

NLP/AI researchers working on inference-time compute, structured generation, and controllable text generation. Also relevant to computational social scientists using LLMs as experimental tools (e.g., studying persuasion), and practitioners needing auditable, diverse LLM outputs. The argument generation case study has a social science dimension: the paper uses STATe to study which rhetorical strategies drive argument quality.

## 3. Method

The paper introduces **STATe-of-Thoughts (STATe)**, an inference-time compute framework that replaces ToT's stochastic branching with structured, discrete action templates. The three-component architecture:

1. **Controller (C):** Selects up to *n* action templates from a fixed action space *A* at each reasoning step. Two implementations: (a) a *generative controller* that prompts an LLM to propose tool calls, and (b) a *reranker controller* that scores all possible action–argument combinations via a cross-encoder (query = current state, document = action description) and selects the top-*n* by relevance score. The controller can also emit a `FINISH` action to trigger early stopping.

2. **Generator (G):** For each selected action, executes the action template to obtain a `ReasoningIntervention` (internal reasoning guidance + prefix text). The guidance is injected into the LLM's assistant message via **assistant prefilling** (implemented with vLLM's `continue_final_message` mechanism). The prefix steers the surface form of the next generation step; the internal reasoning guides content. Intermediate steps are terminated with a `</step>` stop token; final answers with `</answer>`. Four synthesis modes (strict, faithful, restructured, conclusion) control how tightly the final output mirrors the reasoning trace.

3. **Evaluator (V_PRM and V_ORM):** Scores intermediate states (PRM) and final states (ORM) using either a generative LLM-as-a-Judge (with a multi-item rubric) or a reranker model (log P(yes) minus log P(no) → scalar in (0,1)). Beam search retains the top-*k* states at each layer.

The algorithm proceeds as: for each layer i, select actions from each frontier state → generate child states conditioned on actions → score with PRM → keep top-k → repeat until depth d or all branches finish → score remaining final states with ORM → return best.

STATe is built on the **DSPy** framework (Khattab et al., 2024) and requires open-source/self-hosted models because closed-source APIs (GPT, Claude, Gemini) do not expose assistant prefilling.

## 4. Data

**NoveltyBench experiment (Section 4.1):**
- NoveltyBench (Zhang et al., 2025c): curated 100-prompt set for creative writing, spanning four categories (randomness, factual knowledge with underspecified queries, creative writing, subjectivity). First 10 prompts used for development; 90 for final evaluation.
- 7 models from 4 families: Qwen3 (4B, 8B, 30B), Gemma-3 (4B, 27B), Nemotron-3 (30B), Ministral-3 (14B).
- 8 responses per prompt per method; 10 random seeds per configuration; 3 temperature regimes (T = 0.5, 0.7, 1.0 for most models; T = 0.1, 0.3, 0.5 for Ministral-3).
- Action space: 5 personality traits (Big Five) × 5 target audiences (age demographics) = 25 action combinations per step.

**Argument generation case study (Section 4.2):**
- 5 debate topics (plastic pollution, social media restriction, UBI, standardized testing, meat tax), each with a corresponding LLM judge (GPT-5-mini × 3, Gemini-3.1-Flash-Lite, Claude Haiku 4.5).
- Model: Qwen3-30B-A3B-Instruct.
- For controllability (Section 4.2.1): 1,000 arguments on a fixed topic; evaluated by GPT-5-mini with 13 boolean checks per argument.
- For predictability (Section 4.2.2): 5,000 arguments per topic per synthesis mode, from 20 trees (d=3, n=100, k=250), 50,000 random pairwise comparisons for Bradley-Terry scoring.
- For targeted exploration (Section 4.2.3): top-50 unseen trajectories per synthesis mode, 5 samples each = 250 targeted arguments; 5,000 random pairwise comparisons per baseline.

## 5. Statistical Methods

**Diversity metric (NoveltyBench):** Mean Distinct_k — number of functional equivalence classes across *k* responses, measured by clustering with a fine-tuned DeBERTa embedding model. Quality: LLM-as-a-Judge score per response. Utility: cumulative quality gain from sequentially inspecting *k* responses, with zero gain for responses redundant with earlier ones.

**Argument quality ranking:** Bradley-Terry model (Bradley & Terry, 1952) fitted to pairwise LLM-judge comparisons; scores standardized and used as regression outcome.

**Attribution models (predictability experiment):**
- M0 (length only): OLS regression on argument length (characters).
- M1a–c (presence models): binary indicators for whether each action type appeared in the trajectory (structure only, content only, or both); OLS.
- M2 (sequential model): adds position features (which action at which step), within-step content-structure interactions, and consecutive action bigrams across steps; fitted with **LASSO** (Tibshirani, 1996) with α selected by line search and 10-fold cross-validation to handle high-dimensional, sparse feature space.
- All models include argument length as a baseline feature; M2's feature space strictly contains M1's features, enabling direct comparison.
- Evaluation: bootstrap 95% confidence intervals (1,000 resamples) on held-out test set (40% of data).

**Targeted exploration:** Length-matched evaluation sets (greedy pairing within ±5 characters), 5,000 random pairwise comparisons per baseline, Bradley-Terry win rates.

**Beam search complexity:** Depth *d*, branching factor *n*, beam width *k*. Under pruning, logical cost grows linearly in depth and beam width: N ≤ n(1 + (d−1)k) per component. Batched vLLM calls: at most *d* passes for the controller, *d+1* for generator and evaluator.

## 6. Findings

**NoveltyBench — Diversity and Quality (Qwen3-30B; Table 1):**
- STATe diversity: 4.24 / 4.57 / 4.94 at T=0.5/0.7/1.0; best non-STATe baseline (CoT w/ Action Space): 2.98 / 3.33 / 3.76 → **+42% / +37% / +31%**
- STATe quality: 3.36 / 3.52 / 3.73; best baseline: 2.59 / 2.90 / 3.23 → **+30% / +21% / +16%**
- Results generalize across all 7 models: STATe achieves highest diversity and quality in every model × temperature combination (Tables 5 and 6).
- Qwen3-30B-a3b with STATe comes closest to human performance on NoveltyBench (human diversity 5.58, quality 4.37).
- ToT and action-space-augmented baselines (CoT w/ Actions, ToT w/ Actions) consistently trail STATe, confirming that prefix-based enforcement — not mere presence of actions in context — drives diversity.

**Controllability (1,000 arguments on plastic pollution; Table 2):**
- Step structure adherence: **99.7%** (prefix mechanism near-perfectly controls discourse structure)
- Step subtopic adherence: **87.8%** (text-guidance mechanism, lower but strong)
- Final output structure: 96.2%; final subtopic: 93.5%; order preservation: 87.9%
- **Overall (all 13 checks): 93.8%**

**Predictability of argument quality from action sequences (Figure 3 / Table 10):**
- M2 (sequential) substantially outperforms presence-only M1a–c across all 5 topics and 3 judges, confirming that temporal ordering of controller decisions carries predictive information beyond action presence.
- Best M2 R²: **0.802** (Standardized Testing, strict synthesis, Gemini-3.1-Flash-Lite judge) vs M1c R² 0.681.
- R² ranges for M2 under strict synthesis: 0.726–0.802 across topics.
- LASSO selects position features, within-step interactions, and cross-step transition features, confirming sequential structure matters.

**Targeted trajectory exploration (Table 3 / Table 11, strict synthesis):**
- Win rate vs. random baseline: **78.7%** (N=354 length-matched pairs, 5,000 comparisons)
- Win rate vs. M1b topic-presence baseline: **63.3%**
- Win rate vs. original top 5%: **68.0%**
- Top-10 targeted arguments in length-matched ranking: 8/10; Top-100: 78/100
- Pattern: M2 generalizes to unobserved trajectories (the 10^6-trajectory space vs. ~5K training observations), identifying genuinely high-quality unexplored regions.

**Limitations:**
- Prefilling not available in closed-source APIs (GPT, Claude, Gemini) — open-source/self-hosted models required.
- Action–outcome analysis is associative (not causal); sequential confounding not addressed.
- Single-turn only; no external tool calls or multi-turn support.
- Synthesis mode gradient (strict → faithful → restructured) did not fully materialize in controllability: faithful unexpectedly underperformed restructured on some checks.

## 7. Contributions

1. **STATe framework:** First ITC method that replaces stochastic token-level sampling with discrete, human-readable action templates, making branching decisions interpretable and auditable. Every path through the STATe tree corresponds to a logged action sequence.
2. **Diversity without quality degradation:** Demonstrates that prefix-based interventions improve semantic diversity (42%+ over best temperature-based baseline on NoveltyBench) while simultaneously improving quality — the typical diversity-quality tradeoff does not apply here.
3. **Predictability tool:** Shows that action *sequences* (not just action presence) are highly predictive of downstream output quality (R² up to 0.802), opening a pathway from ITC to interpretable causal analysis of reasoning patterns.
4. **Targeted exploration:** Demonstrates that learned attribution coefficients generalize to unseen trajectories, enabling model-guided discovery of high-quality, previously unexplored regions of the action space (78.7% win rate vs. random).
5. **Cross-model generalization:** Results replicated across 7 models from 4 families.

## 8. Replication Feasibility

**Code:** Open-sourced ("github repo" linked in the paper; URL appears as a hyperlink in the PDF but is not spelled out in the text). Built on DSPy (Khattab et al., 2024; public, MIT license). Uses vLLM (Kwon et al., 2023; public) for efficient batched inference.

**Models:** All models used are open-source — Qwen3, Gemma-3, Nemotron-3, Ministral-3, and Qwen3-8B-Reranker. No proprietary models required for the STATe pipeline itself (LLM judges in the argument generation study used GPT-5-mini, Gemini-3.1-Flash-Lite, and Claude Haiku 4.5, but these are only for evaluation, not the generation pipeline).

**Data:** NoveltyBench is public (Zhang et al., 2025c; accessible via the link in the paper). Argument generation tasks use standard debate topics with no proprietary data.

**Hardware:** Baseline methods require 1 GPU; STATe requires 2 GPUs (one for the generative LLM serving the Generator, one for the reranker LLM serving the Controller and Evaluator). All runs use vLLM in offline mode.

**Replication challenges:**
- The specific GitHub URL for the code is not spelled out in text (appears as a hyperlink).
- Action space engineering is task-specific and required substantial iteration (documented in Appendix H).
- The vLLM `continue_final_message` prefilling mechanism is an implementation detail that may change across vLLM versions.
- Closed-source API users cannot replicate without substituting open-source models.
