"""

Diabetes Prediction Dashboard

Datamint — Interactive ML health analytics platform

"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import json

from datetime import datetime

from io import StringIO



import joblib

import pandas as pd

import plotly.express as px

import plotly.graph_objects as go

import streamlit as st



from config import FEATURE_COLUMNS, METRICS_PATH, MODEL_PATH, PLOTS_DIR, SCALER_PATH, TARGET_COLUMN

from src.data_processing import clean_data, load_data

from src.prediction_utils import (

    FEATURE_LABELS,

    FEATURE_RANGES,

    PATIENT_PRESETS,

    compare_to_population,

    compute_feature_contributions,

    generate_health_tips,

    get_bmi_category,

    get_risk_level,

    inputs_to_dataframe,

    run_prediction,

)

from src.ui.components import (

    apply_theme,

    render_footer,

    render_hero,

    render_metric_card,

    render_risk_gauge,

    render_sidebar_branding,

    render_tip,

)



# =============================================================================

# PAGE CONFIG

# =============================================================================

st.set_page_config(

    page_title="Datamint | Diabetes Prediction",

    page_icon="🩺",

    layout="wide",

    initial_sidebar_state="expanded",

)



apply_theme()



# =============================================================================

# SESSION STATE

# =============================================================================

if "history" not in st.session_state:

    st.session_state.history = []

if "last_prediction" not in st.session_state:

    st.session_state.last_prediction = None





# =============================================================================

# DATA LOADERS

# =============================================================================

@st.cache_resource

def load_model_and_scaler():

    if not MODEL_PATH.exists():

        return None, None, None

    model = joblib.load(MODEL_PATH)

    scaler = joblib.load(SCALER_PATH)

    with open(METRICS_PATH, encoding="utf-8") as f:

        metrics = json.load(f)

    return model, scaler, metrics





@st.cache_data

def load_dataset_stats():

    return clean_data(load_data())





model, scaler, metrics = load_model_and_scaler()

df_stats = load_dataset_stats()

medians = df_stats[FEATURE_COLUMNS].median().to_dict()



# Local copy of presets with dynamic median profile
PRESETS = {
    **PATIENT_PRESETS,
    "Dataset Median": {
        k: (int(v) if k not in ("DiabetesPedigreeFunction", "BMI") else float(v))
        for k, v in medians.items()
    },
}



# =============================================================================

# SIDEBAR NAVIGATION

# =============================================================================

render_sidebar_branding(metrics)



PAGES = {

    "🏠 Home": "home",

    "🔮 Smart Predict": "predict",

    "📊 Risk Analyzer": "analyzer",

    "📁 Batch Predict": "batch",

    "📜 History": "history",

    "🤖 Model Studio": "model",

    "📈 Analytics": "analytics",

    "💡 Health Guide": "guide",

    "ℹ️ About": "about",

}



page_label = st.sidebar.radio("Navigate", list(PAGES.keys()))

page = PAGES[page_label]



st.sidebar.markdown("---")

st.sidebar.caption("Pima Indians Dataset · 768 records · 8 features")



if model is None and page not in ("home", "about", "analytics"):

    st.error("Model not found. Run `python step5_model_training.py` or double-click `START.bat`.")

    st.stop()



# =============================================================================

# HELPERS

# =============================================================================

def save_to_history(input_data, prediction, risk_pct):

    entry = {

        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "prediction": "Diabetes" if prediction == 1 else "No Diabetes",

        "risk_pct": round(risk_pct, 1),

        **{FEATURE_LABELS.get(c, c): input_data.iloc[0][c] for c in FEATURE_COLUMNS},

    }

    st.session_state.history.insert(0, entry)

    st.session_state.last_prediction = entry





def render_input_form(key_prefix: str = "main"):

    """Render patient input form with presets and sliders."""

    st.markdown("##### Quick Profiles")

    preset_cols = st.columns(len(PRESETS))

    selected_preset = None

    for i, (name, _) in enumerate(PRESETS.items()):

        if preset_cols[i].button(name, key=f"{key_prefix}_preset_{name}", use_container_width=True):

            selected_preset = name



    defaults = PRESETS[selected_preset] if selected_preset else medians



    st.markdown("##### Patient Measurements")

    c1, c2 = st.columns(2)

    values = {}



    fields = [

        ("Pregnancies", 0, 20, int, 1),

        ("Glucose", 44, 200, int, 1),

        ("BloodPressure", 40, 120, int, 1),

        ("SkinThickness", 5, 60, int, 1),

        ("Insulin", 10, 900, int, 5),

        ("BMI", 15.0, 55.0, float, 0.1),

        ("DiabetesPedigreeFunction", 0.0, 2.5, float, 0.01),

        ("Age", 18, 85, int, 1),

    ]



    for i, (col, lo, hi, dtype, step) in enumerate(fields):

        target = c1 if i % 2 == 0 else c2

        default = defaults[col]

        if dtype == int:

            default = int(default)

        label = FEATURE_LABELS.get(col, col)

        lo_ref, hi_ref, unit = FEATURE_RANGES[col]

        values[col] = target.slider(

            f"{label} ({unit})",

            lo, hi, default, step=step,

            help=f"Healthy ref: {lo_ref}–{hi_ref} {unit}",

            key=f"{key_prefix}_{col}",

        )



    # Live BMI category

    bmi_cat, _ = get_bmi_category(values["BMI"])

    st.caption(f"BMI Category: **{bmi_cat}**")



    return inputs_to_dataframe(values), values





# =============================================================================

# PAGE: HOME

# =============================================================================

if page == "home":

    render_hero(

        "Diabetes Prediction Dashboard",

        "AI-powered risk assessment built on the Pima Indians Diabetes Dataset.",

        "Datamint Health AI",

    )



    k1, k2, k3, k4 = st.columns(4)

    with k1:

        render_metric_card("Patients", str(len(df_stats)), "In dataset")

    with k2:

        render_metric_card("Features", "8", "Health metrics")

    with k3:

        if metrics:

            acc = metrics.get("evaluation", {}).get("accuracy", 0) * 100

            render_metric_card("Accuracy", f"{acc:.1f}%", metrics.get("best_model", ""))

        else:

            render_metric_card("Accuracy", "—", "Train model first")

    with k4:

        rate = df_stats[TARGET_COLUMN].mean() * 100

        render_metric_card("Diabetes Rate", f"{rate:.1f}%", "In population")



    st.markdown("### Explore the Platform")

    nav1, nav2, nav3 = st.columns(3)

    with nav1:

        st.markdown("""<div class="dm-nav-card"><div class="dm-nav-icon">🔮</div>

        <div class="dm-nav-title">Smart Predict</div><div class="dm-nav-desc">

        Enter patient data and get instant AI risk scores with visual gauges.</div></div>""", unsafe_allow_html=True)

    with nav2:

        st.markdown("""<div class="dm-nav-card"><div class="dm-nav-icon">📊</div>

        <div class="dm-nav-title">Risk Analyzer</div><div class="dm-nav-desc">

        See which features drive risk and compare against population norms.</div></div>""", unsafe_allow_html=True)

    with nav3:

        st.markdown("""<div class="dm-nav-card"><div class="dm-nav-icon">📁</div>

        <div class="dm-nav-title">Batch Predict</div><div class="dm-nav-desc">

        Upload a CSV and predict diabetes risk for multiple patients at once.</div></div>""", unsafe_allow_html=True)



    st.markdown("### Quick Start")

    render_tip("Use the sidebar to navigate. Start with **Smart Predict** to run a single prediction, or **Batch Predict** to score an entire CSV file.")



    if metrics and "all_models" in metrics:

        st.markdown("### Model Performance Overview")

        comp = pd.DataFrame(metrics["all_models"])

        fig = px.bar(comp, x="Model", y="Accuracy", color="Model",

                     color_discrete_sequence=["#00d4aa", "#3498db", "#9b59b6"],

                     text=comp["Accuracy"].apply(lambda x: f"{x*100:.1f}%"))

        fig.update_traces(textposition="outside")

        fig.update_layout(

            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",

            font_color="#e8f1f8", yaxis_tickformat=".0%", height=350,

            showlegend=False, margin=dict(t=30, b=30),

        )

        st.plotly_chart(fig, use_container_width=True)



# =============================================================================

# PAGE: SMART PREDICT

# =============================================================================

elif page == "predict":

    render_hero("Smart Predict", "Real-time diabetes risk scoring with AI-powered insights.")



    left, right = st.columns([1.1, 0.9])



    with left:

        input_data, values = render_input_form("predict")



        predict_btn = st.button("🔮 Run Prediction", type="primary", use_container_width=True)



    with right:

        st.markdown("##### Result Panel")

        if predict_btn:

            prediction, probability = run_prediction(model, scaler, metrics, input_data)

            risk_pct = probability[1] * 100

            risk_label, pill_class, _ = get_risk_level(risk_pct)

            save_to_history(input_data, prediction, risk_pct)



            render_risk_gauge(risk_pct, pill_class, risk_label)



            if prediction == 1:

                st.error("⚠️ Prediction: **Diabetes Detected**")

            else:

                st.success("✅ Prediction: **No Diabetes Detected**")



            st.metric("Confidence (No Diabetes)", f"{probability[0]*100:.1f}%")

            st.metric("Confidence (Diabetes)", f"{probability[1]*100:.1f}%")

            st.caption(f"Model: {metrics['best_model']}")

        elif st.session_state.last_prediction:

            lp = st.session_state.last_prediction

            st.info(f"Last prediction: **{lp['prediction']}** ({lp['risk_pct']}% risk) at {lp['timestamp']}")

        else:

            st.markdown("*Enter patient data and click Run Prediction.*")



    if predict_btn:

        st.markdown("---")

        tips = generate_health_tips(input_data, risk_pct)

        st.markdown("##### 💡 Personalized Recommendations")

        for tip in tips:

            render_tip(tip)



# =============================================================================

# PAGE: RISK ANALYZER

# =============================================================================

elif page == "analyzer":

    render_hero("Risk Analyzer", "Understand what drives your prediction and how you compare to the population.")



    input_data, _ = render_input_form("analyzer")



    if st.button("Analyze Risk Factors", type="primary", use_container_width=True):

        prediction, probability = run_prediction(model, scaler, metrics, input_data)

        risk_pct = probability[1] * 100



        a1, a2 = st.columns(2)

        with a1:

            st.markdown("##### Feature Contributions")

            contrib = compute_feature_contributions(model, input_data, df_stats)

            if not contrib.empty:

                fig = px.bar(contrib, x="Contribution", y="Feature", orientation="h",

                             color="Contribution", color_continuous_scale=["#132238", "#00d4aa"])

                fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",

                                  font_color="#e8f1f8", height=400, coloraxis_showscale=False)

                st.plotly_chart(fig, use_container_width=True)

            else:

                st.info("Feature contributions available for tree-based models.")



        with a2:

            st.markdown("##### Population Comparison")

            comparison = compare_to_population(input_data, df_stats)

            st.dataframe(comparison, hide_index=True, use_container_width=True)



            fig2 = px.scatter(comparison, x="Population Median", y="Your Value",

                              text="Feature", size=[abs(v) + 5 for v in comparison["vs Median (%)"]],

                              color="vs Median (%)", color_continuous_scale=["#2ecc71", "#f1c40f", "#e74c3c"])

            fig2.add_trace(go.Scatter(x=[0, 200], y=[0, 200], mode="lines",

                                      line=dict(dash="dash", color="#64748b"), showlegend=False))

            fig2.update_traces(textposition="top center")

            fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",

                               font_color="#e8f1f8", height=400)

            st.plotly_chart(fig2, use_container_width=True)



        st.markdown(f"**Overall Risk Score: {risk_pct:.1f}%**")



# =============================================================================

# PAGE: BATCH PREDICT

# =============================================================================

elif page == "batch":

    render_hero("Batch Predict", "Upload a CSV file to score multiple patients at once.")



    st.markdown("##### Upload CSV")

    st.caption(f"Required columns: {', '.join(FEATURE_COLUMNS)}")



    uploaded = st.file_uploader("Choose a CSV file", type=["csv"])



    sample = df_stats[FEATURE_COLUMNS].head(3)

    st.download_button(

        "⬇ Download Sample CSV Template",

        sample.to_csv(index=False),

        "sample_patients.csv",

        "text/csv",

    )



    if uploaded:

        batch_df = pd.read_csv(uploaded)

        missing = [c for c in FEATURE_COLUMNS if c not in batch_df.columns]

        if missing:

            st.error(f"Missing columns: {', '.join(missing)}")

        else:

            st.dataframe(batch_df.head(), use_container_width=True)



            if st.button("Run Batch Prediction", type="primary"):

                uses_scaling = metrics.get("uses_scaling", True)

                X = batch_df[FEATURE_COLUMNS]

                X_input = scaler.transform(X) if uses_scaling else X



                preds = model.predict(X_input)

                probs = model.predict_proba(X_input)[:, 1]



                result_df = batch_df.copy()

                result_df["Prediction"] = ["Diabetes" if p == 1 else "No Diabetes" for p in preds]

                result_df["Risk %"] = (probs * 100).round(1)



                st.markdown("##### Results")

                st.dataframe(result_df, use_container_width=True)



                st.download_button(

                    "⬇ Download Results CSV",

                    result_df.to_csv(index=False),

                    "batch_predictions.csv",

                    "text/csv",

                )



                fig = px.histogram(result_df, x="Risk %", nbins=20, color_discrete_sequence=["#00d4aa"])

                fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",

                                  font_color="#e8f1f8", title="Risk Score Distribution")

                st.plotly_chart(fig, use_container_width=True)



# =============================================================================

# PAGE: HISTORY

# =============================================================================

elif page == "history":

    render_hero("Prediction History", "Track all predictions made during this session.")



    if not st.session_state.history:

        st.info("No predictions yet. Go to **Smart Predict** to run your first prediction.")

    else:

        hist_df = pd.DataFrame(st.session_state.history)

        st.dataframe(hist_df, use_container_width=True, hide_index=True)



        c1, c2 = st.columns(2)

        c1.download_button("⬇ Export History (CSV)", hist_df.to_csv(index=False), "prediction_history.csv", "text/csv")

        if c2.button("🗑 Clear History"):

            st.session_state.history = []

            st.session_state.last_prediction = None

            st.rerun()



        if len(hist_df) > 1:

            fig = px.line(hist_df.iloc[::-1], x="timestamp", y="risk_pct", markers=True,

                          color_discrete_sequence=["#e74c3c"])

            fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",

                              font_color="#e8f1f8", title="Risk Trend Over Session", xaxis_title="", yaxis_title="Risk %")

            st.plotly_chart(fig, use_container_width=True)



# =============================================================================

# PAGE: MODEL STUDIO

# =============================================================================

elif page == "model":

    render_hero("Model Studio", "Deep dive into model performance and evaluation metrics.")



    m1, m2, m3, m4 = st.columns(4)

    ev = metrics.get("evaluation", {})

    acc = ev.get("accuracy", metrics.get("training_accuracy_on_test_split", 0))

    m1.metric("Best Model", metrics["best_model"])

    m2.metric("Accuracy", f"{acc*100:.2f}%")

    m3.metric("ROC-AUC", f"{ev.get('roc_auc', 0):.4f}")

    m4.metric("Train / Test", f"{metrics['train_samples']} / {metrics['test_samples']}")



    st.markdown("##### Model Comparison")

    comp = pd.DataFrame(metrics["all_models"])

    fig = px.bar(comp, x="Model", y="Accuracy", color="Model",

                 color_discrete_sequence=["#00d4aa", "#3498db", "#9b59b6"],

                 text=comp["Accuracy"].apply(lambda x: f"{x*100:.1f}%"))

    fig.update_traces(textposition="outside")

    fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",

                      font_color="#e8f1f8", yaxis_tickformat=".0%", height=380, showlegend=False)

    st.plotly_chart(fig, use_container_width=True)



    if "confusion_matrix" in ev:

        st.markdown("##### Confusion Matrix")

        cm = ev["confusion_matrix"]

        fig_cm = px.imshow(cm, text_auto=True, color_continuous_scale=["#132238", "#00d4aa"],

                           x=["Pred: No", "Pred: Yes"], y=["Actual: No", "Actual: Yes"])

        fig_cm.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#e8f1f8")

        st.plotly_chart(fig_cm, use_container_width=True)



    plot_col1, plot_col2 = st.columns(2)

    cm_path = PLOTS_DIR / "06_confusion_matrix.png"

    roc_path = PLOTS_DIR / "07_roc_curve.png"

    fi_path = PLOTS_DIR / "08_feature_importance.png"

    if cm_path.exists():

        plot_col1.image(str(cm_path), caption="Confusion Matrix (Static)", use_container_width=True)

    if roc_path.exists():

        plot_col2.image(str(roc_path), caption="ROC Curve", use_container_width=True)

    if fi_path.exists():

        st.image(str(fi_path), caption="Feature Importance", use_container_width=True)



# =============================================================================

# PAGE: ANALYTICS

# =============================================================================

elif page == "analytics":

    render_hero("Analytics", "Interactive exploration of the Pima Indians Diabetes dataset.")



    t1, t2, t3, t4 = st.columns(4)

    t1.metric("Records", len(df_stats))

    t2.metric("Diabetes Cases", int(df_stats[TARGET_COLUMN].sum()))

    t3.metric("Avg Glucose", f"{df_stats['Glucose'].mean():.0f}")

    t4.metric("Avg BMI", f"{df_stats['BMI'].mean():.1f}")



    tab1, tab2, tab3, tab4 = st.tabs(["Distribution", "Correlations", "Outcomes", "EDA Gallery"])



    with tab1:

        feature = st.selectbox("Select Feature", FEATURE_COLUMNS, format_func=lambda x: FEATURE_LABELS.get(x, x))

        fig = px.histogram(df_stats, x=feature, color=TARGET_COLUMN, barmode="overlay",

                           opacity=0.75, color_discrete_map={0: "#2ecc71", 1: "#e74c3c"},

                           labels={TARGET_COLUMN: "Outcome", feature: FEATURE_LABELS.get(feature, feature)})

        fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#e8f1f8")

        st.plotly_chart(fig, use_container_width=True)



    with tab2:

        corr = df_stats.corr(numeric_only=True)

        fig = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", zmin=-1, zmax=1)

        fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#e8f1f8", height=500)

        st.plotly_chart(fig, use_container_width=True)



    with tab3:

        outcome_df = df_stats[TARGET_COLUMN].value_counts().reset_index()

        outcome_df.columns = ["Outcome", "Count"]

        outcome_df["Label"] = outcome_df["Outcome"].map({0: "No Diabetes", 1: "Diabetes"})

        fig = px.pie(outcome_df, values="Count", names="Label", color="Label",

                     color_discrete_map={"No Diabetes": "#2ecc71", "Diabetes": "#e74c3c"}, hole=0.45)

        fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#e8f1f8")

        st.plotly_chart(fig, use_container_width=True)



        fig2 = px.scatter(df_stats, x="Glucose", y="BMI", color=TARGET_COLUMN,

                          color_discrete_map={0: "#2ecc71", 1: "#e74c3c"}, opacity=0.7,

                          labels={TARGET_COLUMN: "Outcome"})

        fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#e8f1f8")

        st.plotly_chart(fig2, use_container_width=True)



    with tab4:

        plot_files = sorted(PLOTS_DIR.glob("*.png")) if PLOTS_DIR.exists() else []

        if plot_files:

            for p in plot_files:

                st.image(str(p), caption=p.stem.replace("_", " ").title(), use_container_width=True)

        else:

            st.info("Run `python step4_eda.py` to generate static EDA plots.")



# =============================================================================

# PAGE: HEALTH GUIDE

# =============================================================================

elif page == "guide":

    render_hero("Health Guide", "Evidence-based tips for diabetes prevention and lifestyle management.")



    g1, g2 = st.columns([1, 1])

    with g1:

        st.markdown("##### 🥗 Nutrition")

        render_tip("Choose whole grains, lean proteins, and high-fiber vegetables. Limit sugary drinks and processed foods.")

        render_tip("Follow the plate method: ½ non-starchy vegetables, ¼ protein, ¼ whole grains.")

        render_tip("Aim for low glycemic index foods to keep blood sugar stable.")



    with g2:

        st.markdown("##### 🏃 Activity & Lifestyle")

        render_tip("Get at least 150 minutes of moderate exercise per week (brisk walking, cycling).")

        render_tip("Maintain a healthy BMI (18.5–24.9). Even modest weight loss reduces risk significantly.")

        render_tip("Manage stress and sleep 7–9 hours — both affect insulin sensitivity.")



    st.markdown("##### 📋 Know Your Numbers")

    ref_data = pd.DataFrame([

        {"Metric": "Fasting Glucose", "Normal": "70–99 mg/dL", "Prediabetes": "100–125", "Diabetes": "≥126"},

        {"Metric": "BMI", "Normal": "18.5–24.9", "Prediabetes": "25–29.9", "Diabetes": "≥30"},

        {"Metric": "Blood Pressure", "Normal": "<80 mm Hg", "Prediabetes": "80–89", "Diabetes": "≥90"},

        {"Metric": "HbA1c", "Normal": "<5.7%", "Prediabetes": "5.7–6.4%", "Diabetes": "≥6.5%"},

    ])

    st.dataframe(ref_data, hide_index=True, use_container_width=True)



    st.markdown("##### 🔮 Get Personalized Tips")

    input_data, _ = render_input_form("guide")

    if st.button("Generate My Tips", type="primary"):

        _, prob = run_prediction(model, scaler, metrics, input_data)

        tips = generate_health_tips(input_data, prob[1] * 100)

        for tip in tips:

            render_tip(tip)



# =============================================================================

# PAGE: ABOUT

# =============================================================================

elif page == "about":

    render_hero("About Datamint", "AI-driven health analytics for education and research.", "Open Source")



    a1, a2 = st.columns(2)

    with a1:

        st.markdown("""

        ### Project Overview

        The **Diabetes Prediction Dashboard** is an end-to-end machine learning

        project built by **Datamint** using the Pima Indians Diabetes Dataset.



        It demonstrates the complete data science lifecycle:

        - Data understanding & cleaning

        - Exploratory data analysis

        - Model training & evaluation

        - Interactive deployment



        ### Tech Stack

        - Python · pandas · scikit-learn

        - Streamlit · Plotly

        - Random Forest · SVM · Logistic Regression

        """)

    with a2:

        st.markdown("""

        ### Dataset

        **Pima Indians Diabetes Database**

        - 768 female patients (21+ years)

        - 8 diagnostic features

        - Binary outcome (diabetes yes/no)

        - Source: UCI Machine Learning Repository



        ### License

        MIT License — Copyright (c) 2026 **Datamint**



        See [LICENSE](LICENSE) for details.

        """)



    st.markdown("### Pipeline Steps")

    steps = pd.DataFrame([

        {"Step": 1, "Script": "step1_setup.py", "Task": "Environment setup"},

        {"Step": 2, "Script": "step2_data_understanding.py", "Task": "Data exploration"},

        {"Step": 3, "Script": "step3_data_cleaning.py", "Task": "Data cleaning"},

        {"Step": 4, "Script": "step4_eda.py", "Task": "Visual analysis"},

        {"Step": 5, "Script": "step5_model_training.py", "Task": "Model training"},

        {"Step": 6, "Script": "step6_model_evaluation.py", "Task": "Evaluation"},

    ])

    st.dataframe(steps, hide_index=True, use_container_width=True)



render_footer()


