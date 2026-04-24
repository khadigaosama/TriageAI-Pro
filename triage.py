import streamlit as st
import joblib
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

from styles import MAIN_CSS, HEARTBEAT_SVG, RTL_CSS
from translations import (T, VALUE_TRANSLATIONS, PREDICTION_TRANSLATIONS,
                          REVERSE_TRANSLATIONS, TRIAGE_COLORS, TRIAGE_BADGES,
                          COLOR_TO_LEVEL)

st.set_page_config(page_title="TriageAI Pro", page_icon="🏥", layout="wide")
st.markdown(MAIN_CSS, unsafe_allow_html=True)

# ── Session State ──
for key, default in [("lang", "English"), ("history", []), ("prediction", None),
                      ("input_data", None), ("explanation", [])]:
    if key not in st.session_state:
        st.session_state[key] = default

# ── Language ──
st.session_state["lang"] = st.sidebar.selectbox(
    "🌍 Language / اللغة", ["English", "Arabic"],
    index=["English", "Arabic"].index(st.session_state["lang"]))
lang = st.session_state["lang"]
is_ar = lang == "Arabic"
if is_ar:
    st.markdown(RTL_CSS, unsafe_allow_html=True)

def _(key):
    return T.get(key, {}).get("Arabic" if is_ar else "English", key)

def translate_value(v):
    return VALUE_TRANSLATIONS.get(v, v) if isinstance(v, str) and is_ar else v

def get_opts(opts):
    return [VALUE_TRANSLATIONS[o] if is_ar else o for o in opts]

def rev(v):
    return REVERSE_TRANSLATIONS.get(v, v)

def translated_pred(p):
    return PREDICTION_TRANSLATIONS.get(p, p) if is_ar else p

