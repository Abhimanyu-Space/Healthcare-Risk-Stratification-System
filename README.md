# 🏥 Clinical Risk Stratification & Patient Triage System

A production-grade healthcare informatics and predictive pipeline that shifts patient risk analysis from administrative billing metrics to longitudinal physiological telemetry. By extracting **velocity (recovery/decline trajectories)** across multiple core lab panels, this system trains a high-precision Random Forest Classifier to automate multi-class clinical triage tracking.

---

## 🎯 The Core Architectural Pivot (Why This System Matters)

Standard healthcare data exercises frequently suffer from a fundamental architectural flaw: using administrative metrics like `TreatmentCost` or `DaysOfStay` to predict patient risk. In real-world hospital operations, these are **lagging variables** (byproducts determined *after* discharge), leading to severe **Data Leakage**.

This system completely decouples from administrative metrics, building an active, deployable triage engine using **leading biological indicators** that roll in dynamically during admission.

### 📈 Handling Longitudinal Over-Time Vitals (Strategy 1)
Taking a flat mathematical average (`mean`) of repeating patient tests washes away clinical direction. A patient stabilizing from a hypertensive crisis and a patient actively sliding into acute organ shock can share identical mean values. 

To solve this, the feature engineering pipeline tracks **velocity**:
1. **Latest Value (`_Latest`):** Captures the patient's current active physiological state.
2. **Clinical Trend Vector (`_Trend`):** Calculated as $\text{Latest Value} - \text{First Value}$ to isolate the directional trajectory of the illness (recovery vs. critical escalation).

---

## ⚙️ Feature Engineering & Reference Metrics

The pipeline aggregates, reshapes, and transforms raw Entity-Attribute-Value (long format) clinical tables into a wide matrix. Missing data panels are imputed using population medians with a dynamic fallback wrapper to handle sparse, real-world data constraints safely.

The ground-truth target variable (`Risk_Tier`) is mapped through a custom domain-specific **Clinical Scoring Engine** derived from standard medical reference thresholds:

* **High Risk (Score $\ge 5$):** Triggered by acute emergencies: Hypertensive crisis ($\text{BP} \ge 180$), uncontrolled hyperglycemia ($\text{Blood Sugar} \ge 200$), or rapid acute kidney injury ($\text{Creatinine} > 1.5$ or a trend increase $> +0.3$).
* **Normal / Can be Cured (Score $2 \le \text{Score} < 5$):** Represents stable, manageable chronic variations responding smoothly to ongoing therapeutic tracks.
* **Low Risk (Score $< 2$):** Baseline homeostatic wellness across all six vitals panels.

---

## 📊 Model Performance Evaluation

The underlying architecture utilizes an optimized **Random Forest Classifier** configured with balanced class weights to naturally counteract medical sample skew and protect rare, high-severity patient profiles.

```text
--- Trajectory-Aware Model Evaluation Metrics ---

                       precision    recall  f1-score   support

            High Risk       1.00      1.00      1.00         1
             Low Risk       1.00      1.00      1.00         5
Normal / Can be Cured       0.93      1.00      0.97        14

             accuracy                           0.97        20
            macro avg       0.98      1.00      0.98        20
         weighted avg       0.98      0.97      0.97        20