# 🏥 Clinical Risk Stratification & Patient Triage System

A machine learning pipeline for predicting patient risk levels using longitudinal clinical laboratory data. The project combines SQL, Python, feature engineering, and Random Forest classification to assist early patient triage based on physiological trends rather than administrative outcomes.

---

# Project Overview

This project focuses on identifying patient risk using laboratory measurements collected over time.

Unlike many healthcare datasets that rely on variables such as Treatment Cost or Length of Stay (which introduce data leakage), this project only uses clinical indicators available during patient monitoring.

The complete workflow includes:

- SQL-based data extraction
- Data cleaning and preprocessing
- Longitudinal feature engineering
- Clinical risk score generation
- Machine learning model training
- Model serialization for deployment

---

# Dataset

The project uses four relational datasets:

- patients.csv
- labs.csv
- diagnoses.csv
- outcomes.csv

These datasets are merged using PatientID to create a complete patient profile.

---

# Feature Engineering

The pipeline transforms repeated laboratory measurements into clinically meaningful features.

For every laboratory test:

- First recorded value
- Latest recorded value
- Trend = Latest − First

This preserves disease progression instead of averaging measurements.

Examples:

```
BloodPressure_Latest
BloodPressure_Trend
BloodSugar_Latest
Creatinine_Trend
```

Missing laboratory values are imputed using median values.

---

# Risk Classification

Patients are categorized into three clinical risk groups:

| Risk Level | Description |
|------------|-------------|
| High Risk | Requires immediate medical attention |
| Normal / Can be Cured | Moderate clinical condition |
| Low Risk | Stable patient |

The target labels are generated using a clinical scoring system based on laboratory thresholds.

---

# Machine Learning Model

Algorithm:

- Random Forest Classifier

Libraries:

- Pandas
- NumPy
- Scikit-learn
- Joblib

The model is trained using engineered laboratory features while intentionally excluding leakage-prone variables such as:

- Treatment Cost
- Days of Stay

---

# Current Model Performance

Latest evaluation:

```
Notice:
Small class size detected (1 patient).
Splitting data without hard stratification constraint.
```

```
Accuracy: 97%

Class-wise Performance

High Risk
Precision : 0.97
Recall    : 1.00
F1 Score  : 0.99

Normal / Can be Cured
Precision : 0.00
Recall    : 0.00
F1 Score  : 0.00
```

The high overall accuracy is primarily due to severe class imbalance. Since one class contains very few samples, macro-average metrics are not yet reliable.

---

# Current Limitations

- Small dataset
- Severe class imbalance
- Only one sample available for one class during evaluation
- Model performance should not be interpreted as clinically deployable

---

# Future Improvements

- Increase dataset size
- Collect more balanced patient records
- Perform Stratified K-Fold Cross Validation
- Apply SMOTE or class-balanced resampling
- Hyperparameter optimization
- Add SHAP explainability
- Deploy using Streamlit

---

# Project Structure

```
SQL_Project_Risk_Stratification/

│
├── Data/
├── SQL Queries/
├── Risk_Model1.ipynb
├── Risk_Model1.pkl
├── README.md
└── requirements.txt
```

---

# Tech Stack

- Python
- SQL Server
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Jupyter Notebook
- Git
- GitHub

---

# Author

**Abhimanyu Chauhan**

B.Tech Computer Science Engineering

IIIT Manipur