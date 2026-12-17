# Oncology ML Lab

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Progress-orange)

An educational machine learning research project focused on
breast cancer classification using numerical features extracted
from digitized images of cell nuclei.

The project explores the complete machine learning workflow,
from data understanding and statistical analysis to model
development, evaluation and reproducibility.

## Research Question

How accurately can machine learning models distinguish
malignant from benign breast tumors using morphological
characteristics of cell nuclei?

## Objectives

- Understand the biological and statistical meaning of the dataset.
- Investigate relationships between numerical features.
- Explore feature distributions across diagnostic classes.
- Develop and compare classification algorithms.
- Evaluate the impact of preprocessing and feature selection.
- Investigate the trade-off between sensitivity and specificity.
- Analyze prediction errors and model limitations.
- Ensure reproducibility of computational experiments.

## Dataset

**Wisconsin Diagnostic Breast Cancer (WDBC)**

The dataset contains features computed from digitized images
of fine needle aspirates (FNA) of breast masses.

These features describe the morphological characteristics
of cell nuclei present in the images.

| Property | Value |
|---|---|
| Observations | 569 |
| Numerical features | 30 |
| Target classes | 2 |
| Benign samples | 357 |
| Malignant samples | 212 |
| Learning type | Supervised Learning |
| Task | Binary Classification |

### Feature Categories

Ten characteristics are measured for each cell nucleus:

- Radius
- Texture
- Perimeter
- Area
- Smoothness
- Compactness
- Concavity
- Concave points
- Symmetry
- Fractal dimension

Each characteristic is represented by three summary statistics:
mean, standard error and worst value.

### Data Sources

- [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)
- [Scikit-learn Dataset Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html)

## Methodology

The planned research workflow consists of twelve stages.

| Stage | Description | Status |
|---|---|---|
| 01 | Project Setup | In progress |
| 02 | Data Understanding | In progress |
| 03 | Data Splitting | Planned |
| 04 | Exploratory Data Analysis | Planned |
| 05 | Data Preprocessing | Planned |
| 06 | Baseline Model | Planned |
| 07 | Logistic Regression | Planned |
| 08 | Model Evaluation | Planned |
| 09 | Decision Trees | Planned |
| 10 | Random Forest | Optional |
| 11 | Model Optimization | Planned |
| 12 | Final Research Report | Planned |

## Models

The following algorithms will be investigated:

| Model | Purpose |
|---|---|
| Dummy Classifier | Establish baseline performance |
| Logistic Regression | Evaluate a linear classification model |
| Decision Tree | Explore nonlinear decision boundaries |
| Random Forest | Evaluate ensemble learning |

## Evaluation Metrics

Malignant tumors will be treated as the positive class
when calculating binary classification metrics.

- Accuracy
- Precision
- Recall (Sensitivity)
- Specificity
- F1-score
- ROC-AUC
- Average Precision
- Confusion Matrix

Particular attention will be given to false negative predictions
and the effect of classification thresholds.

Model selection and hyperparameter tuning will be performed
using training data and cross-validation. The held-out test
set will be reserved for final evaluation.

## Project Structure

```text
oncology-ml-lab/
├── data/
│   ├── raw/                 # Original dataset
│   └── processed/           # Transformed data
├── notebooks/               # Research notebooks
├── src/
│   └── oncology_ml_lab/     # Reusable Python modules
├── models/                  # Trained model artifacts
├── reports/
│   └── figures/             # Research visualizations
├── tests/                   # Automated tests
├── pyproject.toml           # Project configuration
├── uv.lock                  # Locked dependencies
└── README.md
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Programming language |
| NumPy | Numerical computing |
| Pandas | Data manipulation |
| SciPy | Statistical analysis |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| JupyterLab | Interactive research |
| uv | Dependency management |
| Ruff | Linting and formatting |
| pytest | Automated testing |

## Getting Started

### Prerequisites

- Git
- uv

### Clone the repository

```bash
git clone https://github.com/xrenosoma/oncology-ml-lab.git
cd oncology-ml-lab
```

### Install dependencies

```bash
uv sync --locked
```

### Launch JupyterLab

```bash
uv run jupyter lab
```

### Run code quality checks

```bash
uv run ruff check .
uv run ruff format --check .
```

### Run tests

```bash
uv run pytest -v
```

The test suite will be developed alongside the research modules.

## Reproducibility

The project aims to ensure reproducible experiments through:

- Locked dependency versions.
- Controlled random seeds.
- Reproducible dataset splitting.
- Consistent preprocessing pipelines.
- Version-controlled source code.
- Documented experimental procedures.
- Automated data validation and testing.

## Results

Experimental results will be published after model development
and evaluation are completed.

## Limitations

This research uses a relatively small, publicly available
dataset. Performance on this dataset does not establish
clinical validity or generalization to other populations.

## Disclaimer

This project is intended for educational and research purposes
only. It must not be used for clinical diagnosis or medical
decision-making.

## References

Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993).
Breast Cancer Wisconsin (Diagnostic) [Dataset].
UCI Machine Learning Repository.

https://doi.org/10.24432/C5DW2B

## Author

**Timofey Avdeev**

[GitHub](https://github.com/xrenosoma)