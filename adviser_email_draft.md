# Adviser Email Draft

**Subject:** Research direction — structured ideation for medical AI scientist (initial results)

---

Hi [Adviser name],

I wanted to share an update on the direction I'm exploring for the medical AI scientist project.

**Core hypothesis:** Structured ideation approaches can drive more systematic innovation than unconstrained LLM generation — and produce qualitatively different ideas than simply transferring existing methods to new problems.

As a concrete first step, I used the Titanic survival prediction task (~83–84% accuracy SOTA via stacked GBM ensembles) as a toy benchmark and ran two ideation pipelines:

1. **AI Scientist v2 baseline** — generates ideas by searching the literature and transferring existing methods. Produced 9 ideas, all of which apply known techniques (attention models, Bayesian imputation, meta-learning, causal graphs) to the Titanic problem.

2. **Problem-optimized ideation** — a new script I built that first constructs a structured knowledge base from S2 literature, then instructs the LLM to design methods *from the problem's constraints* rather than transferring existing ones. Produced 5 ideas with novel mechanisms, including a Gaussian Copula Network that models feature dependencies and handles missing data jointly — an approach not present in the baseline.

The key observation is that these two pipelines produce structurally different outputs: the first does retrieval + transfer, the second does constraint-driven synthesis. The next step is a third tier using structured ideation approaches (DishCOVER-style recombination, STATe-style action templates) to see whether they produce ideas that neither of the above would surface.

The longer-term plan is to apply this framework to mortality prediction on MIMIC-IV.

References:
- AI Scientist v2: https://pub.sakana.ai/ai-scientist-v2/paper
- STATe-of-Thoughts: https://arxiv.org/abs/2602.14265
- Cooking Up Creativity (DishCOVER): https://doi.org/10.1162/TACL.a.638

Best,
[Your name]
