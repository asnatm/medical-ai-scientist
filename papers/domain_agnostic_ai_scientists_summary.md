# Domain-Agnostic AI Scientist Systems — Summary

Papers cited in *Towards a Medical AI Scientist* (arXiv:2603.28589) as prior work in autonomous scientific discovery. All five are domain-agnostic (not medical-specific).

---

## 1. The AI Scientist

**Authors:** Chris Lu, Cong Lu, Robert Tjarko Lange, Jakob Foerster, Jeff Clune, David Ha (Sakana AI)
**Venue:** arXiv:2408.06292 (August 2024)
**GitHub:** https://github.com/SakanaAI/AI-Scientist — 13.3k stars, MIT-derived license
**Stars:** 13.3k

### Research Question
Can a fully automated LLM pipeline conduct the entire scientific research process — ideation, coding, experiments, paper writing, and peer review — without human involvement?

### Method
End-to-end sequential pipeline:
1. Idea generation (novelty-checked via Semantic Scholar)
2. Experiment coding and execution from a **human-authored code template** (required — template defines the research domain)
3. Result visualisation
4. Full LaTeX paper writing
5. Automated peer review (ensemble of LLM calls, validated near-human on ICLR 2024 scores)

Templates provided: NanoGPT (language modelling), 2D Diffusion, Grokking (learning dynamics). Community can contribute new templates.

### Data / Benchmarks
Applied to three ML subfields: diffusion modelling (2D toy data), transformer LM (enwik8, shakespeare_char, text8), grokking (modular arithmetic). No external benchmark — the generated papers are the output.

### Key Results
- Papers exceed automated peer-review acceptance threshold at ~$15 per paper
- Demonstrated across three distinct ML subfields
- Generated papers publicly available on Google Drive

### Contributions
- First comprehensive end-to-end framework for automated scientific discovery
- Automated reviewer validated near human-level performance for paper scoring
- Open-sourced code + all generated paper runs

### Replication
- **Fully open source.** Linux + NVIDIA GPU + CUDA; Python 3.11; `texlive-full`; one LLM API key (OpenAI / Anthropic / Deepseek / etc.)
- Cost: ~$15/paper. Baseline template runs required first. Sandbox/Docker strongly recommended (executes LLM-written code).

---

## 2. The AI Scientist-v2

**Authors:** Yutaro Yamada, Robert Tjarko Lange, Cong Lu, Shengran Hu, Chris Lu, Jakob Foerster, Jeff Clune, David Ha (Sakana AI)
**Venue:** arXiv:2504.08066 (April 2025)
**GitHub:** https://github.com/SakanaAI/AI-Scientist-v2 — 5.7k stars, Responsible AI License (mandates AI disclosure in any resulting papers)

### Research Question
Can an AI system generate a paper that passes real peer review at a workshop — with no human-authored code templates?

### Method
Key architectural changes vs. v1:
- **No template dependency** — starts from a Markdown topic description
- **Progressive Best-First Tree Search (BFTS)** — dedicated experiment manager agent explores multiple experiment branches in parallel, managed by `launch_scientist_bfts.py`
- **VLM feedback loop** on figures for iterative aesthetics/content improvement
- Models: Claude 3.5 Sonnet for experiments; o1-preview for writeup; GPT-4o for citations/review

Two-stage workflow: (1) ideation (`perform_ideation_temp_free.py`) → (2) experiment + writeup (BFTS)

### Data / Benchmarks
Evaluated by submitting 3 fully autonomous manuscripts to a peer-reviewed ICLR 2025 workshop. Real peer-review scores as ground truth.

### Key Results
- **One of 3 manuscripts accepted at ICLR 2025 workshop** — first instance of a fully AI-generated paper passing real peer review
- Eliminates template requirement vs. v1; lower per-idea success rate but broader applicability

### Contributions
- First AI system to produce a peer-review-accepted paper with zero human authorship
- Progressive agentic tree search for scientific experiment management
- Template-free generalisation across ML domains

