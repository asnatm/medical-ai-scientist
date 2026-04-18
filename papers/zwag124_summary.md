# Machine learning to risk stratify individuals for undiagnosed atrial fibrillation at scale using population-wide electronic health records

**Authors:** Lior Rokach, Talish Razi Benita, Ramesh Nadarajah, Keerthenan Raveendra, Mohammad Haris, Chris P. Gale, Jianhua Wu, Moti Haim, Doron Zahger, Ronen Arbel
**Venue:** European Journal of Preventive Cardiology (2026), online ahead of print 4 March 2026
**DOI / arXiv:** https://doi.org/10.1093/eurjpc/zwag124

---

## 1. Research Question

Can the FIND-AF machine learning algorithm — originally developed in UK primary care EHRs — be externally validated at scale in a geographically and demographically distinct EHR system (Israel), and what is the optimal risk threshold for deploying it in a population-wide AF screening programme?

This matters because: (1) AF affects >37 million people worldwide, up to 35% undiagnosed; (2) undiagnosed AF confers elevated risk of stroke, heart failure, cognitive decline, and death; (3) ML models developed in one country are rarely validated externally, leaving their generalisability unknown; (4) existing simple scores (CHA₂DS₂-VASc) were not designed for incident AF prediction and have known limitations (e.g., female sex raises score but lowers actual AF risk).

## 2. Audience

- **Cardiovascular epidemiologists** and clinical cardiologists interested in AF screening policy
- **Medical informatics / EHR researchers** building population-scale prediction pipelines
- **ML-for-healthcare practitioners** focused on external validation methodology and calibration
- **Health service planners** evaluating risk-guided vs. age-guided screening strategies

This paper sits at the intersection of clinical cardiology and applied ML — it is not a methods paper but a rigorous external validation study with direct clinical applicability implications.

## 3. Method

**Design:** Retrospective population-based cohort study. External validation of a pre-existing algorithm (no new model training).

**FIND-AF algorithm:** Random forest classifier originally developed in >2 million UK primary care EHRs (Nadarajah et al., *Heart* 2023). Features: age, sex, ethnicity (6 categories), 72 binary comorbidity variables. Predicts absolute probability of incident AF diagnosis within 6 months.

**Comparators:** CHA₂DS₂-VASc (stroke risk score repurposed for AF prediction) and C₂HEST (designed for incident AF in populations without structural heart disease). Both are simple additive integer scores.

**Variable mapping:** The 72 FIND-AF comorbidity variables were cross-referenced to available CHS data files (Demographic, Chronic Disease Registry, Hospitalisation, Diagnosis at visit, Markers). 60 of 72 comorbidities could be mapped.

**Lift analysis:** Patients ranked by FIND-AF predicted risk; cumulative true-positive rate plotted against cumulative proportion of cohort screened, compared to age-only ranking. Used to identify the optimal screening threshold.

## 4. Data

**Source:** Clalit Health Services (CHS) EHR database, Israel — covers ~two-thirds of the Israeli population (~9.5 million people). Incorporates community and hospital data from primary care physicians, community specialty clinics, hospitalization discharge letters, laboratories, and pharmacies.

**Observation window:** 1 January 2019 – 30 June 2019 (6 months). Data extraction date: 23 May 2023.

**Inclusion criteria:** CHS members aged ≥30 years without a prior ICD-9 diagnostic code for AF or atrial flutter at baseline.

**Unit of observation:** Individual patient.

**Sample size:** 2,166,795 individuals total; 4,275 (0.197%; 1 in 507) developed AF or atrial flutter within 6 months.

**Key cohort characteristics:**
- Median age: 51 years (IQR 40–66); AF cases: median 78 years (IQR 69–85)
- 53% women overall; 51% of AF cases were women
- AF cases had markedly higher comorbidity burden: hypertension 75.0% vs. 24.0%; ischaemic heart disease 55.1% vs. 13.0%; dyslipidaemia 81.0% vs. 44.0%; diabetes 43.1% vs. 15.7%

**AF diagnosis validation:** Prior CHS validation study reported sensitivity 85.4%, specificity 95.0% for AF diagnosis in this registry.

## 5. Statistical Methods

- **Discrimination:** AUROC with 95% CIs via DeLong method. Thresholds defined a priori: <0.60 inadequate, 0.60–0.70 adequate, 0.70–0.80 good, >0.80 excellent.
- **Calibration:** Calibration slope (logistic regression of observed on predicted), calibration plots (predicted vs. observed AF risk by decile).
- **Overall accuracy:** Brier score (mean squared error between predicted probabilities and observed binary outcomes).
- **Reclassification:** Net reclassification improvement (NRI) at 0.2% risk threshold, comparing FIND-AF vs. CHA₂DS₂-VASc and C₂HEST.
- **Subgroup analyses:** By sex (men vs. women) and age ≥65 years.
- **Clinical applicability:** Lift curve analysis — ranked by predicted risk to assess screening efficiency vs. age-only ranking.
- **Software:** R version 4.1.0.
- **Reporting:** TRIPOD guideline; CODE-EHR best-practice framework.

