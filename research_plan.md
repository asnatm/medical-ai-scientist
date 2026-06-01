# Research Plan — Medical AI Scientist

## Goal

Adapt a domain-agnostic AI Scientist framework to medical disease prediction using EHR data, beat SOTA on at least one prediction problem, and demonstrate generalisability across datasets. Scope: experimentation only — manuscript writing is out of scope for now.

---

## Agreed Decisions (post status meeting, April 2026)

| Decision | Choice | Rationale |
|---|---|---|
| **Target task** | In-hospital mortality prediction | Well-benchmarked EHR task; clear SOTA to beat on MIMIC-IV |
| **Primary dataset** | MIMIC-IV | PhysioNet credentialing in progress |
| **Baseline framework** | AI Scientist v2 (SakanaAI) | Template-free; strongest publication record of the candidates |

---

## Dataset Candidates

All candidates are open and publicly available (free with registration/credentialing).

| Dataset | Source | Size | Data type | Access |
|---|---|---|---|---|
| **MIMIC-IV** | PhysioNet / Beth Israel Deaconess Medical Center | ~300k admissions | EHR: ICD diagnoses, demographics, labs, medications | Free, requires PhysioNet credentialing (~1 week) |
| **eICU Collaborative Research Database** | PhysioNet / 200+ US hospitals | ~200k ICU stays | EHR: diagnoses, demographics, vitals, labs | Free, requires PhysioNet credentialing |
| **NHANES** | US CDC, public domain | ~100k individuals per cycle | Population survey: demographics, labs, comorbidities, outcomes | Fully open, no credentialing needed |

**Recommendation: MIMIC-IV + eICU**
- MIMIC-IV is the most widely used EHR benchmark in medical AI — closest structural analog to the CHS data in zwag124.pdf (ICD codes, comorbidities, demographics). Strong community support and existing baselines for comparison.
- eICU covers 200+ hospitals — using it as a second dataset tests cross-institution generalisability, which is a meaningful scientific contribution beyond the FIND-AF paper (which only validated in one country).
- Both are on PhysioNet with the same credentialing process, consistent data format, and are standard in published medical AI work — important for publication credibility.
- NHANES is a backup option if PhysioNet credentialing is a bottleneck (no registration required).

---

## Baseline Candidates

Filtering for systems that beat ML SOTA and cover the full pipeline (literature review → hypothesis generation & iteration → experimentation → optimisation → summary).

| | Agent Laboratory | AI-Researcher |
|---|---|---|
| **Year** | 2025 | 2025 |
| **Venue** | arXiv | NeurIPS 2025 Spotlight |
| **Complexity** | Low | Medium |
| **Beats SOTA** | Yes (ML code benchmark) | Approaches human quality |
| **License** | MIT | Not stated |
| **Key strength** | Simplest setup; human-in-the-loop co-pilot; 84% cheaper than prior systems | Bidirectional math↔code mapping reduces hallucination; Docker containerised; Scientist-Bench benchmark for fair comparison |

**Recommendation: Start with Agent Laboratory, add AI-Researcher in Phase 2**
- Agent Laboratory's low complexity means Phase 1 can start immediately without deep framework engineering. MIT license removes any IP concerns. Human-in-the-loop is appropriate for university research where the researcher should remain in control of hypothesis direction.
- AI-Researcher's bidirectional math↔code mapping is more rigorous for a medical context where hypothesis–implementation coherence matters. Introducing it in Phase 2 once the pipeline is proven allows a direct comparison between the two systems — itself a publishable contribution.

---

## Phase 1 — Setup & Baseline Reproduction

Goal: establish a working environment and a reproducible FIND-AF equivalent baseline on the chosen dataset.

1. **Obtain data access** — apply for PhysioNet credentialing; download MIMIC-IV and eICU
2. **Data preprocessing** — extract patient cohort (age ≥30, no prior AF diagnosis); map ICD codes to FIND-AF comorbidity variables; construct binary feature matrix (demographics + comorbidities)
3. **Set up Agent Laboratory** — install dependencies, configure YAML task file for tabular EHR prediction
4. **Reproduce FIND-AF baseline** — train random forest with same feature set; evaluate: AUROC, calibration slope, Brier score, subgroup analysis by sex and age ≥65
5. **Validate against published numbers** — confirm AUROC in the range of published FIND-AF results (AUROC ~0.87) to verify pipeline correctness

**Phase 1 success criterion:** Reproduced FIND-AF baseline on MIMIC-IV with AUROC within 95% CI of published results.

---

## Phase 2 — Beat SOTA with AI Scientist Pipeline

Goal: use Agent Laboratory (then AI-Researcher) to generate and validate models that improve on FIND-AF across AUROC, calibration, and age ≥65 subgroup performance.

1. **Define improvement targets** — AUROC > 0.871 overall; calibration slope > 0.73; AUROC > 0.715 in age ≥65 subgroup
2. **Run Agent Laboratory pipeline** — literature review on recent EHR prediction approaches; hypothesis generation targeting known FIND-AF weaknesses (binary features, miscalibration, older patients); experiment generation and execution
3. **Iterate** — review Agent Laboratory outputs, provide feedback, rerun with refined hypotheses
4. **Cross-dataset validation** — evaluate best model on eICU to test generalisability
5. **Introduce AI-Researcher** — run same task through AI-Researcher pipeline; compare outputs and performance against Agent Laboratory results
6. **Final evaluation** — report AUROC, calibration slope, Brier score, NRI vs FIND-AF on both datasets; subgroup analysis by sex and age ≥65

**Phase 2 success criterion:** At least one model beats FIND-AF AUROC (0.871) on MIMIC-IV and holds up on eICU.

---

## Known FIND-AF Weaknesses to Target

- Calibration: systematic under-estimation at mid-risk, over-estimation at high-risk strata
- Age ≥65 subgroup: AUROC drops sharply to 0.715
- Feature richness: only binary comorbidity flags — temporal patterns, lab values, medication history untapped
- Feature translation gap: 12/72 features could not be mapped from UK to Israel EHR
