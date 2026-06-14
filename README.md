# Diabetes Prediction Dashboard

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An end-to-end **Machine Learning** project that predicts diabetes risk using the **Pima Indians Diabetes Dataset**. Includes a step-by-step Python pipeline and an interactive Streamlit dashboard.

**Owner:** [Datamint](LICENSE)  
**License:** MIT License — Copyright (c) 2026 Datamint

---

## Overview

This project is designed for Data Science learning and portfolio use. Each step is a separate, well-commented Python script that walks through the full ML workflow — from raw data to a deployed prediction dashboard.

| Item | Details |
|------|---------|
| **Dataset** | Pima Indians Diabetes Dataset |
| **Records** | 768 patients |
| **Features** | 8 health measurements |
| **Target** | Diabetes outcome (0 = No, 1 = Yes) |
| **Best Model** | Random Forest (~78% accuracy) |

---

## Features

- Step-by-step pipeline (Setup → Understanding → Cleaning → EDA → Training → Evaluation)
- Three ML models compared: Logistic Regression, Random Forest, SVM
- Automated data cleaning (invalid zero handling + median imputation)
- EDA visualizations saved as PNG charts
- Interactive Streamlit dashboard for live predictions
- One-click Windows quick start via batch scripts

---

## Project Structure

```
Diabetes Prediction Dashboard/
├── diabetes.csv                  # Raw dataset
├── config.py                     # Shared paths and settings
├── src/
│   └── data_processing.py        # Reusable load & clean functions
├── step1_setup.py                # Environment & data loading check
├── step2_data_understanding.py   # Dataset exploration
├── step3_data_cleaning.py        # Handle missing zeros, imputation
├── step4_eda.py                  # Visualizations & analysis
├── step5_model_training.py       # Train & compare ML models
├── step6_model_evaluation.py     # Metrics, confusion matrix, ROC
├── run_pipeline.py               # Run all steps at once
├── app.py                        # Streamlit prediction dashboard
├── START.bat                     # One-click quick start (Windows)
├── run_bat/                      # Windows batch scripts
│   ├── quick_start.bat           # Install + pipeline + dashboard
│   ├── setup.bat                 # Install dependencies only
│   ├── run_pipeline.bat          # Run Steps 1-6 only
│   └── run_dashboard.bat         # Launch dashboard only
├── models/                       # Saved model & scaler (generated)
├── outputs/                      # Cleaned data & plots (generated)
├── LICENSE                       # MIT License — Datamint
└── README.md
```

---

## Dataset

| Column | Description |
|--------|-------------|
| Pregnancies | Number of times pregnant |
| Glucose | Plasma glucose concentration (mg/dL) |
| BloodPressure | Diastolic blood pressure (mm Hg) |
| SkinThickness | Triceps skin fold thickness (mm) |
| Insulin | 2-Hour serum insulin (mu U/ml) |
| BMI | Body mass index (kg/m^2) |
| DiabetesPedigreeFunction | Genetic diabetes score |
| Age | Age in years |
| **Outcome** | **Target: 0 = No diabetes, 1 = Diabetes** |

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the full pipeline

```bash
python run_pipeline.py
```

Or run each step individually:

```bash
python step1_setup.py
python step2_data_understanding.py
python step3_data_cleaning.py
python step4_eda.py
python step5_model_training.py
python step6_model_evaluation.py
```

### 3. Launch the dashboard

```bash
streamlit run app.py
```

Open the URL shown in the terminal (usually `http://localhost:8501`).

### Quick Start (Windows)

Double-click **`START.bat`** in the project root, or use the scripts in **`run_bat/`**:

| File | What it does |
|------|--------------|
| `run_bat/quick_start.bat` | Install packages → run pipeline → open dashboard |
| `run_bat/setup.bat` | Install dependencies only |
| `run_bat/run_pipeline.bat` | Run Steps 1–6 only |
| `run_bat/run_dashboard.bat` | Launch dashboard (trains model first if needed) |

---

## Pipeline Overview

| Step | Script | What it does |
|------|--------|--------------|
| 1 | `step1_setup.py` | Verify environment and load data |
| 2 | `step2_data_understanding.py` | Shape, types, stats, target distribution |
| 3 | `step3_data_cleaning.py` | Replace invalid zeros, median imputation |
| 4 | `step4_eda.py` | Histograms, heatmap, box plots, scatter |
| 5 | `step5_model_training.py` | Train Logistic Regression, Random Forest, SVM |
| 6 | `step6_model_evaluation.py` | Accuracy, ROC-AUC, confusion matrix |

---

## Models

Three classifiers are compared on an 80/20 stratified train/test split:

| Model | Scaling | Notes |
|-------|---------|-------|
| Logistic Regression | Yes | Fast, interpretable baseline |
| Random Forest | No | Best accuracy on this dataset |
| SVM (RBF kernel) | Yes | Strong non-linear classifier |

The best model by test accuracy is saved to `models/diabetes_model.pkl`.

---

## Dashboard

The Streamlit app (**Datamint** branded dark theme) includes **9 pages**:

| Page | Description |
|------|-------------|
| **Home** | KPI overview, model performance chart, quick navigation |
| **Smart Predict** | Sliders, patient presets, circular risk gauge, personalized tips |
| **Risk Analyzer** | Feature contribution chart, population comparison |
| **Batch Predict** | Upload CSV, score multiple patients, download results |
| **History** | Session prediction log with CSV export and risk trend chart |
| **Model Studio** | Interactive model comparison, confusion matrix, evaluation plots |
| **Analytics** | Interactive Plotly charts — distributions, correlations, scatter |
| **Health Guide** | Prevention tips, reference ranges, personalized recommendations |
| **About** | Project info, pipeline steps, Datamint & license details |

---

## Tech Stack

- **Python** — Core language
- **pandas / NumPy** — Data processing
- **scikit-learn** — Machine learning
- **matplotlib / seaborn** — Visualizations
- **Streamlit** — Interactive dashboard
- **joblib** — Model persistence

---

## Disclaimer

This project is for **educational purposes only**. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for medical decisions.

---

## License

This project is licensed under the **MIT License**.

Copyright (c) 2026 **Datamint**

See the [LICENSE](LICENSE) file for full details.

---

## Author

**Datamint**

For questions, contributions, or feedback, please open an issue or contact Datamint.
