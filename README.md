# 🏥 TriageAI Pro — Intelligent Patient Triage Classification System

> **An end-to-end Machine Learning pipeline for predicting patient triage levels using clinical data, featuring 11 classification models and a premium AI-powered web dashboard.**

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-Academic-blueviolet)]()

---

## 📌 Project Overview

**TriageAI Pro** is a comprehensive machine learning project that classifies patients into **four triage levels** (Critical, High, Medium, Low) based on clinical features such as blood pressure, cholesterol, heart rate, glucose levels, and patient history.

The project is structured around a **Jupyter Notebook** (`Triage.ipynb`) that serves as the main development pipeline — covering everything from data exploration to model evaluation — accompanied by a **Streamlit web dashboard** for real-time predictions.

### 🎯 Triage Levels

| Level | Color | Description |
|-------|-------|-------------|
| 🔴 **Critical** | Red | Immediate medical attention required |
| 🟠 **High** | Orange | Urgent care needed |
| 🟡 **Medium** | Yellow | Standard priority |
| 🟢 **Low** | Green | Non-urgent, stable condition |

---

## 📓 Main Notebook — `Triage.ipynb`

The Jupyter notebook is the **core of this project** and contains the full ML pipeline:

### Pipeline Stages

1. **📦 Data Loading** — Loading `patient_priority.csv` (~7,000 patient records)
2. **🔍 Data Exploration** — Shape, types, null values, descriptive statistics
3. **📊 Data Visualization**
   - Feature histograms and distributions
   - Correlation heatmap
   - Univariate & bivariate analysis
   - Boxplots for outlier detection
   - Gender & triage distribution charts
   - PCA visualization
4. **🔧 Feature Engineering**
   - Skewness detection & log transformation
   - Ordinal encoding for categorical features
   - Age/cholesterol/glucose binning
   - Interaction features (e.g., `hyper_glucose`)
5. **🧠 Model Training** — 11 classification algorithms trained and saved:
   - Decision Tree
   - Random Forest
   - Extra Trees
   - Gradient Boosting
   - HistGradientBoosting
   - AdaBoost
   - K-Nearest Neighbors (KNN)
   - Logistic Regression
   - Linear SVM
   - RBF SVM
   - Gaussian Naive Bayes
6. **📈 Model Evaluation** — Accuracy, Precision, Recall, F1-Score, Confusion Matrix for all models

---

## 🖥️ Web Dashboard — TriageAI Pro

A premium **Streamlit** web app with 4 interactive tabs:

| Tab | Description |
|-----|-------------|
| 🏥 **Triage Prediction** | Enter patient data → get real-time triage prediction with confidence scores, radar risk profile, and clinical explanation |
| 📊 **Analytics** | Dataset exploration with distribution charts, age-triage breakdown, and correlation heatmap |
| 🔬 **Model Comparison** | Run all 9 models simultaneously on the same patient and compare results |
| 📋 **Patient History** | Session-based prediction log with export to CSV |

### ▶️ Run the Dashboard

```bash
pip install streamlit plotly scikit-learn pandas joblib reportlab
streamlit run triage.py
```

---

## 📁 Project Structure

```
TriageAI-Pro/
├── Triage.ipynb              # 📓 Main notebook (full ML pipeline)
├── triage.py                 # 🖥️ Streamlit web dashboard
├── styles.py                 # 🎨 CSS design system
├── translations.py           # 🌍 Arabic/English translations
├── patient_priority.csv      # 📊 Full dataset (~7,000 records)
├── train_set.csv             # 🔀 Training split
├── test_set.csv              # 🔀 Test split
├── extra_trees_model.pkl     # 🧠 Trained models
├── random_forest_model.pkl
├── decision_tree_model.pkl
├── knn_model.pkl
├── logistic_regression_model.pkl
├── linear_svm_model.pkl
├── rbf_svm_model.pkl
├── adaboost_model.pkl
├── gradient_boosting_model.pkl
├── histgradientboosting_model.pkl
├── gaussian_naive_bayes_model.pkl
├── triage_palette.png        # 📸 Visualization outputs
├── triage_pca.png
└── README.md
```

---

## 📊 Dataset Features

| Feature | Type | Description |
|---------|------|-------------|
| `age` | Numeric | Patient age |
| `gender` | Categorical | Male / Female |
| `chest pain type` | Categorical | typical, atypical, non-anginal, asymptomatic |
| `blood pressure` | Numeric | Systolic blood pressure (mmHg) |
| `cholesterol` | Numeric | Serum cholesterol (mg/dL) |
| `max heart rate` | Numeric | Maximum heart rate achieved |
| `exercise angina` | Categorical | Exercise-induced angina (Yes/No) |
| `plasma glucose` | Numeric | Fasting plasma glucose (mg/dL) |
| `skin_thickness` | Numeric | Triceps skin fold thickness (mm) |
| `insulin` | Numeric | Serum insulin (μU/mL) |
| `bmi` | Numeric | Body Mass Index |
| `diabetes_pedigree` | Numeric | Diabetes pedigree function |
| `hypertension` | Categorical | History of hypertension (Yes/No) |
| `heart_disease` | Categorical | History of heart disease (Yes/No) |
| `smoking_status` | Categorical | never smoked, formerly smoked, smokes, Unknown |
| `triage` | Target | red, orange, yellow, green |

---

## 🛠️ Requirements

- Python 3.8+
- pandas, numpy, matplotlib, seaborn
- scikit-learn, joblib
- streamlit, plotly
- reportlab (PDF export)
- shap (optional, for explainability)

---

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone <repo-url>
cd TriageAI-Pro

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the notebook (main pipeline)
jupyter notebook Triage.ipynb

# 4. Launch the web dashboard
streamlit run triage.py
```

---

## 🌍 Bilingual Support

The web dashboard supports both **English** and **Arabic** with full RTL layout.

---

<div align="center">

**⚠️ FOR ACADEMIC PURPOSES ONLY**

*This project is developed for educational and research purposes. It is not intended for clinical use.*

</div>