### Replication
- Open source. Linux + GPU; Python 3.11; conda; poppler, chktex. OPENAI_API_KEY required; Claude via AWS Bedrock.
- Cost: ~$20–25/run. Docker/sandbox required.

---

## 3. AI-Researcher

**Authors:** Jiabin Tang, Lianghao Xia, Zhonghang Li, Chao Huang (HKUDS — Hong Kong University)
**Venue:** arXiv:2505.18705 (May 2025) — **NeurIPS 2025 Spotlight**
**GitHub:** https://github.com/HKUDS/AI-Researcher — 5.2k stars
**Docs:** https://autoresearcher.github.io/docs

### Research Question
Can a fully autonomous system handle the complete research pipeline — literature review through publication-ready manuscript — and can a rigorous benchmark (Scientist-Bench) measure quality across diverse AI subfields?

### Method
Full pipeline: literature review → hypothesis generation → algorithm design & implementation → validation & refinement → result analysis → manuscript.

Two input modes:
- **Level 1 (Detailed Idea):** User provides a specific research idea; system implements it
- **Level 2 (Reference-Based):** User provides reference papers only; system generates a novel idea and implements it

Key implementation details:
- Dockerized execution environment (`tjbtech1/airesearcher:v1`)
- LiteLLM backend (default: `openrouter/google/gemini-2.5-pro-preview`)
- Web GUI via Gradio
- Bidirectional mappings between mathematical concepts and code — reduces hallucination (key differentiator)

### Data / Benchmarks
**Scientist-Bench** (introduced by this paper): SOTA papers across five AI research categories — diffusion/flow, GNN, reasoning, recommendation, vector quantization. Two task types: guided innovation (detailed idea given) and open-ended exploration (reference papers only).
Leaderboard: https://autoresearcher.github.io/leaderboard

### Key Results
- "Remarkable implementation success rates" — specific numbers not reported in abstract
- Papers approaching human-level quality (NeurIPS 2025 Spotlight validates the claim)
- Scientist-Bench provides the first benchmark for this class of systems

### Contributions
- Bidirectional math-to-code mapping to maintain hypothesis–implementation coherence
- Scientist-Bench: first multi-domain benchmark for autonomous research systems
- Web GUI + Docker containerisation for accessibility
- Two input modes bridging guided and open-ended discovery

### Replication
- Open source. Python 3.11; `uv` package manager; Docker; Playwright. OPENROUTER_API_KEY (routes to Gemini 2.5 Pro); GITHUB_AI_TOKEN.
- Full docs available. Gradio web interface makes it accessible without CLI expertise.

---

## 4. DeepScientist

**Authors:** Yixuan Weng, Minjun Zhu, Qiujie Xie, Qiyao Sun, Zhen Lin, Sifan Liu, Yue Zhang (ResearAI)
**Venue:** arXiv:2509.26603 (September 2025) — **ICLR 2026 Top 10 paper**
**GitHub:** https://github.com/ResearAI/DeepScientist — 2.2k stars, Apache 2.0
**Install:** `npm install -g @researai/deepscientist`

### Research Question
Can an AI system conduct goal-oriented, autonomous scientific discovery over month-long timelines that progressively surpasses human-designed SOTA on real AI research tasks?

### Method
Formalises discovery as a **Bayesian Optimisation** problem:
- Three-stage hierarchical evaluation loop: **Hypothesize → Verify → Analyze**
- **Findings Memory:** Cumulative store of all validated findings (successes and failures) that informs future hypothesis generation; balances exploration vs. exploitation
- Multi-level fidelity validation: fast low-fidelity checks promote to high-fidelity full validation
- Runs over **month-long timelines** (~5,000 ideas generated, ~1,100 validated)
- Local-first: one Git repo per "quest"; branches/worktrees represent research paths
- Human takeover supported at any point

Multiple interfaces: Web UI (port 20999), TUI, Telegram/Slack/WeChat connectors.

