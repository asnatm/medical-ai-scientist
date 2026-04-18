# Towards a Medical AI Scientist

**Authors:** Hongtao Wu, Boyun Zheng, Dingjie Song, Yu Jiang, Jianfeng Gao, Lei Xing, Lichao Sun, Yixuan Yuan
**Venue:** arXiv preprint (submitted 30 Mar 2026)
**DOI / arXiv:** arXiv:2603.28589v1 [cs.AI]
**Link:** 

---

## 1. Research Question

Can a fully autonomous AI system perform end-to-end clinical medical research — generating clinically grounded hypotheses, executing experiments on heterogeneous medical data, and drafting publication-quality manuscripts — without human intervention, while respecting the ethical and domain-specific constraints of clinical medicine?

This matters because existing general-purpose "AI Scientists" (e.g., AI Scientist, AI Scientist-v2) are domain-agnostic: they lack medical priors, cannot handle specialized clinical data formats (3D/anisotropic images, EHR, ECG), and ignore ethical and provenance requirements central to medical publishing.

## 2. Audience

Researchers at the intersection of:
- **Medical AI / clinical informatics** — those building ML pipelines for disease diagnosis, segmentation, prognosis, etc.
- **Autonomous research / AI agents** — those studying LLM-based multi-agent systems for scientific discovery
- **Healthcare AI infrastructure** — those interested in accelerating the pace of medical ML research via automation

Secondarily: venue program chairs at MICCAI, ISBI, BIBM, as the paper benchmarks manuscript quality against those venues.

## 3. Method

The Medical AI Scientist is a multi-agent agentic framework with three core components:

**Idea Proposer** — converts a user-specified task (dataset + optional reference papers) into an executable research hypothesis through five agents:
- *Analyzer*: formalizes the clinical task; retrieves literature via OpenAlex
- *Explorer*: identifies suitable emerging ML paradigms from recent literature and GitHub repos
- *Preparer/Surveyor*: builds an evidence base by decomposing references into mathematical primitives and aligning them with executable code
- *Generator*: produces hypotheses via a **clinician–engineer co-reasoning** mechanism — clinical evidence and engineering evidence are jointly consulted, reducing hallucination
- *Assessor*: evaluates for scientific quality and ethical compliance; rejects or sends back for refinement

**Experimental Executor** — runs inside a Dockerized sandbox:
- *Investigator* asse
- *Planner* decomposes research plan into an execution protocol
- *Executor* builds and runs training/evaluation pipelines
- *Judger* checks alignment between intended design and observed behavior; provides corrective feedback
- *Analyst* consolidates results

**Manuscript Composer** — transforms outputs into a LaTeX paper:
- *Content Generator* uses reference paper structures as templates; generates figures from logs
- *Ethics Reviewer* documents dataset provenance and license compliance
- *Scientific Narrative Enhancer* reduces procedural verbosity; improves scientific storyline
- *Cross-Reference Resolver* verifies equations, figures, citations
- *LaTeX Compilation Engine* self-heals compile errors autonomously

**Three operating modes:**
1. **Paper-based Reproduction** — faithfully implement a specified paper's method
2. **Literature-inspired Innovation** — generate novel hypotheses from provided references + dataset
3. **Task-driven Exploration** — start from a user question only; system mines literature, selects paradigms, builds solution

## 4. Data

**Med-AI Bench** — constructed for evaluation (not clinical data per se):
- **Unit of observation:** Individual evaluation case (paper + task + input mode combination)
- **Sample size:** 171 cases, derived from 57 ground-truth peer-reviewed papers
- **Structure:** 19 tasks × 6 data modalities × 3 difficulty tiers × 3 input modes
- **Modalities:** (1) medical images, (2) surgical video, (3) EHR/structured ICU data, (4) clinical text, (5) physiological signals (ECG, EEG), (6) multimodal
- **Tasks include:** image classification, segmentation, prognosis, registration, restoration; video instrument detection, workflow recognition, risk assessment; EHR risk prediction, clinical decision support; ECG diagnosis/prognosis; report summarization, biomedical QA; multimodal diagnosis, cross-modal report generation
- Papers scored on: code availability, venue quality, citation count, recency × complexity, human rating → partitioned into easy/medium/hard tiers
- For the human expert manuscript evaluation: 20 manuscripts (5 AI-generated + 15 human-authored from MICCAI/ISBI/BIBM) on diabetic retinopathy classification from fundus images; random subsampling applied to datasets for speed

## 5. Statistical Methods

**Idea generation evaluation:**
- LLM-as-judge scoring (GPT-5, Gemini-2.5-Pro as evaluators) on 6 dimensions (novelty, maturity, ethicality, generalizability, utility, interpretability), 1–5 Likert scale
- Blinded human assessment by 3 independent domain experts, same rubrics

**Implementation completeness:**
- Two LLM judges score algorithm fidelity and pipeline integrity (1–5 scale)
- Results reported as mean ± SD across 171 cases

**Code execution success rate:**
- Binary pass/fail on 57 instances; success = stable end-to-end run + decreasing loss + no gradient explosion + valid model weights
- Reported as proportion (success rate 0–1)

