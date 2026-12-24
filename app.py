import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="SmartGrade AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Use a path relative to this app.py file, not the terminal's
# current working directory.
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "smartgrade_indian_rf.pkl"

EXPECTED_FEATURES = [
    "time spent for sports",
    "goal",
    "health issues",
    "impact of advisor",
    "time spends with mobile",
    "yoga or physical exercises daily"
]

# =========================================================
# 2. LOAD AND VALIDATE THE INDIAN MODEL
# =========================================================

@st.cache_resource
def load_model(model_path, modified_time):
    # modified_time is included so Streamlit reloads after the
    # model file is replaced.
    return joblib.load(model_path)

if not MODEL_PATH.exists():
    st.error(f"Indian model file not found: {MODEL_PATH}")
    st.stop()

try:
    model = load_model(str(MODEL_PATH), MODEL_PATH.stat().st_mtime)

    # Fail clearly if the path points to the old UCI model.
    actual_features = list(getattr(model, "feature_names_in_", []))

    if actual_features != EXPECTED_FEATURES:
        st.error(
            "The file models/smartgrade_indian_rf.pkl does not contain "
            "the expected six-feature Indian model."
        )
        st.write("Expected features:", EXPECTED_FEATURES)
        st.write("Features found in this model:", actual_features)
        st.warning(
            "Do not change the form. The saved model file must be replaced "
            "with the verified Indian Random Forest pipeline."
        )
        st.stop()

except Exception as exc:
    st.error("The Indian student model could not be loaded.")
    st.exception(exc)
    st.stop()

# =========================================================
# 3. FUTURISTIC GLASSMORPHISM CSS
# =========================================================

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

