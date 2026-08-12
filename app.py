import streamlit as st


def clamp_score(value):
    return max(1, min(10, value))


def calculate_dress_score(dress_size):
    return clamp_score(14 - dress_size)


def calculate_age_score(age):
    if age <= 25:
        return 10

    return clamp_score(10 - (age - 25))


def calculate_kids_score(num_kids):
    if num_kids == 0:
        return 10

    return max(1, 10 - (num_kids * 5))


def calculate_fathers_score(num_fathers, num_kids):
    if num_kids == 0:
        return 10

    return max(1, 10 - ((num_fathers - 1) * 5))


def calculate_final_score(
    face_score,
    dress_size,
    age,
    cooperativeness_score,
    finishing_skills_score,
    num_kids,
    num_fathers
):
    dress_score = calculate_dress_score(dress_size)
    age_score = calculate_age_score(age)
    kids_score = calculate_kids_score(num_kids)
    fathers_score = calculate_fathers_score(num_fathers, num_kids)

    final_score = (
        face_score
        + dress_score
        + age_score
        + cooperativeness_score
        + finishing_skills_score
        + kids_score
        + fathers_score
    ) / 7

    return round(final_score, 1)


st.set_page_config(
    page_title="Relationship Value Calculator",
    page_icon="◆",
    layout="centered"
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Instrument+Serif:ital@0;1&display=swap');

    :root {
        --bg: #121417;
        --card: #1c1f24;
        --card-elevated: #23272e;
        --border: rgba(255, 255, 255, 0.08);
        --text: #f4f5f7;
        --muted: #9aa3af;
        --accent: #c2a36b;
        --accent-hover: #d4b67d;
        --accent-soft: rgba(194, 163, 107, 0.16);
        --shadow: 0 18px 48px rgba(0, 0, 0, 0.35);
    }

    html, body, [data-testid="stAppViewContainer"], .stApp {
        background: var(--bg) !important;
        color: var(--text) !important;
        font-family: "DM Sans", sans-serif !important;
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    [data-testid="stToolbar"],
    #MainMenu,
    footer,
    header [data-testid="stDecoration"] {
        visibility: hidden;
        height: 0;
    }

    .block-container {
        max-width: 760px !important;
        padding: 2.1rem 1.75rem 2rem !important;
        background: linear-gradient(180deg, #20242b 0%, var(--card) 100%);
        border: 1px solid var(--border);
        border-radius: 22px;
        box-shadow: var(--shadow);
        margin-top: 1.5rem !important;
        margin-bottom: 2rem !important;
    }

    .calc-shell {
        display: none;
    }

    .calc-title {
        font-family: "Instrument Serif", Georgia, serif;
        font-size: clamp(1.25rem, 3.2vw, 1.7rem);
        font-weight: 400;
        letter-spacing: -0.02em;
        color: var(--text);
        margin: 0 0 0.2rem 0;
        line-height: 1.05;
        white-space: nowrap;
    }

    .calc-subtitle {
        color: var(--muted);
        font-size: 0.98rem;
        margin: 0 0 1.35rem 0;
        line-height: 1.5;
    }

    .calc-divider {
        height: 1px;
        background: var(--border);
        margin: 0 0 1.5rem 0;
        border: 0;
    }

    .section-label {
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: var(--accent);
        margin: 0.35rem 0 0.85rem 0;
    }

    .section-gap {
        height: 1.15rem;
    }

    .group-divider {
        height: 1px;
        background: var(--border);
        margin: 1.35rem 0 1.15rem 0;
        border: 0;
    }

    label, [data-testid="stWidgetLabel"] p {
        color: var(--text) !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
    }

    [data-testid="stCaptionContainer"] p,
    .stCaption, small {
        color: var(--muted) !important;
        font-size: 0.82rem !important;
        line-height: 1.45 !important;
    }

    div[data-baseweb="input"],
    [data-testid="stNumberInput"] div[data-baseweb="base-input"],
    [data-testid="stNumberInput"] [data-baseweb="input"],
    [data-testid="stNumberInput"] input {
        background-color: var(--card-elevated) !important;
        color: var(--text) !important;
        border-color: var(--border) !important;
        border-radius: 12px !important;
        caret-color: var(--accent) !important;
    }

    div[data-baseweb="input"] > div,
    [data-testid="stNumberInput"] > div > div {
        background-color: transparent !important;
    }

    .stNumberInput input,
    [data-testid="stNumberInput"] input {
        color: var(--text) !important;
        background: transparent !important;
        -webkit-text-fill-color: var(--text) !important;
    }

    [data-testid="stNumberInput"] button {
        color: var(--muted) !important;
        background: transparent !important;
        border-color: var(--border) !important;
    }

    [data-testid="stNumberInput"] button:hover {
        color: var(--accent) !important;
        background: var(--accent-soft) !important;
    }

    [data-testid="stNumberInput"] [disabled],
    [data-testid="stNumberInput"]:has(input:disabled) [data-baseweb="input"],
    [data-testid="stNumberInput"] input:disabled {
        opacity: 0.45 !important;
        background-color: #1a1d22 !important;
        color: var(--muted) !important;
        -webkit-text-fill-color: var(--muted) !important;
    }

    [data-testid="stNumberInput"] {
        max-width: 100%;
    }

    [data-testid="stSegmentedControl"] button,
    [data-testid="stButtonGroup"] button {
        background: var(--card-elevated) !important;
        color: var(--muted) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
    }

    [data-testid="stSegmentedControl"] button[aria-checked="true"],
    [data-testid="stButtonGroup"] button[aria-checked="true"],
    [data-testid="stSegmentedControl"] button[kind="primary"],
    [data-testid="stButtonGroup"] button[kind="primary"] {
        background: var(--accent-soft) !important;
        color: var(--text) !important;
        border-color: var(--accent) !important;
        box-shadow: inset 0 0 0 1px rgba(194, 163, 107, 0.35);
    }

    .stButton > button {
        width: 100% !important;
        background: var(--accent) !important;
        color: #16181c !important;
        border: none !important;
        border-radius: 14px !important;
        padding: 0.95rem 1.25rem !important;
        font-size: 1.05rem !important;
        font-weight: 650 !important;
        letter-spacing: 0.01em !important;
        box-shadow: 0 10px 24px rgba(194, 163, 107, 0.22) !important;
        transition: background 0.18s ease, transform 0.18s ease, box-shadow 0.18s ease !important;
    }

    .stButton > button:hover {
        background: var(--accent-hover) !important;
        transform: translateY(-1px);
        box-shadow: 0 14px 28px rgba(194, 163, 107, 0.3) !important;
        color: #111 !important;
    }

    .stButton > button:focus {
        box-shadow: 0 0 0 2px rgba(194, 163, 107, 0.35) !important;
    }

    [data-testid="stProgress"] > div > div > div > div {
        background: linear-gradient(90deg, #a8894f 0%, var(--accent) 100%) !important;
    }

    [data-testid="stProgress"] > div > div {
        background: rgba(255, 255, 255, 0.06) !important;
        border-radius: 999px !important;
        height: 10px !important;
    }

    .result-panel {
        margin-top: 1.35rem;
        margin-bottom: 0.75rem;
        background: var(--card-elevated);
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 1.4rem 1.35rem 1.1rem;
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.03);
    }

    .result-label {
        color: var(--muted);
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 0.35rem;
    }

    .result-score {
        font-family: "Instrument Serif", Georgia, serif;
        font-size: clamp(2.8rem, 8vw, 3.6rem);
        color: var(--text);
        line-height: 1;
        margin: 0.15rem 0 1rem 0;
    }

    .result-score span {
        color: var(--accent);
    }

    .score-track {
        width: 100%;
        height: 10px;
        background: rgba(255, 255, 255, 0.06);
        border-radius: 999px;
        overflow: hidden;
    }

    .score-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #a8894f 0%, var(--accent) 100%);
        box-shadow: 0 0 16px rgba(194, 163, 107, 0.35);
    }

    [data-testid="stHorizontalBlock"] {
        gap: 1rem !important;
    }

    @media (max-width: 700px) {
        .block-container {
            padding: 1.35rem 1.05rem 1.25rem !important;
            border-radius: 18px;
            margin-top: 0.75rem !important;
        }

        [data-testid="stHorizontalBlock"] {
            flex-direction: column !important;
            gap: 0.35rem !important;
        }

        [data-testid="stHorizontalBlock"] > div {
            width: 100% !important;
            min-width: 100% !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)

if "overall_score" not in st.session_state:
    st.session_state.overall_score = None

st.markdown('<h1 class="calc-title">Relationship Value Calculator</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="calc-subtitle">Enter the information below to calculate the overall score.</p>',
    unsafe_allow_html=True
)
st.markdown('<hr class="calc-divider" />', unsafe_allow_html=True)

st.markdown('<div class="section-label">Appearance</div>', unsafe_allow_html=True)

face = st.segmented_control(
    "Facial Attractiveness",
    options=list(range(1, 11)),
    default=5,
    selection_mode="single",
    required=True,
    width="stretch",
    key="face"
)
st.caption("Rate with no makeup.")

dress_col, age_col = st.columns(2)

with dress_col:
    dress_size = st.number_input(
        "Dress Size",
        min_value=0,
        max_value=40,
        value=8,
        step=1,
        key="dress_size"
    )

with age_col:
    age = st.number_input(
        "Age",
        min_value=18,
        max_value=122,
        value=25,
        step=1,
        key="age"
    )

st.markdown('<hr class="group-divider" />', unsafe_allow_html=True)
st.markdown('<div class="section-label">Household Compatibility</div>', unsafe_allow_html=True)

cooperativeness = st.segmented_control(
    "Cooperativeness",
    options=list(range(1, 11)),
    default=5,
    selection_mode="single",
    required=True,
    width="stretch",
    key="cooperativeness"
)
st.caption("Supports household leadership and handles disagreements respectfully and privately.")

st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)

finishing_skills = st.segmented_control(
    "Finishing Skills",
    options=list(range(1, 11)),
    default=5,
    selection_mode="single",
    required=True,
    width="stretch",
    key="finishing_skills"
)
st.caption("Cooking, cleaning, laundry, organizing, and family planning.")

st.markdown('<hr class="group-divider" />', unsafe_allow_html=True)
st.markdown('<div class="section-label">Family History</div>', unsafe_allow_html=True)

kids_col, fathers_col = st.columns(2)

with kids_col:
    num_kids = st.number_input(
        "Number of Kids",
        min_value=0,
        max_value=20,
        value=0,
        step=1,
        key="num_kids"
    )

with fathers_col:
    num_fathers = st.number_input(
        "Number of Different Fathers",
        min_value=1 if num_kids > 0 else 0,
        max_value=20,
        value=1,
        step=1,
        disabled=(num_kids == 0),
        key="num_fathers"
    )
    if num_kids == 0:
        st.caption("Only applicable if Number of Kids is greater than 0.")

st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)

calculate_clicked = st.button(
    "Calculate Score",
    type="primary",
    use_container_width=True,
    key="calculate_score"
)

if calculate_clicked:
    st.session_state.overall_score = calculate_final_score(
        int(face),
        int(dress_size),
        int(age),
        int(cooperativeness),
        int(finishing_skills),
        int(num_kids),
        int(num_fathers)
    )

if st.session_state.overall_score is not None:
    score = st.session_state.overall_score
    fill_percent = max(0.0, min(1.0, score / 10))
    st.markdown(
        f"""
        <div class="result-panel">
            <div class="result-label">Overall Score</div>
            <div class="result-score"><span>{score}</span> / 10</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.progress(fill_percent)
