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

Latest evaluation (200 patients, augmented labs, SMOTE-balanced training set):

```
Class counts before SMOTE: {'Normal / Can be Cured': 110, 'Low Risk': 66, 'High Risk': 24}
Class counts after SMOTE (train only): {'Low Risk': 88, 'Normal / Can be Cured': 88, 'High Risk': 88}

                       precision    recall  f1-score   support

            High Risk       0.50      0.20      0.29         5
             Low Risk       0.93      1.00      0.96        13
Normal / Can be Cured       0.83      0.91      0.87        22

             accuracy                           0.85        40
```

Every class now has real support. High Risk is still the hardest to call (only 24 of
200 patients even after augmentation) -- that's a real reflection of how strict the
scoring rule is, not a leftover data bug.

# Current Limitations

- `data/labs.csv` now contains synthetic readings (clearly tagged `DataSource`) used to
  fill in missing trend history -- this is a class-project augmentation technique, not
  real additional patient data
- High Risk (24 patients) is still the smallest class -- SMOTE helps training but real
  additional High Risk patients would help more than synthetic oversampling ever can
- `TreatmentCost` and patient `Name` are original synthetic fields, not clinically
  meaningful -- kept for schema compatibility but not used as model features