header, footer, #MainMenu { visibility: hidden; }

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
.logo { color: #ffffff; font-size: 25px; font-weight: 800; }
.logo span { color: #a99aff; }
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
    background: linear-gradient(120deg, rgba(107,83,210,0.27), rgba(44,104,190,0.16));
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
.hero p { color: #c6cbe0; font-size: 15px; line-height: 1.8; }

/* FEATURE CARDS */
.glass-card {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 20px;
    padding: 23px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.15);
    min-height: 125px;
}
.card-icon { font-size: 23px; }
.card-title {
    color: #ffffff;
    font-size: 16px;
    font-weight: 700;
    margin: 10px 0 5px;
}
.card-description { color: #aeb7d0; font-size: 12px; }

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

/* INPUTS */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.045) !important;
    border: 1px solid rgba(255,255,255,0.16) !important;
    border-radius: 20px !important;
    padding: 20px !important;
}
[data-testid="stWidgetLabel"] p {
    color: #f0efff !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}
.stSelectbox div[data-baseweb="select"] > div {
    background: #10162e !important;
    color: #ffffff !important;
    border-color: rgba(172,154,255,0.4) !important;
    border-radius: 11px !important;
}

/* BUTTON */
.stFormSubmitButton > button {
    width: 100%;
    min-height: 53px;
    color: #ffffff !important;
    background: linear-gradient(100deg, #7558e8, #428be8);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 12px;
    font-size: 15px;
    font-weight: 700;
    box-shadow: 0 5px 25px rgba(112,86,235,0.35);
    transition: 0.25s;
}
.stFormSubmitButton > button:hover {
    background: linear-gradient(100deg, #9276ff, #59a5ff);
    box-shadow: 0 5px 35px rgba(112,86,235,0.55);
    transform: translateY(-2px);
}

/* RESULTS */
.result-panel {
    background: linear-gradient(145deg, rgba(125,99,235,0.17), rgba(48,116,195,0.10));
    border: 1px solid rgba(179,161,255,0.28);
    border-radius: 22px;
    padding: 28px;
    text-align: center;
    box-shadow: 0 10px 35px rgba(0,0,0,0.2);
    min-height: 360px;
}
.result-label {
    color: #c4b7ff;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}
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
.gauge-value { color: #ffffff; font-size: 35px; font-weight: 800; }
.gauge-caption { color: #aeb8d3; font-size: 11px; }
.summary-card {
    background: rgba(255,255,255,0.065);
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 15px;
    padding: 17px;
    text-align: center;
}
.summary-label { color: #b5bfd8; font-size: 12px; margin-bottom: 9px; }
.summary-value { color: #ffffff; font-size: 17px; font-weight: 700; }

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
    .block-container { padding: 15px; }
    .hero { padding: 24px; }
    .hero h1 { font-size: 29px; }
    .navbar { flex-wrap: wrap; gap: 12px; }
}
</style>
""")

# =========================================================
# 4. NAVIGATION AND HERO
# =========================================================

st.html("""
<div class="navbar">
    <div class="logo">🎓 SmartGrade <span>AI</span></div>
    <div class="nav-status">● AI SYSTEM ONLINE</div>
</div>

<div class="hero">
    <div class="hero-tag">INDIAN STUDENT ACADEMIC ANALYTICS</div>
    <h1>Understand Your Academic Potential.</h1>
    <p>
        Explore an estimated GPA using six student-related factors from
        a higher-secondary student dataset collected in Guntur,
        Andhra Pradesh.
    </p>
</div>
""")

# =========================================================
# 5. FEATURE CARDS
# =========================================================

col1, col2, col3 = st.columns(3)

cards = [
    ("🤖", "AI Powered", "Random Forest Regression"),
    ("📊", "GPA Estimation", "Dataset GPA scale: 5.7–10.0"),
    ("🧭", "Student Insights", "Six contextual input factors")
]

for col, card in zip([col1, col2, col3], cards):
    with col:
        st.html(f"""
        <div class="glass-card">
            <div class="card-icon">{card[0]}</div>
            <div class="card-title">{card[1]}</div>
            <div class="card-description">{card[2]}</div>
        </div>
        """)

# =========================================================
# 6. DATASET CATEGORY MAPPINGS
# =========================================================

SPORTS_OPTIONS = {
    "No time": 1,
    "Less than 30 minutes": 2,
    "1–2 hours": 3,
    "More than 2 hours": 4
}

GOAL_OPTIONS = {
    "Engineer": 1,
    "Doctor": 2,
    "Actor": 3,
    "Teacher": 4,
    "Politician": 5,
    "Any other": 6
}

HEALTH_OPTIONS = {
    "Always": 1,
    "Most of the time": 2,
    "Sometimes": 3,
    "Rarely": 4,
    "Never": 5
}

ADVISOR_OPTIONS = {
    "Low": 1,
    "Medium": 2,
    "High": 3,
    "Very High": 4,
    "No Impact": 5
}

MOBILE_OPTIONS = {
    "No time": 1,
    "30 minutes": 2,
    "1 hour": 3,
    "2 hours": 4,
    "More than 2 hours": 5
}

EXERCISE_OPTIONS = {
    "Morning time": 1,
    "Evening time": 2,
    "In free time": 3,
    "Not interested": 4
}

# =========================================================
# 7. STUDENT INPUT FORM
# =========================================================

st.html("""
<div class="section-title">Student Information</div>
<div class="section-description">
    Select the options that best describe the student.
    The choices use the category descriptions documented for this dataset.
</div>
""")

with st.form("indian_student_prediction_form"):
    st.markdown("### 🏃 Lifestyle and Student Factors")

    left_col, right_col = st.columns(2)

    with left_col:
        sports_label = st.selectbox(
            "Time spent for sports",
            list(SPORTS_OPTIONS.keys())
        )

        mobile_label = st.selectbox(
            "Time spent with mobile",
            list(MOBILE_OPTIONS.keys())
        )

        exercise_label = st.selectbox(
            "Yoga or physical exercises daily",
            list(EXERCISE_OPTIONS.keys())
        )

    with right_col:
        goal_label = st.selectbox(
            "Career goal",
            list(GOAL_OPTIONS.keys())
        )

        health_label = st.selectbox(
            "Health issues",
            list(HEALTH_OPTIONS.keys())
        )

        advisor_label = st.selectbox(
            "Impact of advisor",
            list(ADVISOR_OPTIONS.keys())
        )

    submitted = st.form_submit_button(
        "✦  GENERATE GPA ESTIMATE",
        use_container_width=True
    )

# =========================================================
# 8. PERSONALIZED INSIGHTS AND ACTION PLAN
# =========================================================

def build_student_insights(
    sports_label,
    goal_label,
    health_label,
    advisor_label,
    mobile_label,
    exercise_label
):
    strengths = []
    focus_areas = []

    # These are general habit-based suggestions, not causal explanations
    # of the model's GPA estimate.
    if sports_label in ["1–2 hours", "More than 2 hours"]:
        strengths.append(
            ("Physical activity",
             "You report spending time on sports. Maintain a healthy balance "
             "between academics, activity, and rest.")
        )
    else:
        focus_areas.append(
            ("Physical activity",
             "Consider adding a manageable amount of physical activity to "
             "your routine, according to your comfort and circumstances.")
        )

    if mobile_label in ["No time", "30 minutes", "1 hour"]:
        strengths.append(
            ("Mobile-use boundaries",
             "Your selected mobile-use category is relatively limited. "
             "Continue using devices purposefully.")
        )
    else:
        focus_areas.append(
            ("Manage screen time",
             "Try setting specific times for non-academic mobile use and "
             "keeping your phone away during focused study sessions.")
        )

    if exercise_label != "Not interested":
        strengths.append(
            ("Exercise routine",
             "You selected a time for yoga or physical exercise. Try to keep "
             "a consistent routine that suits you.")
        )
    else:
        focus_areas.append(
            ("Build an activity routine",
             "If suitable for you, start with a simple, comfortable activity "
             "such as a short walk or stretching.")
        )

    if health_label in ["Rarely", "Never"]:
        strengths.append(
            ("Well-being",
             "You selected a lower-frequency health-issues category. "
             "Continue prioritizing rest and general well-being.")
        )
    else:
        focus_areas.append(
            ("Give well-being attention",
             "If health concerns are affecting your studies, consider "
             "discussing them with a trusted adult or qualified professional.")
        )

    if advisor_label in ["High", "Very High"]:
        strengths.append(
            ("Guidance and support",
             "You report a positive impact from advisor guidance. Continue "
             "asking questions and using helpful academic support.")
        )
    elif advisor_label in ["Low", "No Impact"]:
        focus_areas.append(
            ("Seek useful guidance",
             "Consider speaking with a teacher, mentor, or advisor about "
             "study strategies and academic goals.")
        )

    # A career goal is not ranked as good or bad. Encourage practical planning.
    strengths.append(
        ("Career direction",
         f"Your selected goal is {goal_label}. Break it into small academic "
         "milestones and review your progress regularly.")
    )

    return strengths, focus_areas


if submitted:
    student_values = {
        "time spent for sports": SPORTS_OPTIONS[sports_label],
        "goal": GOAL_OPTIONS[goal_label],
        "health issues": HEALTH_OPTIONS[health_label],
        "impact of advisor": ADVISOR_OPTIONS[advisor_label],
        "time spends with mobile": MOBILE_OPTIONS[mobile_label],
        "yoga or physical exercises daily": EXERCISE_OPTIONS[exercise_label]
    }

    input_df = pd.DataFrame(
        [student_values],
        columns=EXPECTED_FEATURES
    )

    try:
        prediction = float(model.predict(input_df)[0])

        # Keep the actual model prediction unchanged.
        # The gauge is only visually bounded to a 0–10 circle.
        gauge_value = max(0.0, min(10.0, prediction))
        degrees = (gauge_value / 10.0) * 360.0

        st.html("""
        <div class="section-title">Performance Analytics</div>
        <div class="section-description">
            Your estimated GPA, student strengths, and suggested next steps.
        </div>
        """)

        result_col, insight_col = st.columns(2)

        with result_col:
            st.html(f"""
            <div class="result-panel">
                <div class="result-label">ESTIMATED GPA</div>
                <div class="gauge" style="background: conic-gradient(
                    #a58aff 0deg {degrees}deg,
                    rgba(255,255,255,0.12) {degrees}deg 360deg
                );">
                    <div class="gauge-inner">
                        <div class="gauge-value">{prediction:.2f}</div>
                        <div class="gauge-caption">DATASET GPA SCALE</div>
                    </div>
                </div>
                <p style="color:#c1c9df;margin-top:12px;font-size:14px;">
                    Model-generated estimate
                </p>
            </div>
            """)

            dataset_mean_gpa = 9.03
            difference_from_mean = prediction - dataset_mean_gpa

            if difference_from_mean > 0:
                comparison_text = (
                    f"{abs(difference_from_mean):.2f} points above "
                    "the dataset average"
                )
            elif difference_from_mean < 0:
                comparison_text = (
                    f"{abs(difference_from_mean):.2f} points below "
                    "the dataset average"
                )
            else:
                comparison_text = "equal to the dataset average"

            st.html(f"""
            <div class="summary-card" style="margin-top:14px;text-align:left;">
                <div class="summary-label">HOW TO READ THIS ESTIMATE</div>
                <div class="summary-value" style="font-size:16px;">
                    {comparison_text}
                </div>
                <div class="summary-label" style="line-height:1.6;margin-top:8px;">
                    The reference dataset has an average GPA of 9.03.
                    This comparison provides context only; it is not a grade
                    category, student rank, or measure of individual potential.
                </div>
            </div>
            """)

        strengths, focus_areas = build_student_insights(
            sports_label,
            goal_label,
            health_label,
            advisor_label,
            mobile_label,
            exercise_label
        )

        with insight_col:
            strength_cards = "".join(
                f"""
                <div class="summary-card"
                     style="text-align:left;margin-bottom:10px;padding:12px;">
                    <div class="summary-value" style="font-size:14px;">
                        ✓ {title}
                    </div>
                    <div class="summary-label"
                         style="line-height:1.6;margin-top:7px;">
                        {description}
                    </div>
                </div>
                """
                for title, description in strengths[:4]
            )

            st.html(f"""
            <div class="result-panel" style="text-align:left;min-height:360px;">
                <div class="result-label" style="text-align:center;">
                    STUDENT STRENGTHS
                </div>
                <div style="height:18px;"></div>
                {strength_cards}
            </div>
            """)

        st.markdown("### 🎯 Recommended Action Plan")
        st.write(
            "Practical suggestions based on the selected student factors. "
            "Choose the actions that are relevant and realistic for you."
        )

        if focus_areas:
            for index, (title, description) in enumerate(focus_areas, start=1):
                st.html(f"""
                <div class="glass-card" style="min-height:0;margin-bottom:12px;">
                    <div style="color:#b9aaff;font-size:11px;font-weight:700;
                                letter-spacing:1.5px;">
                        ACTION {index}
                    </div>
                    <div class="card-title">{title}</div>
                    <div class="card-description"
                         style="font-size:13px;line-height:1.7;">
                        {description}
                    </div>
                </div>
                """)
        else:
            st.success(
                "Your selected factors do not indicate a specific focus area "
                "in this simple rule-based guide. Continue reviewing your "
                "study routine and setting achievable goals."
            )

        st.caption(
            "These insights are general habit-based suggestions generated "
            "from the selected options. They are not medical advice and do "
            "not explain or cause the predicted GPA."
        )

        st.info(
            "This is an experimental GPA estimate based on six contextual "
            "features from a student dataset collected in Guntur, Andhra "
            "Pradesh, during 2017–18. Validation performance is limited. "
            "Do not use this estimate for admissions, grading, placement, "
            "or other high-stakes decisions."
        )

    except Exception as exc:
        st.error("Prediction could not be generated.")
        st.exception(exc)

# =========================================================
# 9. FOOTER
# =========================================================

st.html("""
<div class="footer">
    <div style="font-size:18px;color:#ffffff;font-weight:700;">
        🎓 SmartGrade AI
    </div>
    <br>
    Student Academic Performance Analysis and Prediction System
    <br><br>
    Built with Python · Scikit-learn · Streamlit
    <br>
    © 2026 SmartGrade AI
</div>
""")
