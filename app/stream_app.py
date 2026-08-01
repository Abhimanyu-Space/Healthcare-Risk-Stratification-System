import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Clinical Triage Dashboard", layout="wide")

@st.cache_resource
def load_clinical_model():
    model = joblib.load('../model/Random_Risk_Model_Balanced.pkl')
    feature_cols = joblib.load('../model/feature_cols.pkl')
    return model, feature_cols

try:
    model, feature_cols = load_clinical_model()
except Exception as e:
    st.error("Error loading the model files. Please run all cells in the notebook first to generate 'Random_Risk_Model_Balanced.pkl' and 'feature_cols.pkl'.")
    st.stop()

st.title("🏥 Clinical Risk Stratification & Patient Triage System")
st.markdown("""
This engine analyzes longitudinal lab trajectories (first vs. latest reading) across
six core panels, combined with the patient's diagnosis, to flag potential risk tier:
**High Risk**, **Normal / Can be Cured**, or **Low Risk**.

⚠️ Class project demo — trained on a small, partly synthetic dataset. Not a clinical
decision tool.
""")

st.divider()

DIAGNOSES = ['Hypertension','Diabetes','Heart Disease','Asthma','Stroke','COPD',
             'Cancer','Arthritis','Kidney Disease','Liver Disease','Other / Unknown']

col1, col2, col3 = st.columns(3)

with col1:
    st.header("Patient Info")
    age = st.number_input("Patient Age (Years)", min_value=0, max_value=120, value=45)
    diagnosis = st.selectbox("Diagnosis (if known)", DIAGNOSES, index=len(DIAGNOSES)-1)

with col2:
    st.header("Initial Baseline Panels (First)")
    bp_first = st.number_input("Initial Blood Pressure (mmHg)", min_value=50, max_value=250, value=120)
    sugar_first = st.number_input("Initial Blood Sugar (mg/dL)", min_value=40, max_value=500, value=90)
    creat_first = st.number_input("Initial Creatinine (mg/dL)", min_value=0.1, max_value=10.0, value=1.0, step=0.1)
    hemo_first = st.number_input("Initial Hemoglobin (g/dL)", min_value=2.0, max_value=25.0, value=14.0, step=0.1)
    vit_first = st.number_input("Initial Vitamin D (ng/mL)", min_value=5.0, max_value=150.0, value=30.0, step=1.0)
    chol_first = st.number_input("Initial Cholesterol (mg/dL)", min_value=100, max_value=400, value=180)

with col3:
    st.header("Current Diagnostics (Latest)")
    bp_latest = st.number_input("Latest Blood Pressure (mmHg)", min_value=50, max_value=250, value=125)
    sugar_latest = st.number_input("Latest Blood Sugar (mg/dL)", min_value=40, max_value=500, value=95)
    creat_latest = st.number_input("Latest Creatinine (mg/dL)", min_value=0.1, max_value=10.0, value=1.1, step=0.1)
    hemo_latest = st.number_input("Latest Hemoglobin (g/dL)", min_value=2.0, max_value=25.0, value=13.8, step=0.1)
    vit_latest = st.number_input("Latest Vitamin D (ng/mL)", min_value=5.0, max_value=150.0, value=31.0, step=1.0)
    chol_latest = st.number_input("Latest Cholesterol (mg/dL)", min_value=100, max_value=400, value=185)

st.divider()

if st.button("Execute Clinical Risk Prediction", use_container_width=True):

    row = {
        'Age': age,
        'Blood Pressure_Latest': bp_latest, 'Blood Pressure_Trend': bp_latest - bp_first,
        'Blood Sugar_Latest': sugar_latest, 'Blood Sugar_Trend': sugar_latest - sugar_first,
        'Cholesterol_Latest': chol_latest, 'Cholesterol_Trend': chol_latest - chol_first,
        'Creatinine_Latest': creat_latest, 'Creatinine_Trend': creat_latest - creat_first,
        'Hemoglobin_Latest': hemo_latest, 'Hemoglobin_Trend': hemo_latest - hemo_first,
        'Vitamin D_Latest': vit_latest, 'Vitamin D_Trend': vit_latest - vit_first,
    }
    # one-hot diagnosis columns -- matches pd.get_dummies(..., prefix='Dx') from training
    for col in feature_cols:
        if col.startswith('Dx_'):
            row[col] = 1 if col == f'Dx_{diagnosis}' else 0

    input_data = pd.DataFrame([row])
    # fill any feature the training set had that this form doesn't (shouldn't happen, but stay safe)
    for col in feature_cols:
        if col not in input_data.columns:
            input_data[col] = 0
    input_data = input_data[feature_cols]

    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]
    classes = model.classes_
    prob_dict = dict(zip(classes, probabilities))

    st.subheader("📊 Analysis Output & Triaging Diagnostics")

    if prediction == 'High Risk':
        st.error("⚠️ **Triage Status: HIGH RISK DETECTED**")
        st.markdown("🚨 **Clinical Directive:** Immediate critical care intervention recommended. Multi-organ indicators suggest severe acute instability.")
    elif prediction == 'Normal / Can be Cured':
        st.warning("⚡ **Triage Status: NORMAL / CAN BE CURED (Moderate Risk)**")
        st.markdown("📋 **Clinical Directive:** Routine management and inpatient floor tracking.")
    else:
        st.success("✅ **Triage Status: LOW RISK (Baseline Stable)**")
        st.markdown("🟢 **Clinical Directive:** Discharge or outpatient preventive tracking supported.")

    st.write("### Prediction Confidence Distribution Matrix:")
    prob_df = pd.DataFrame({
        'Risk Tier Category': prob_dict.keys(),
        'Model Probability Confidence': [f"{round(val * 100, 2)}%" for val in prob_dict.values()]
    })
    st.dataframe(prob_df, hide_index=True)

    st.caption("Model: Random Forest (300 trees, class_weight='balanced') trained with SMOTE-balanced classes on augmented lab-trend data. Test accuracy ≈85%, macro F1 ≈0.71. High Risk remains the hardest class to call reliably (only 24 of 200 patients) — treat its predictions with the most caution.")
