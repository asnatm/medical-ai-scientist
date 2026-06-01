# Title: Beyond Ensemble Stacking: Novel Machine Learning Approaches for Tabular Survival Prediction

## Keywords
tabular classification, survival prediction, feature engineering, ensemble methods, gradient boosting, Titanic dataset

## TL;DR
Can we beat the current SOTA on the Titanic survival prediction task (~83–84% accuracy) by proposing novel machine learning architectures or training strategies specifically optimized for small, heterogeneous tabular datasets with missing values and strong interaction effects?

## Abstract
The Titanic survival prediction task (Kaggle competition) is a canonical benchmark for tabular binary classification. Despite its simplicity, it remains a challenging problem: the dataset is small (~891 training samples), heterogeneous (mix of categorical, ordinal, and continuous features), contains missing values, and exhibits strong non-linear interaction effects (e.g., class × gender × age interactions on survival probability).

Current state-of-the-art approaches achieve approximately 82–84% accuracy on the held-out test set. These approaches typically rely on: (1) manual feature engineering — extracting title from passenger name, family size grouping, cabin deck, fare per person, and age binning; (2) gradient boosted tree ensembles (XGBoost, LightGBM, CatBoost) with hyperparameter tuning; and (3) stacked meta-learning ensembles combining gradient boosting with Random Forests, SVMs, and logistic regression as base learners.

However, these approaches are largely hand-crafted and do not systematically exploit: interaction structure between features, uncertainty in missing value imputation, or the inherent ordinal and hierarchical structure in the data (e.g., ticket class as a proxy for socioeconomic status).

The goal of this workshop is to propose and evaluate novel ML approaches — potentially including automated feature interaction modeling, differentiable tree methods, Bayesian approaches to missing data, or attention-based tabular models — that can push accuracy beyond the current 83–84% ceiling on this benchmark, and more importantly, generalize principles applicable to small tabular medical datasets.

Key evaluation metric: accuracy on the Kaggle Titanic test set (binary classification: survived / not survived).
Baseline to beat: XGBoost + LightGBM stacked ensemble with manual feature engineering, ~83% accuracy.
Dataset: Kaggle Titanic — 891 training samples, 418 test samples, 11 raw features.
