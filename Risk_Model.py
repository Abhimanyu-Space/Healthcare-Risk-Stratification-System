import streamlit as st
import pandas as pd
import joblib

# Set page configuration for a premium corporate look
st.set_page_config(page_title="Clinical Triage Dashboard", layout="wide")

# Load your polished, high-precision training model brain container
@st.cache_resource
def load_clinical_model():
    return joblib.load('Risk_Model1.pkl')

try:
    model = load_clinical_model()
except Exception as e:
    st.error("Error loading 'Risk_Model1.pkl'. Please ensure you have executed all cells in your Jupyter notebook to generate the model file.")
    st.stop()

st.title("🏥 Clinical Risk Stratification & Patient Triage System")
st.markdown("""
This production-grade predictive engine analyzes longitudinal physiological telemetry. 
By calculating **clinical trajectories (velocity)** across core panels, it flags potential multi-organ crises and automates patient triage tracking.
""")

st.divider()

# Structure the input UI using layout columns
col1, col2, col3 = st.columns(3)

with col1:
    st.header("Patient Demographics")
    age = st.number_input("Patient Age (Years)", min_value=0, max_value=120, value=45)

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

# Triage execution block
if st.button("Execute Clinical Risk Prediction", use_container_width=True):
    
    # BACKEND FEATURE ENGINEERING: Calculate the identical Delta/Trend vectors the model expects
    bp_trend = bp_latest - bp_first
    sugar_trend = sugar_latest - sugar_first
    chol_trend = chol_latest - chol_first
    creat_trend = creat_latest - creat_first
    hemo_trend = hemo_latest - hemo_first
    vit_trend = vit_latest - vit_first
    
    # Construct input dataframe matching exact column names used during model training
   # Construct input dataframe matching the exact calculated metrics
    input_data = pd.DataFrame([{
        'Age': age,
        'Blood Pressure_Latest': bp_latest,
        'Blood Sugar_Latest': sugar_latest,
        'Cholesterol_Latest': chol_latest,
        'Creatinine_Latest': creat_latest,
        'Hemoglobin_Latest': hemo_latest,
        'Vitamin D_Latest': vit_latest,
        'Blood Pressure_Trend': bp_trend,
        'Blood Sugar_Trend': sugar_trend,
        'Cholesterol_Trend': chol_trend,
        'Creatinine_Trend': creat_trend,
        'Hemoglobin_Trend': hemo_trend,
        'Vitamin D_Trend': vit_trend
    }])
    
    # Reorder columns to ensure exact architectural matrix match for Random Forest execution
    expected_order = [
        'Age', 
        'Blood Pressure_Latest', 'Blood Sugar_Latest', 'Cholesterol_Latest', 
        'Creatinine_Latest', 'Hemoglobin_Latest', 'Vitamin D_Latest', 
        'Blood Pressure_Trend', 'Blood Sugar_Trend', 'Cholesterol_Trend', 
        'Creatinine_Trend', 'Hemoglobin_Trend', 'Vitamin D_Trend'
    ]
    
    input_data = input_data[expected_order]
    
    # Compute operational classification state and probabilities
    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]
    classes = model.classes_
    
    # Match specific probabilities to classes for clean evaluation metrics display
    prob_dict = dict(zip(classes, probabilities))
    
    # Visual status alerting based on final risk tier output
    st.subheader("📊 Analysis Output & Triaging Diagnostics")
    
    if prediction == 'High Risk':
        st.error(f"⚠️ **Triage Status: HIGH RISK DETECTED**")
        st.markdown("🚨 **Clinical Directive:** Immediate critical care intervention recommended. Multi-organ indicators suggest severe acute instability.")
    elif prediction == 'Normal / Can be Cured':
        st.warning(f"⚡ **Triage Status: NORMAL / CAN BE CURED (Moderate Risk)**")
        st.markdown("📋 **Clinical Directive:** Routine management and inpatient floor tracking. Patient shows stable variations responding to targeted therapeutic tracks.")
    else:
        st.success(f"✅ **Triage Status: LOW RISK (Baseline Stable)**")
        st.markdown("🟢 **Clinical Directive:** Discharges or outpatient preventive tracking supported. Core baseline physiological parameters within safe guidelines.")

    # Render a detailed breakdown of calculated probabilities for the clinical user interface
    st.write("### Prediction Confidence Distribution Matrix:")
    prob_df = pd.DataFrame({
        'Risk Tier Category': prob_dict.keys(),
        'Model Probability Confidence': [f"{round(val * 100, 2)}%" for val in prob_dict.values()]
    })
    st.dataframe(prob_df, hide_index=True)