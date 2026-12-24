
import streamlit as st
import pandas as pd
import joblib

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartGrade AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load trained ML model
model = joblib.load("student_model.pkl")


# ==========================================
# 2. FUTURISTIC GLASSMORPHISM CSS
# ==========================================

st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 10% 10%, #29205b 0%, transparent 40%),
        radial-gradient(ellipse at 90% 80%, #182d58 0%, transparent 45%),
        linear-gradient(135deg, #090d1c, #11152b 55%, #0c1225);

    color: #ffffff;
    font-family: 'Inter', sans-serif;
}

header, footer, #MainMenu {
    visibility: hidden;
}

.block-container {
    max-width: 1200px;
    padding: 25px 35px 50px 35px;
}

/* NAVBAR */

.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 5px 25px;
    border-bottom: 1px solid rgba(255,255,255,0.12);
    margin-bottom: 35px;
}

.logo {
    color: #ffffff;
    font-size: 25px;
    font-weight: 800;
}

.logo span {
    color: #a99aff;
}

.nav-status {
    color: #bdb1ff;
    background: rgba(151,125,255,0.12);
    border: 1px solid rgba(151,125,255,0.3);
    border-radius: 30px;
    padding: 9px 16px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

/* HERO */

.hero {
    background: linear-gradient(
        120deg,
        rgba(107,83,210,0.27),
        rgba(44,104,190,0.16)
    );
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 25px;
    padding: 38px;
    margin-bottom: 25px;
    box-shadow: 0 12px 40px rgba(0,0,0,0.2);
}

.hero-tag {
    color: #b9aaff;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
}

.hero h1 {
    color: #ffffff;
    font-size: 39px;
    font-weight: 800;
    margin: 15px 0 10px;
}

.hero p {
    color: #c6cbe0;
    font-size: 15px;
    line-height: 1.8;
}

/* FEATURE CARDS */

.glass-card {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 20px;
    padding: 23px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.15);
    min-height: 125px;
}

.card-icon {
    font-size: 23px;
}

.card-title {
    color: #ffffff;
    font-size: 16px;
    font-weight: 700;
    margin: 10px 0 5px;
}

.card-description {
    color: #aeb7d0;
    font-size: 12px;
}

/* SECTION HEADINGS */

.section-title {
    color: #ffffff;
    font-size: 23px;
    font-weight: 750;
    margin: 32px 0 7px;
}

.section-description {
    color: #aab3cb;
    font-size: 13px;
    margin-bottom: 20px;
}

/* INPUT PANEL */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.045) !important;
    border: 1px solid rgba(255,255,255,0.16) !important;
    border-radius: 20px !important;
    padding: 20px !important;
}

/* INPUT LABELS */