## 6. Findings

**Overall discrimination (6-month incident AF):**
| Model | AUROC (95% CI) | Calibration slope (95% CI) | Brier score |
|---|---|---|---|
| FIND-AF | **0.871 (0.864–0.877)** | 0.73 (0.67–0.79) | 0.0086 |
| CHA₂DS₂-VASc | 0.838 (0.831–0.845) | 0.634 (0.603–0.666) | 0.0089 |
| C₂HEST | 0.834 (0.823–0.844) | 0.616 (0.584–0.650) | 0.0094 |

**By sex — FIND-AF vs. comparators:**
- Women: FIND-AF AUROC 0.883 vs. CHA₂DS₂-VASc 0.865 vs. C₂HEST 0.853
- Men: FIND-AF AUROC 0.857 vs. CHA₂DS₂-VASc 0.835 vs. C₂HEST 0.814
- All models performed better in women than men

**Age ≥65 subgroup:** FIND-AF AUROC 0.715 vs. CHA₂DS₂-VASc 0.681 vs. C₂HEST 0.696 (all lower than overall, as expected with a more homogeneous older population)

**Calibration:** FIND-AF best calibrated but showed systematic miscalibration — under-estimation in mid-risk strata, over-estimation at highest decile (same pattern seen for all three models). Recalibration required before deployment.

**Reclassification at 0.2% threshold:**
- FIND-AF vs. CHA₂DS₂-VASc: NRI 0.023 (95% CI 0.018–0.028)
- FIND-AF vs. C₂HEST: NRI 0.067 (95% CI 0.062–0.071)

**Lift analysis:**
- Screening top 15% by FIND-AF risk captures **72%** of AF diagnoses
- Screening top 15% by age alone captures **63%** of AF diagnoses
- Top 15% FIND-AF risk = 325,019 people in CHS — *fewer* than screening everyone aged ≥70 (370,820 people)

**Cross-country comparison:** UK derivation AUROC 0.824 (95% CI 0.814–0.834) vs. Israel validation AUROC 0.871 (95% CI 0.864–0.877) — performance actually improved on external validation, likely due to slightly older, more comorbid Israeli population.

## 7. Contributions

1. **First international external validation of FIND-AF** — demonstrates the algorithm generalises across countries (UK→Israel), tested cumulatively in >4 million individuals. Most ML prediction models for AF lack any external validation.

2. **Demonstration of EHR scalability** — 60/72 original features mapped to a completely different national EHR system with different coding infrastructure (ICD-9, CHS chronic disease registry), confirming real-world deployability.

3. **Quantified superiority of ML over simple clinical scores** — FIND-AF outperforms both CHA₂DS₂-VASc (currently used to enrol patients in AF screening RCTs) and C₂HEST across all subgroups, with better calibration.

4. **Practical screening threshold guidance** — lift analysis establishes that top-15% FIND-AF risk is the efficient screening cutpoint: captures 9% more AF cases than age-alone screening while targeting *fewer* people.

5. **Sex-stratified evidence** — confirms FIND-AF advantage in both sexes; raises new hypothesis about why sex-stratified performance varies across international contexts (asymptomatic AF more common in men; comorbidity clustering in women presenting later).

## 8. Replication Feasibility

**Data availability:** CHS data are **not publicly available**. Access requires protocol approval through Clalit Health Services. The paper explicitly states: "Data may be obtained from a third party and are not publicly available."

**Model availability:** The FIND-AF model weights/algorithm can be shared with researchers who agree to use it only for research purposes (on request from authors). The original UK FIND-AF development paper (Nadarajah et al., *Heart* 2023) describes full feature specification.

**Code availability:** No analysis code repository provided. R version 4.1.0 used; standard packages (pROC for DeLong CIs implied).

**Feature list:** The 72 binary comorbidity variables and 60 that mapped to CHS are described in Supplementary Tables S3 and S4 (available in the journal's online supplement). The full feature set is a key asset for replication.

**Replication path for our project:**
- The FIND-AF feature set (age, sex, ethnicity, 72 binary comorbidities from EHR) is well-documented and reproducible in any sufficiently rich EHR
- The original UK derivation paper (Heart 2023) provides the full random forest specification
- **SOTA to beat:** AUROC 0.871 (overall), 0.883 (women), 0.857 (men) on the CHS Israeli dataset; calibration slope 0.73
- Key weakness to exploit: systematic miscalibration (under-estimation mid-risk, over-estimation high-risk) and AUROC drop in age ≥65 subgroup (0.715) — both are targets for improvement
- No public benchmark dataset is available; a comparable large EHR cohort would be needed
