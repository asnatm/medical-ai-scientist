# Cooking Up Creativity: Enhancing LLM Creativity through Structured Recombination

**Authors:** Moran Mizrahi, Chen Shani, Gabriel Stanovsky, Dan Jurafsky, Dafna Shahaf
**Venue:** Transactions of the Association for Computational Linguistics, vol. 14, pp. 418–441, 2026
**DOI / arXiv:** https://doi.org/10.1162/TACL.a.638

---

## 1. Research Question

Can structured manipulation of abstract representations — rather than stochastic token-level generation — produce genuinely novel and diverse outputs from LLMs? The paper argues that creativity is not a matter of randomness (temperature) but of recombination at the concept level, and asks whether a pipeline that parses ideas into trees, recombines them via edit distance, and filters for novelty and value can surpass SOTA LLMs on creative generation.

This matters because LLMs are known to repeat patterns and exhibit "shallow creativity": given the same creative prompt, they produce structurally similar outputs with superficial lexical variation. The failure mode is not just boring outputs — it is the homogenisation of ideas at scale across all users of these systems.

## 2. Audience

NLP/AI researchers working on creative generation, computational creativity, and diversity in language model outputs. Also relevant to researchers in the recipe/food domain, and anyone building multi-step LLM pipelines using structured intermediate representations (e.g., graph-of-thoughts, latent variable models).

## 3. Method

The paper introduces **DishCOVER**, a five-stage pipeline for creative recipe generation:

1. **Retrieve** — Given two high-level dish descriptions (e.g., "lasagna" + "chocolate pie"), retrieve up to 30 recipes per dish from the Recipe1M+ corpus (3K total), sampling for both typicality and diversity using a Gaussian Mixture Model over SBERT embeddings.
2. **Text → Tree** — Parse each recipe into a tree structure using GPT-4o with chain-of-thought prompting. Leaf nodes = ingredients; internal nodes = cooking actions. The tree is encoded in DOT (graph description language). A correction step improves tree validity from 55% to 95%.
3. **Recombine (Tree + Tree → Tree)** — Apply the **Zhang–Shasha algorithm** to compute minimal edit distance between two recipe trees. The edit operations (insert, delete, substitute) are applied with domain-specific costs: substitution is free for nodes of the same type and abstraction, expensive otherwise. Intermediate states along the transformation path are treated as novel "blended" recipes. Random sampling from this trajectory space generates candidates. The order of edits is also shuffled, with flavour ingredients prioritised and structural ingredients protected.
4. **Evaluate** — Filter by value (ingredient pairing score from flavorDB + FoodData Central, threshold 0.3 Jaccard) and rank by novelty (an IDF-inspired metric counting how surprisingly ingredient/action combinations co-occur in the recipe repository).
5. **Tree → Text** — Translate the top-ranked trees back to natural-language recipes using GPT-4o, with a two-step correction prompt.

The key design choice: recombination happens at the abstract tree level, not at the token level. This prevents shallow merges (e.g., "make dish A, then serve on top of dish B") and generates genuinely integrated hybrid dishes.

## 4. Data

- **Recipe1M+** (Marín et al., 2021): a public dataset of cross-modal recipe-image pairs. The authors selected the 100 most popular dishes (spanning appetizers, desserts, main courses), with ~2,576 recipes per dish on average. 30 recipes per dish were sampled → 3K recipes for tree construction.
- **flavorDB** (Garg et al., 2018): taste molecule catalog for raw ingredients, used to assess whether ingredient pairings are chemically compatible.
- **FoodData Central** (USDA): used to decompose processed ingredients into raw components for flavorDB lookup.
- Unit of observation: individual recipes. Sample size for tree construction: 3K recipes; for the generated dataset: 5K blended recipes from 1,000 dish pairs.
- The generated 5K-recipe dataset is publicly released alongside the code.

## 5. Statistical Methods