[data-testid="stWidgetLabel"] p {
    color: #f0efff !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* INPUT FIELDS */

.stNumberInput input {
    background: #10162e !important;
    color: #ffffff !important;
    border: 1px solid rgba(172,154,255,0.4) !important;
    border-radius: 11px !important;
    min-height: 43px;
}

.stNumberInput button {
    color: #b6a5ff !important;
    background: rgba(135,111,255,0.12) !important;
}

/* PREDICTION BUTTON */

.stButton > button {
    width: 100%;
    height: 53px;
    color: #ffffff !important;
    background: linear-gradient(100deg, #7558e8, #428be8);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 12px;
    font-size: 15px;
    font-weight: 700;
    box-shadow: 0 5px 25px rgba(112,86,235,0.35);
    transition: 0.25s;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #9276ff, #59a5ff);
    box-shadow: 0 5px 35px rgba(112,86,235,0.55);
    transform: translateY(-2px);
}

/* RESULT PANELS */

.result-panel {
    background: linear-gradient(
        145deg,
        rgba(125,99,235,0.17),
        rgba(48,116,195,0.10)
    );
    border: 1px solid rgba(179,161,255,0.28);
    border-radius: 22px;
    padding: 28px;
    text-align: center;
    box-shadow: 0 10px 35px rgba(0,0,0,0.2);
    min-height: 410px;
}

.result-label {
    color: #c4b7ff;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

/* CIRCULAR GAUGE */

.gauge {
    width: 175px;
    height: 175px;
    border-radius: 50%;
    margin: 30px auto;
    display: flex;
    justify-content: center;
    align-items: center;
}

.gauge-inner {
    width: 145px;
    height: 145px;
    border-radius: 50%;
    background: #151a34;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-direction: column;
    border: 1px solid rgba(255,255,255,0.12);
}

.gauge-value {
    color: #ffffff;
    font-size: 35px;
    font-weight: 800;
}

.gauge-caption {
    color: #aeb8d3;
    font-size: 11px;
}

/* PERFORMANCE LEVEL */

.level {
    display: inline-block;
    color: #e3dcff;
    background: rgba(147,119,255,0.19);
    border: 1px solid rgba(175,155,255,0.3);
    border-radius: 25px;
    padding: 9px 19px;
    font-size: 13px;
    font-weight: 700;
}

/* SUMMARY CARDS */

.summary-card {
    background: rgba(255,255,255,0.065);
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 15px;
    padding: 17px;
    text-align: center;
}

.summary-label {
    color: #b5bfd8;
    font-size: 12px;
    margin-bottom: 9px;
}

.summary-value {
    color: #ffffff;
    font-size: 23px;
    font-weight: 800;
}

/* FOOTER */

.footer {
    text-align: center;
    border-top: 1px solid rgba(255,255,255,0.12);
    margin-top: 55px;
    padding-top: 25px;
    color: #909bb7;
    font-size: 12px;
}

@media (max-width: 700px) {
    .block-container {
        padding: 15px;
    }

    .hero {
        padding: 24px;
    }

    .hero h1 {
        font-size: 29px;
    }

    .navbar {
        flex-wrap: wrap;
        gap: 12px;
    }
}

</style>
""")


# ==========================================
# 3. NAVIGATION
# ==========================================

st.html("""
<div class="navbar">
    <div class="logo">🎓 SmartGrade <span>AI</span></div>
    <div class="nav-status">● AI SYSTEM ONLINE</div>
</div>
""")


# ==========================================
# 4. HERO SECTION
# ==========================================

st.html("""
<div class="hero">
    <div class="hero-tag">
        NEXT GENERATION ACADEMIC ANALYTICS
    </div>

    <h1>Predict Your Potential.</h1>

    <p>
        Discover academic performance through intelligent
        machine learning. Analyze student details and generate
        instant performance predictions.
    </p>
</div>
""")


# ==========================================
# 5. FEATURE CARDS
# ==========================================

c1, c2, c3 = st.columns(3)

features = [
    ("🤖", "AI Powered", "Linear Regression Algorithm"),
    ("📊", "Score Analysis", "Prediction scale: 0–100"),
    ("⚡", "Instant Results", "Real-time score estimation")
]

for col, feature in zip([c1, c2, c3], features):

    with col:

        st.html(f"""
        <div class="glass-card">
            <div class="card-icon">{feature[0]}</div>
            <div class="card-title">{feature[1]}</div>
            <div class="card-description">{feature[2]}</div>
        </div>
        """)


# ==========================================
# 6. STUDENT INPUT SECTION
# ==========================================

st.html("""
<div class="section-title">Student Information</div>

<div class="section-description">
Enter academic details to generate a predicted final score.
</div>
""")

with st.container(border=True):

    col1, col2, col3 = st.columns(3)

    with col1:

        st.html("""
        <div class="card-title">📚 Study Details</div>
        <div class="card-description">Daily learning hours</div>
        """)

        study_hours = st.number_input(
            "Study Hours Per Day",
            min_value=0.0,
            max_value=24.0,
            value=5.0,
            step=0.5
        )

    with col2:

        st.html("""
        <div class="card-title">📅 Attendance Details</div>
        <div class="card-description">Class attendance record</div>
        """)

        attendance = st.number_input(
            "Attendance Percentage",
            min_value=0.0,
            max_value=100.0,
            value=80.0,
            step=1.0
        )

    with col3:

        st.html("""
        <div class="card-title">📝 Academic Details</div>
        <div class="card-description">Previous examination result</div>
        """)

        previous_score = st.number_input(
            "Previous Exam Score",
            min_value=0.0,
            max_value=100.0,
            value=70.0,
            step=1.0
        )

    st.write("")

    predict = st.button(
        "✦  GENERATE PREDICTION",
        use_container_width=True
    )


# ==========================================
# 7. MACHINE LEARNING PREDICTION
# ==========================================

if predict:

    student = pd.DataFrame({
        "Study_Hours": [study_hours],
        "Attendance": [attendance],
        "Previous_Score": [previous_score]
    })

    prediction = float(model.predict(student)[0])

    prediction = max(0, min(100, prediction))

    # Performance classification

    if prediction >= 75:
        level = "Excellent"
        description = "Strong predicted academic performance."

    elif prediction >= 60:
        level = "Good"
        description = "Good predicted academic performance."

    elif prediction >= 40:
        level = "Average"
        description = "There is room for improvement."

    else:
        level = "Needs Improvement"
        description = "Additional academic support may help."

    # Calculate gauge angle

    degrees = prediction * 3.6

    st.html("""
    <div class="section-title">Performance Analytics</div>

    <div class="section-description">
    Your student performance prediction is ready.
    </div>
    """)

    col1, col2 = st.columns([1, 1])

    # LEFT: SCORE GAUGE

    with col1:

        st.html(f"""
        <div class="result-panel">

            <div class="result-label">
                PREDICTED FINAL SCORE
            </div>

            <div class="gauge"
                style="background: conic-gradient(
                    #a58aff 0deg {degrees}deg,
                    rgba(255,255,255,0.12) {degrees}deg 360deg
                );">

                <div class="gauge-inner">

                    <div class="gauge-value">
                        {prediction:.2f}
                    </div>

                    <div class="gauge-caption">
                        OUT OF 100
                    </div>

                </div>
            </div>

            <div class="level">{level}</div>

            <p style="
                color:#c1c9df;
                margin-top:17px;
                font-size:14px;
            ">
                {description}
            </p>

        </div>
        """)

    # RIGHT: INPUT SUMMARY

    with col2:

        st.html(f"""
        <div class="result-panel">

            <div class="result-label">
                STUDENT INPUT SUMMARY
            </div>

            <div style="height:25px;"></div>

            <div class="summary-card">

                <div class="summary-label">
                    📚 STUDY HOURS
                </div>

                <div class="summary-value">
                    {study_hours:g} hrs/day
                </div>

            </div>

            <div style="height:15px;"></div>

            <div class="summary-card">

                <div class="summary-label">
                    📅 ATTENDANCE
                </div>

                <div class="summary-value">
                    {attendance:g}%
                </div>

            </div>

            <div style="height:15px;"></div>

            <div class="summary-card">

                <div class="summary-label">
                    📝 PREVIOUS SCORE
                </div>

                <div class="summary-value">
                    {previous_score:g}/100
                </div>

            </div>

        </div>
        """)

    st.caption(
        "Experimental prediction based on a small demonstration "
        "dataset. Not a validated academic assessment."
    )


# ==========================================
# 8. FOOTER
# ==========================================

st.html("""
<div class="footer">

    <div style="
        font-size:18px;
        color:#ffffff;
        font-weight:700;
    ">
        🎓 SmartGrade AI
    </div>

    <br>

    Student Performance Prediction System

    <br><br>

    Built with Python · Scikit-learn · Streamlit

    <br>

    © 2026 SmartGrade AI

</div>
""")