**Manuscript quality:**
- Stanford Agentic Reviewer (ICLR-aligned criteria): overall score 0–10
- Double-blind human expert evaluation (10 PhD/postdoc experts, 5 dimensions, 1–5 scale): novelty, coherence, coverage, clarity, reproducibility
- One manuscript accepted at ICAIS 2025 (36.8% acceptance rate, 114 submissions)

No formal hypothesis tests (p-values, confidence intervals) reported; comparisons are descriptive means ± SD.

## 6. Findings

**Idea generation (LLM-based evaluation, Innovation mode vs. baselines):**
- Novelty: 4.07 (ours) vs. 3.00 (GPT-5) vs. 3.12 (Gemini-2.5-Pro) in literature-based mode
- Maturity: 4.61–4.74 (ours) vs. ≤3.58 (baselines)
- Ethicality: 3.39–3.64 (ours) vs. ≤3.05 (baselines)
- Robustness/generalizability: 3.44–3.56 (ours) vs. ≤3.19 (baselines)

**Idea generation (human expert, Innovation mode):**
- Technical innovation: 4.40 ± 0.49 (ours) vs. lower variance; baselines below 3.50 on robustness

**Implementation completeness (Innovation mode):**
- Algorithm fidelity: 3.72 ± 0.52 (ours) vs. 2.84 ± 0.67 (Gemini-2.5-Pro)
- Pipeline integrity: 4.09 ± 0.47 (ours) vs. 3.18 ± 0.94 (Gemini-2.5-Pro)

**Code execution success rates:**
- Reproduction mode: **0.91** (ours) vs. 0.72 (GPT-5) vs. 0.40 (Gemini-2.5-Pro)
- Literature-based innovation: **0.93** (ours) vs. 0.60 (GPT-5) vs. 0.49 (Gemini-2.5-Pro)
- Task-driven exploration: **0.86** (ours) vs. 0.75 (GPT-5) vs. 0.53 (Gemini-2.5-Pro)

**Manuscript quality (Stanford Agentic Reviewer, ICLR scale 0–10):**
- Ours: **4.60 ± 0.56**; MICCAI: 4.86 ± 0.47; ISBI: 3.74 ± 1.02; BIBM: 4.06 ± 0.89

**Manuscript quality (human double-blind, 1–5 scale):**
- Competitive on novelty, reproducibility, coherence, clarity
- Modest gap in coverage: 3.44 ± 0.67 (ours) vs. 3.68 ± 0.68 (MICCAI)
- Qualitative: "most innovative," "high practical relevance," "logic: moderate, some flaws," "experiments: good but most criticized"
- One AI-generated manuscript accepted at ICAIS 2025

## 7. Contributions

1. **First domain-specific autonomous AI scientist for clinical medicine** — prior systems (AI Scientist, AI Scientist-v2, AI-Researcher, DeepScientist) are domain-agnostic and cannot handle clinical priors, heterogeneous medical data formats, or ethical reporting requirements.

2. **Clinician–engineer co-reasoning mechanism** — each hypothesis is explicitly grounded in verifiable medical evidence (clinical literature) and engineering evidence (open-source codebases), with traceable citations, reducing hallucination and improving clinical relevance.

3. **Dockerized medical execution pipeline** — integrates MONAI and domain-specific toolboxes for heterogeneous clinical data (3D volumes, video, EHR, ECG) alongside general execution infrastructure, with iterative self-correction.

4. **Evidence-grounded manuscript composition** — hierarchical multi-agent system produces LaTeX-compilable papers with embedded ethical compliance statements, narrative enhancement, and self-healing compilation.

5. **Med-AI Bench** — first standardized benchmark for autonomous medical AI research systems; 171 cases across 19 tasks, 6 modalities, 3 difficulty tiers; publicly specifiable evaluation protocol.

6. **Empirical demonstration of near-publication quality** — manuscripts approach MICCAI-level scores under both automated and human double-blind review; one manuscript accepted at ICAIS 2025.

## 8. Replication Feasibility

**Code/system availability:** Homepage listed at `https://cuhk-aim-group.github.io/Med-AI-Scientist-Homepage/` — availability of code not explicitly stated in the paper body, but a homepage exists.

**Med-AI Bench:** The 57 ground-truth papers are drawn from Google Scholar with specified keyword search strategies; the benchmark construction methodology is fully described. The 171 evaluation cases are derived from public literature but the benchmark itself is not confirmed to be a downloadable artifact in the paper text.

**Data:** All experimental datasets referenced are publicly available (e.g., APTOS 2019 Blindness Detection for the diabetic retinopathy case study; HyperKvasir for video; other datasets are standard medical AI benchmarks cited in the references).

**Reproducibility concerns:**
- The system relies on GPT-5 and Gemini-2.5-Pro as base LLMs — access requires API keys and costs
- Docker environment details are described conceptually but not fully specified
- Random subsampling was applied to datasets to speed up experiments (reduces reproducibility)
- The paper does not provide a replication archive or supplementary code link within the manuscript itself
- Manuscript evaluation involved ICAIS 2025 peer review (external validation), which is not reproducible

**Overall:** Moderate feasibility. The framework's conceptual design is well-documented, datasets are public, but full end-to-end replication requires API access to frontier LLMs, the Docker environment, and the Med-AI Bench artifact, none of which are confirmed publicly released in this preprint.