### Data / Benchmarks
Three frontier AI tasks where human SOTA is well-established. ~20,000+ GPU hours consumed over multi-month runs.

### Key Results
- Beat human SOTA on all three tasks: **+183.7%, +1.9%, +7.9%**
- First large-scale evidence of an AI system progressively surpassing human SOTA
- ~5,000 unique scientific ideas generated; ~1,100 experimentally validated

### Contributions
- First AI system framing scientific discovery as Bayesian Optimisation with Findings Memory
- Goal-oriented (not open-ended) — user defines the target problem
- Month-long autonomous operation at scale
- Local-first "research studio" model with human override

### Replication
- Open source (Apache 2.0). Node.js/npm; Python 3.11+; local GPU. Install via npm.
- Original paper results require >20,000 GPU hours — not easily reproducible at full scale, but system runs on user-defined smaller quests.

---

## 5. Agent Laboratory

**Authors:** Samuel Schmidgall, Yusheng Su, Ze Wang, Ximeng Sun, Jialian Wu, Xiaodong Yu, Jiang Liu, Michael Moor, Zicheng Liu, Emad Barsoum (Microsoft / Johns Hopkins)
**Venue:** arXiv:2501.04227 (January 2025, v2 June 2025)
**GitHub:** https://github.com/SamuelSchmidgall/AgentLaboratory — 5.5k stars, MIT License

### Research Question
Can an LLM-based research assistant framework complete the entire research process while accepting human feedback at each stage, and achieve 84% cost reduction vs. prior autonomous methods?

### Method
Three-stage sequential pipeline: **(1) Literature Review → (2) Experimentation → (3) Report Writing**

Key differentiator — **human-in-the-loop by design:**
- **Co-pilot mode:** human provides feedback and guidance at each stage (optional; system also runs fully autonomous)
- Accepts a human-provided research idea (not autonomous idea generation)
- Integrates with arXiv, Hugging Face, Python, LaTeX
- **AgentRxiv** (March 2025 addition): agents can upload, retrieve, and build on each other's research — enables cumulative progress across runs
- Checkpoint/resume: saves state after each stage

Supported models: o1, o1-preview, o1-mini, gpt-4o, o3-mini, deepseek-v3. o1-preview found to produce best research outcomes.

### Data / Benchmarks
Demonstrated on MATH (HuggingFaceH4/MATH-500, 500 test questions). Human researcher survey for paper quality. ML code performance vs. SOTA.

### Key Results
- o1-preview drives best research outcomes of all tested models
- Generated ML code achieves SOTA performance on tested benchmarks
- Human feedback at each stage significantly improves quality
- **84% cost reduction** vs. prior autonomous research methods

### Contributions
- Human-in-the-loop co-pilot mode as primary design principle
- AgentRxiv: cumulative knowledge sharing across agent runs
- Cost-efficient (84% cheaper); checkpoint/resume for long runs
- Most accessible of the five systems for human researchers who want AI acceleration rather than full autonomy

### Replication
- **Fully open source (MIT).** Python 3.12; pip; `pdflatex` optional. No GPU needed for orchestration.
- OPENAI_API_KEY (o1-preview recommended); DEEPSEEK_API_KEY optional.
- Setup: clone → venv → pip install → configure YAML → run. Simplest setup of all five systems.

---

## Comparative Overview

All five systems cover the full research pipeline: literature review, hypothesis generation & iteration, experimentation, optimisation, and paper/summary writing.

| | AI Scientist v1 | AI Scientist v2 | AI-Researcher | DeepScientist | Agent Laboratory |
|---|---|---|---|---|---|
| **Year** | 2024 | 2025 | 2025 | 2025 | 2025 |
| **Venue** | arXiv | ICLR 2025 workshop | NeurIPS 2025 Spotlight | ICLR 2026 Top 10 | arXiv |
| **Complexity** | Medium | Medium | Medium | High | Low |
| **Beats SOTA** | No | No | Approaches human quality | Yes (+183.7%, +1.9%, +7.9%) | Yes (ML code benchmark) |