- **Zhang–Shasha tree edit distance**: polynomial-time algorithm for ordered labeled trees. Edit costs: insertion/deletion = 100; substitution between same-type, same-label nodes = 0; same type, same abstraction = 5; otherwise = ∞ (infeasible). This cost structure strongly biases toward substituting analogous parts rather than deleting/inserting.
- **Novelty scoring**: IDF-inspired. For a recipe tree T and element e, novelty(e) = sum of top-10 values of log(N_e / df_e(e')), where N_e is the number of recipes containing e and df_e(e') is the number containing both e and e'. Overall novelty = sum of top-10 element-level novelty scores.
- **Value filtering**: Jaccard-based pairing score between raw ingredients; iterative removal of the ingredient with the most below-threshold pairings.
- **Diversity metrics** (evaluation): Self-BLEU (n-gram redundancy within a set), normalised tree edit distance between generated recipes, cosine similarity of recipe embeddings, t-SNE visualisation.
- **Human evaluation**: 48 Prolific annotators (pre-screened for cooking experience), 5 raters per recipe, median aggregation, Likert 1–5 scales. Krippendorff's alpha: 0.201–0.209 (modest, as expected for creative tasks). IQR ≈ 1.0 (strong numerical consistency). Bradley–Terry scores not used; absolute means are reported.
- **Prompting for GPT-4o baseline**: 104–114 prompt paraphrases per experiment; expert-selected best prompt; single chat session with diversity instruction.

## 6. Findings

**Diversity (automated):**
- Tree edit distance (Exp. 1): DishCOVER 132.14 vs. GPT-4o 89.35 (p = 3.6e-05, paired t-test)
- Tree edit distance (Exp. 2): DishCOVER 140.25 vs. GPT-4o 129.55 (p < 1e-50)
- Self-BLEU (Exp. 1): DishCOVER BLEU-2/3/4 = 0.423/0.281/0.192 vs. GPT-4o 0.726/0.655/0.599
- Cosine similarity within recipe set: DishCOVER 0.387 vs. GPT-4o 0.659 (Exp. 1); 0.402 vs. 0.731 (Exp. 2)
- Distance to nearest corpus neighbour: DishCOVER mean 0.774 vs. GPT-4o 0.851 (lower = more novel)

**Value (human annotation):**
- Exp. 1: DishCOVER 80% valuable (mean 4.320) vs. GPT-4o 82% (4.326) — essentially equal
- Exp. 2: DishCOVER 85% valuable (4.36) vs. GPT-4o 98% (4.51) — GPT-4o significantly better on open-ended task

**Novelty (human annotation, conditioning on valuable recipes):**
- Exp. 1: DishCOVER 3.53 vs. GPT-4o 3.146 (p = 0.0009)
- Exp. 2: DishCOVER 3.612 vs. GPT-4o 3.141 (p = 9.2e-08)
- In Exp. 2, DishCOVER contributed 75.55% of the top novelty quartile; GPT-4o dominated the bottom two quartiles. Of 37 recipes with novelty ≥ 4: DishCOVER 32, GPT-4o 5.

**Qualitative:** GPT-4o exhibits "shallow merges" (prepare A, prepare B, combine at the end) and fixation on specific rare ingredients (smoked paprika in 56% of its recipes vs. 0.375% in corpus). DishCOVER outputs true integrations at the ingredient and technique level.

## 7. Contributions

1. **Paradigm**: First systematic demonstration that operating on structured abstract representations rather than token-level variation improves LLM creativity, not just reasoning.
2. **Recombination operator**: A new edit-distance–based blending method for structured ideas with controllable fusion depth and order.
3. **Domain demonstration**: DishCOVER, a working system for creative recipe generation.
4. **Dataset**: A publicly released 5K-recipe dataset with novelty scores.
5. **Empirical finding**: Higher temperature does not solve the creativity problem; structure does. GPT-4o at t=1 collapses to similar outputs; DishCOVER is diverse by construction.
6. **Generalisability argument**: The paradigm extends to any domain with (a) meaningful structured representations (procedural texts, molecular graphs, music, code) and (b) a computable value proxy.

## 8. Replication Feasibility

**Fully public.** Code and dataset are available at: https://github.com/moranmiz/Cooking-Up-Creativity

**Data:** Recipe1M+ is publicly available (requires registration). flavorDB is public (Garg et al., 2018, DOI: 10.1093/nar/gkx957). FoodData Central is open (USDA, Fukagawa et al., 2022).

**LLM costs:** Tree parsing for 3K recipes ≈ $40 (GPT-4o). Tree-to-text for 1K recipes ≈ $42.

**Replication challenges:**
- Exact GPT-4o version used: gpt-4o-2024-08-06 (now deprecated; a successor would be needed)
- Human evaluation conducted on Prolific at £9/hr; 48 annotators; reproducible in principle
- The fine-tuned SBERT model is not separately released but is described in Appendix A