# ── Models ──
MODEL_FILES = {
    "Extra Trees": "extra_trees_model.pkl",
    "Random Forest": "random_forest_model.pkl",
    "Decision Tree": "decision_tree_model.pkl",
    "KNN": "knn_model.pkl",
    "Logistic Regression": "logistic_regression_model.pkl",
    "Linear SVM": "linear_svm_model.pkl",
    "RBF SVM": "rbf_svm_model.pkl",
    "AdaBoost": "adaboost_model.pkl",
    "Gradient Boosting": "gradient_boosting_model.pkl",
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_model(name):
    path = os.path.join(BASE_DIR, MODEL_FILES[name])
    if os.path.exists(path):
        return joblib.load(path)
    return None

st.sidebar.markdown("---")
selected_model_name = st.sidebar.selectbox("🧠 Choose Model", list(MODEL_FILES.keys()))
model = load_model(selected_model_name)

# ── Sidebar Input ──
st.sidebar.markdown(f"### {_('patient_data')}")

def user_input_features():
    sb = st.sidebar
    gender = sb.selectbox(_("gender"), get_opts(["Male", "Female"]))
    chest_pain_type = sb.selectbox(_("chest pain type"), get_opts(["typical", "atypical", "non-anginal", "asymptomatic"]))
    exercise_angina = sb.selectbox(_("exercise angina"), get_opts(["Yes", "No"]))
    hypertension = sb.selectbox(_("hypertension"), get_opts(["Yes", "No"]))
    heart_disease = sb.selectbox(_("heart_disease"), get_opts(["Yes", "No"]))
    smoking_status = sb.selectbox(_("smoking_status"), get_opts(["never smoked", "formerly smoked", "smokes", "Unknown"]))
    blood_pressure = sb.number_input(_("blood pressure"), 80, 200, 120)
    cholesterol = sb.number_input(_("cholesterol"), 100, 400, 180)
    max_heart_rate = sb.number_input(_("max heart rate"), 60, 220, 160)
    plasma_glucose = sb.number_input(_("plasma glucose"), 50, 300, 90)
    skin_thickness = sb.number_input(_("skin_thickness"), 7, 100, 25)
    insulin = sb.number_input(_("insulin"), 0, 900, 80)
    bmi = sb.number_input(_("bmi"), 10.0, 60.0, 24.5)
    diabetes_pedigree = sb.number_input(_("diabetes_pedigree"), 0.0, 2.5, 0.5)
    age = sb.number_input(_("age"), 1, 120, 50)
    return pd.DataFrame([{
        "gender": rev(gender), "chest pain type": rev(chest_pain_type),
        "blood pressure": blood_pressure, "cholesterol": cholesterol,
        "max heart rate": max_heart_rate, "exercise angina": rev(exercise_angina),
        "plasma glucose": plasma_glucose, "skin_thickness": skin_thickness,
        "insulin": insulin, "bmi": bmi, "diabetes_pedigree": diabetes_pedigree,
        "hypertension": rev(hypertension), "heart_disease": rev(heart_disease),
        "smoking_status": rev(smoking_status), "age": age
    }])

original_input_df = user_input_features()

LABEL_COLS = ["gender", "chest pain type", "exercise angina", "hypertension", "heart_disease", "smoking_status"]

def encode_df(df):
    encoded = df.copy()
    for col in LABEL_COLS:
        le = LabelEncoder()
        encoded[col] = le.fit_transform(encoded[col])
    return encoded

def normalize_prediction(pred):
    p = pred.lower()
    return COLOR_TO_LEVEL.get(p, pred)

def get_vital_status(name, val):
    thresholds = {"blood pressure": (90, 140), "cholesterol": (0, 240), "max heart rate": (100, 220),
                  "plasma glucose": (0, 150), "bmi": (18.5, 30)}
    if name in thresholds:
        lo, hi = thresholds[name]
        if val < lo: return "Low", "status-warning"
        elif val > hi: return "High", "status-danger"
    return "Normal", "status-normal"

def build_explanation(raw, is_ar):
    explanation = []
    bp = raw["blood pressure"]
    if bp > 140:
        explanation.append(f"🫀 Blood Pressure = {bp} (>140) — " + ("ضغط الدم مرتفع." if is_ar else "High blood pressure."))
    elif bp < 90:
        explanation.append(f"🫀 Blood Pressure = {bp} (<90) — " + ("ضغط الدم منخفض." if is_ar else "Low blood pressure."))
    chol = raw["cholesterol"]
    if chol > 240:
        explanation.append(f"🫀 Cholesterol = {chol} (>240) — " + ("كوليسترول مرتفع." if is_ar else "High cholesterol."))
    hr = raw["max heart rate"]
    if hr < 100:
        explanation.append(f"🫀 Heart Rate = {hr} (<100) — " + ("معدل ضربات القلب منخفض." if is_ar else "Low heart rate."))
    glucose = raw["plasma glucose"]
    if glucose > 150:
        explanation.append(f"🍩 Glucose = {glucose} (>150) — " + ("جلوكوز مرتفع." if is_ar else "High glucose."))
    bmi_val = raw["bmi"]
    if bmi_val > 30:
        explanation.append(f"💓 BMI = {bmi_val} (>30) — " + ("مؤشر كتلة الجسم مرتفع." if is_ar else "High BMI."))
    elif bmi_val < 18.5:
        explanation.append(f"💓 BMI = {bmi_val} (<18.5) — " + ("نقص في الوزن." if is_ar else "Underweight."))
    if raw["age"] > 60:
        explanation.append(f"📅 Age = {raw['age']} — " + ("العمر المتقدم يزيد من الخطورة." if is_ar else "Older age increases risk."))
    if raw["heart_disease"] == "Yes":
        explanation.append("❤️ " + ("تاريخ مرضي بالقلب." if is_ar else "Heart disease history."))
    if raw["hypertension"] == "Yes":
        explanation.append("💢 " + ("ارتفاع ضغط الدم مزمن." if is_ar else "Chronic hypertension."))
    if raw["smoking_status"] in ["smokes", "formerly smoked"]:
        explanation.append("🚬 " + ("تاريخ مع التدخين." if is_ar else "Smoking history."))
    if raw["chest pain type"] in ["atypical", "asymptomatic"]:
        explanation.append("⚠️ " + ("ألم صدر غير نمطي." if is_ar else "Atypical chest pain."))
    return explanation

# ── PLOTLY DARK LAYOUT ──
PLOTLY_LAYOUT = dict(
    plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
    font_color="#f0f0f5", title_font_color="#ffffff",
    xaxis=dict(title_font_color="#a0a4b8", tickfont_color="#a0a4b8", gridcolor="rgba(255,255,255,0.05)"),
    yaxis=dict(title_font_color="#a0a4b8", tickfont_color="#a0a4b8", gridcolor="rgba(255,255,255,0.05)"),
    margin=dict(l=40, r=40, t=60, b=40)
)

# ── HEADER ──
st.markdown(f"""
<div class="app-header">
    <h1>{_("app_title")}</h1>
    <p>{_("app_subtitle")}</p>
</div>
""", unsafe_allow_html=True)
st.markdown(HEARTBEAT_SVG, unsafe_allow_html=True)

# ── TABS ──
tabs = st.tabs([_("tab_predict"), _("tab_analytics"), _("tab_compare"), _("tab_history")])

# ═══════════════════════════════════════════
# TAB 1: TRIAGE PREDICTION
# ═══════════════════════════════════════════
with tabs[0]:
    st.markdown(f"### 🏥 {_('title')}")

    # Vital Signs Cards
    st.markdown(f"#### 📊 {_('vital_signs')}")
    vitals = {"blood pressure": original_input_df.iloc[0]["blood pressure"],
              "cholesterol": original_input_df.iloc[0]["cholesterol"],
              "max heart rate": original_input_df.iloc[0]["max heart rate"],
              "plasma glucose": original_input_df.iloc[0]["plasma glucose"],
              "bmi": original_input_df.iloc[0]["bmi"],
              "age": original_input_df.iloc[0]["age"]}

    cols = st.columns(6)
    icons = ["🫀", "🧪", "💓", "🍩", "🏋️", "⏳"]
    for i, (name, val) in enumerate(vitals.items()):
        status_text, status_class = get_vital_status(name, val)
        with cols[i]:
            st.markdown(f"""
            <div class="vital-card">
                <div style="font-size:1.5rem;">{icons[i]}</div>
                <div class="vital-value">{val}</div>
                <div class="vital-label">{name.title()}</div>
                <div class="vital-status {status_class}">{status_text}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Export format
    export_format = st.selectbox("📥 Download format", ["CSV", "PDF"])

    # Predict
    if st.button(_("predict"), use_container_width=True):
        if model is None:
            st.error("Model file not found!")
        else:
            try:
                with st.spinner("🔄 Analyzing patient data..."):
                    encoded = encode_df(original_input_df)
                    prediction = model.predict(encoded)[0]
                    probabilities = model.predict_proba(encoded)[0]

                prediction = normalize_prediction(prediction)

                # Badge
                badge_class = TRIAGE_BADGES.get(prediction, "badge-medium")
                st.markdown(f"""
                <div style="text-align:center;">
                    <div class="triage-badge {badge_class}">
                        {translated_pred(prediction)}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Confidence Chart
                st.markdown(f"### 🔍 {_('confidence')}")
                classes = [normalize_prediction(c) for c in model.classes_]
                prob_df = pd.DataFrame({"Level": classes, "Probability": probabilities})
                prob_df = prob_df.sort_values("Probability", ascending=True)

                fig = go.Figure(go.Bar(
                    x=prob_df["Probability"], y=prob_df["Level"],
                    orientation='h', text=[f"{p:.1%}" for p in prob_df["Probability"]],
                    textposition='outside', textfont=dict(color='white', size=13),
                    marker=dict(color=[TRIAGE_COLORS.get(l, "#4cc9f0") for l in prob_df["Level"]],
                                line=dict(width=0), cornerradius=8)
                ))
                fig.update_layout(**PLOTLY_LAYOUT, height=280, showlegend=False,
                                  title=dict(text=_("confidence"), font=dict(size=16)))
                st.plotly_chart(fig, use_container_width=True)

                if max(probabilities) < 0.6:
                    st.warning("⚠️ " + ("النموذج غير واثق. يُرجى استشارة الطبيب." if is_ar else "Model not confident. Clinical review advised."))

                # Radar Chart
                st.markdown(f"### 🎯 {_('risk_profile')}")
                raw = original_input_df.iloc[0]
                radar_cats = ["Blood Pressure", "Cholesterol", "Heart Rate", "Glucose", "BMI", "Age"]
                radar_max = [200, 400, 220, 300, 60, 120]
                radar_vals = [raw["blood pressure"], raw["cholesterol"], raw["max heart rate"],
                              raw["plasma glucose"], raw["bmi"], raw["age"]]
                radar_norm = [v / m * 100 for v, m in zip(radar_vals, radar_max)]
                radar_norm.append(radar_norm[0])
                radar_cats_closed = radar_cats + [radar_cats[0]]

                fig_radar = go.Figure(go.Scatterpolar(
                    r=radar_norm, theta=radar_cats_closed, fill='toself',
                    fillcolor='rgba(123,47,247,0.15)', line=dict(color='#7b2ff7', width=2),
                    marker=dict(size=6, color='#4cc9f0')
                ))
                fig_radar.update_layout(
                    polar=dict(
                        bgcolor='rgba(0,0,0,0)',
                        radialaxis=dict(visible=True, range=[0, 100], gridcolor='rgba(255,255,255,0.08)',
                                        tickfont=dict(color='#a0a4b8', size=9)),
                        angularaxis=dict(gridcolor='rgba(255,255,255,0.08)',
                                         tickfont=dict(color='#f0f0f5', size=11))
                    ),
                    paper_bgcolor='rgba(0,0,0,0)', font_color='#f0f0f5',
                    height=400, margin=dict(l=60, r=60, t=40, b=40), showlegend=False
                )
                st.plotly_chart(fig_radar, use_container_width=True)

                # Explanation
                st.markdown(f"### 📝 {_('explanation')}")
                explanation = build_explanation(raw, is_ar)
                if explanation:
                    for line in explanation:
                        st.markdown(f'<div class="risk-item">{line}</div>', unsafe_allow_html=True)
                else:
                    st.markdown("✅ " + ("لا توجد عوامل خطورة." if is_ar else "No major risk factors detected."))

                # Save to history
                st.session_state["history"].append({
                    "time": datetime.now().strftime("%H:%M:%S"),
                    "model": selected_model_name,
                    "prediction": prediction,
                    "confidence": f"{max(probabilities):.1%}",
                    "age": int(raw["age"]),
                    "gender": raw["gender"]
                })

                # Export
                st.markdown("---")
                if export_format == "CSV":
                    csv_data = original_input_df.copy()
                    csv_data["Triage Prediction"] = prediction
                    st.download_button("⬇️ Download CSV", csv_data.to_csv(index=False),
                                       file_name="triage_result.csv", use_container_width=True)
                else:
                    pdf_buffer = BytesIO()
                    pdf = canvas.Canvas(pdf_buffer, pagesize=letter)
                    pdf.setFont("Helvetica-Bold", 16)
                    pdf.drawString(30, 770, "TriageAI Pro - Patient Report")
                    pdf.setFont("Helvetica", 11)
                    y = 740
                    for key, val in raw.items():
                        pdf.drawString(30, y, f"{key}: {val}")
                        y -= 18
                    y -= 10
                    pdf.setFont("Helvetica-Bold", 13)
                    pdf.drawString(30, y, f"Prediction: {prediction}")
                    y -= 25
                    pdf.setFont("Helvetica", 10)
                    for line in explanation:
                        clean = line.encode('ascii', 'ignore').decode()
                        if y < 80:
                            pdf.showPage()
                            y = 760
                        pdf.drawString(30, y, "• " + clean)
                        y -= 16
                    pdf.save()
                    st.download_button("⬇️ Download PDF", data=pdf_buffer.getvalue(),
                                       file_name="triage_report.pdf", use_container_width=True)

            except Exception as e:
                st.error(f"Prediction failed: {e}")

# ═══════════════════════════════════════════
# TAB 2: ANALYTICS DASHBOARD
# ═══════════════════════════════════════════
with tabs[1]:
    st.markdown("### 📊 Dataset Analytics")
    data_path = os.path.join(BASE_DIR, "patient_priority.csv")
    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
        df["triage"] = df["triage"].fillna("unknown")
        df["triage_level"] = df["triage"].map(COLOR_TO_LEVEL).fillna(df["triage"])

        c1, c2 = st.columns(2)

        with c1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            counts = df["triage_level"].value_counts()
            fig_dist = go.Figure(go.Bar(
                x=counts.index, y=counts.values,
                marker=dict(color=[TRIAGE_COLORS.get(l, "#4cc9f0") for l in counts.index], cornerradius=8),
                text=counts.values, textposition='outside', textfont=dict(color='white')
            ))
            fig_dist.update_layout(**PLOTLY_LAYOUT, title="Triage Level Distribution", height=350)
            st.plotly_chart(fig_dist, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        with c2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            age_bins = pd.cut(df["age"], bins=[0, 30, 45, 60, 120], labels=["<30", "30-45", "45-60", "60+"])
            age_triage = pd.crosstab(age_bins, df["triage_level"])
            fig_age = go.Figure()
            for level in age_triage.columns:
                fig_age.add_trace(go.Bar(
                    name=level, x=age_triage.index.astype(str), y=age_triage[level],
                    marker_color=TRIAGE_COLORS.get(level, "#4cc9f0")
                ))
            fig_age.update_layout(**PLOTLY_LAYOUT, barmode='stack',
                                  title="Age Group vs Triage", height=350, showlegend=True,
                                  legend=dict(font=dict(color='#a0a4b8')))
            st.plotly_chart(fig_age, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # Correlation heatmap
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        num_cols = ["age", "blood pressure", "cholesterol", "max heart rate",
                    "plasma glucose", "bmi", "insulin", "skin_thickness"]
        existing = [c for c in num_cols if c in df.columns]
        corr = df[existing].corr()
        fig_corr = go.Figure(go.Heatmap(
            z=corr.values, x=corr.columns, y=corr.columns,
            colorscale=[[0, '#0a0e27'], [0.5, '#7b2ff7'], [1, '#4cc9f0']],
            text=np.round(corr.values, 2), texttemplate="%{text}", textfont=dict(size=10)
        ))
        fig_corr.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                               font_color='#f0f0f5', height=450, title="Feature Correlation Heatmap",
                               xaxis=dict(tickfont=dict(color='#a0a4b8')),
                               yaxis=dict(tickfont=dict(color='#a0a4b8')))
        st.plotly_chart(fig_corr, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Dataset stats
        st.markdown("#### 📈 Dataset Summary")
        mc1, mc2, mc3, mc4 = st.columns(4)
        mc1.metric("Total Patients", f"{len(df):,}")
        mc2.metric("Features", len(df.columns))
        mc3.metric("Avg Age", f"{df['age'].mean():.1f}")
        mc4.metric("Triage Levels", df["triage_level"].nunique())
    else:
        st.info("Dataset file not found.")

# ═══════════════════════════════════════════
# TAB 3: MODEL COMPARISON
# ═══════════════════════════════════════════
with tabs[2]:
    st.markdown("### 🔬 Multi-Model Comparison")
    st.markdown("Run all available models on the same patient to compare predictions.")

    if st.button(_("run_all"), use_container_width=True):
        results = []
        encoded = encode_df(original_input_df)
        for name, fname in MODEL_FILES.items():
            try:
                m = load_model(name)
                if m is None:
                    continue
                pred = normalize_prediction(m.predict(encoded)[0])
                probs = m.predict_proba(encoded)[0]
                conf = max(probs)
                results.append({"Model": name, "Prediction": pred, "Confidence": conf})
            except:
                pass

        if results:
            best = max(results, key=lambda x: x["Confidence"])

            # Model cards grid
            cols_per_row = 3
            for i in range(0, len(results), cols_per_row):
                cols = st.columns(cols_per_row)
                for j, col in enumerate(cols):
                    if i + j < len(results):
                        r = results[i + j]
                        is_best = r["Model"] == best["Model"]
                        badge = TRIAGE_BADGES.get(r["Prediction"], "badge-medium")
                        border_style = "border-color: rgba(6,214,160,0.6); box-shadow: 0 0 20px rgba(6,214,160,0.15);" if is_best else ""
                        color = TRIAGE_COLORS.get(r["Prediction"], "#4cc9f0")
                        with col:
                            st.markdown(f"""
                            <div class="model-card" style="{border_style}">
                                <div class="model-name">{'👑 ' if is_best else ''}{r['Model']}</div>
                                <div class="model-pred" style="color:{color}">{translated_pred(r['Prediction'])}</div>
                                <div class="model-conf">{r['Confidence']:.1%} confidence</div>
                            </div>
                            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Agreement chart
            st.markdown(f"#### 📊 {_('model_agreement')}")
            pred_counts = pd.DataFrame(results)["Prediction"].value_counts()
            fig_agree = go.Figure(go.Pie(
                labels=pred_counts.index, values=pred_counts.values,
                marker=dict(colors=[TRIAGE_COLORS.get(l, "#4cc9f0") for l in pred_counts.index]),
                hole=0.5, textfont=dict(color='white', size=14)
            ))
            fig_agree.update_layout(paper_bgcolor='rgba(0,0,0,0)', font_color='#f0f0f5',
                                    height=350, showlegend=True,
                                    legend=dict(font=dict(color='#a0a4b8')),
                                    title="Model Prediction Agreement")
            st.plotly_chart(fig_agree, use_container_width=True)

            # Results table
            res_df = pd.DataFrame(results)
            res_df["Confidence"] = res_df["Confidence"].apply(lambda x: f"{x:.1%}")
            st.dataframe(res_df, use_container_width=True, hide_index=True)

# ═══════════════════════════════════════════
# TAB 4: PATIENT HISTORY
# ═══════════════════════════════════════════
with tabs[3]:
    st.markdown("### 📋 Session History")
    history = st.session_state["history"]

    if not history:
        st.info(_("no_history"))
    else:
        # Stats
        mc1, mc2, mc3 = st.columns(3)
        mc1.metric("Total Predictions", len(history))
        preds = [h["prediction"] for h in history]
        from collections import Counter
        most_common = Counter(preds).most_common(1)[0][0]
        mc2.metric("Most Common", translated_pred(most_common))
        confs = [float(h["confidence"].strip('%')) for h in history]
        mc3.metric("Avg Confidence", f"{sum(confs)/len(confs):.1f}%")

        # History table
        hist_df = pd.DataFrame(history)
        st.dataframe(hist_df, use_container_width=True, hide_index=True)

        # Export
        c1, c2 = st.columns(2)
        with c1:
            csv = hist_df.to_csv(index=False)
            st.download_button(_("export_history"), csv, "triage_history.csv", use_container_width=True)
        with c2:
            if st.button(_("clear_history"), use_container_width=True):
                st.session_state["history"] = []
                st.rerun()

# ── Footer ──
st.markdown("""
<div class="app-footer">
    🏥 TriageAI Pro — Advanced Medical Triage System<br>
    <span style="color:#ff3860;">FOR ACADEMIC PURPOSES ONLY</span>
</div>
""", unsafe_allow_html=True)
