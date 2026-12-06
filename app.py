
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Loan Default Prediction",
    page_icon="🏦",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------

MODEL_PATH = Path(__file__).parent / "model.pkl"
model = joblib.load(MODEL_PATH)

# ---------------- PINK THEME ----------------

st.markdown("""
<style>
.stApp {
    background-color: #FFF0F5;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #B83265 !important;
}
.stApp p, .stApp label,
.stApp [data-testid="stWidgetLabel"] p {
    color: #593044 !important;
}
.stNumberInput input {
    background-color: white !important;
    color: #593044 !important;
    border: 1px solid #D94F85 !important;
}
.stSelectbox [data-baseweb="select"] > div {
    background-color: white !important;
    color: #593044 !important;
    border: 1px solid #D94F85 !important;
}
div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: white !important;
    color: #593044 !important;
}
li[role="option"] {
    background-color: white !important;
    color: #593044 !important;
}
li[role="option"]:hover,
li[aria-selected="true"] {
    background-color: #F8C8DA !important;
    color: #B83265 !important;
}
div.stButton > button {
    background-color: #D94F85 !important;
    color: white !important;
    border-radius: 12px;
    border: none !important;
    font-weight: bold;
}
div.stButton > button:hover {
    background-color: #B83265 !important;
}
div[data-testid="stMetric"] {
    background-color: white !important;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #F3B6CD;
}
.stProgress > div > div > div > div {
    background-color: #D94F85 !important;
}
hr {
    border-color: #F3B6CD !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.title("🏦 Loan Default Prediction System")

st.markdown("""
### Welcome! 💗

This application uses Machine Learning to predict
the possibility of a loan applicant defaulting on a loan.
""")

st.divider()

# ---------------- APPLICANT DATA ----------------

applicant_data = {

    "Custom Applicant": {
        "age": 30,
        "income": 50000,
        "loan_amount": 20000,
        "credit_score": 650,
        "months": 24,
        "lines": 3,
        "rate": 10.5,
        "term": 24,
        "dti": 0.35,
        "education": "Bachelor's",
        "employment": "Full-time",
        "marital": "Single",
        "mortgage": "No",
        "dependents": "No",
        "purpose": "Other",
        "cosigner": "No"
    },

    "Test Applicant 1 - Low Default Risk": {
        "age": 35,
        "income": 100000,
        "loan_amount": 15000,
        "credit_score": 800,
        "months": 120,
        "lines": 2,
        "rate": 5.0,
        "term": 12,
        "dti": 0.10,
        "education": "Master's",
        "employment": "Full-time",
        "marital": "Married",
        "mortgage": "No",
        "dependents": "No",
        "purpose": "Education",
        "cosigner": "Yes"
    },

    "Test Applicant 2 - High Default Risk": {
        "age": 22,
        "income": 15000,
        "loan_amount": 100000,
        "credit_score": 350,
        "months": 0,
        "lines": 10,
        "rate": 25.0,
        "term": 60,
        "dti": 0.90,
        "education": "High School",
        "employment": "Unemployed",
        "marital": "Single",
        "mortgage": "Yes",
        "dependents": "Yes",
        "purpose": "Other",
        "cosigner": "No"
    }
}

# ---------------- UPDATE APPLICANT ----------------

def update_applicant():

    selected = st.session_state.applicant_type

    for key, value in applicant_data[selected].items():
        st.session_state[key] = value


if "applicant_type" not in st.session_state:
    st.session_state.applicant_type = "Custom Applicant"

st.selectbox(
    "Choose an applicant",
    list(applicant_data.keys()),
    key="applicant_type",
    on_change=update_applicant
)

# Initialize values only once.
# Preset selection changes are handled by update_applicant().

selected_data = applicant_data[st.session_state.applicant_type]

for key, value in selected_data.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- APPLICANT INFORMATION ----------------

st.header("📋 Applicant Information")
st.caption("You can change these values even for preset applicants.")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age", min_value=18, max_value=100, key="age"
    )

    income = st.number_input(
        "Annual Income", min_value=0, key="income"
    )

    loan_amount = st.number_input(
        "Loan Amount", min_value=0, key="loan_amount"
    )

    credit_score = st.number_input(
        "Credit Score", min_value=300, max_value=850, key="credit_score"
    )

with col2:

    months_employed = st.number_input(
        "Months Employed", min_value=0, key="months"
    )

    num_credit_lines = st.number_input(
        "Number of Credit Lines", min_value=0, key="lines"
    )

    interest_rate = st.number_input(
        "Interest Rate (%)", min_value=0.0, key="rate"
    )

    loan_term = st.number_input(
        "Loan Term (Months)", min_value=1, key="term"
    )

# ---------------- ADDITIONAL DETAILS ----------------

st.divider()
st.header("📊 Additional Details")

col3, col4 = st.columns(2)

with col3:

    dti_ratio = st.number_input(
        "DTI Ratio",
        min_value=0.0,
        max_value=1.0,
        key="dti"
    )

    education = st.selectbox(
        "Education",
        ["Bachelor's", "Master's", "High School", "PhD"],
        key="education"
    )

    employment = st.selectbox(
        "Employment Type",
        ["Full-time", "Unemployed", "Self-employed", "Part-time"],
        key="employment"
    )

    marital_status = st.selectbox(
        "Marital Status",
        ["Divorced", "Married", "Single"],
        key="marital"
    )

with col4:

    mortgage = st.selectbox(
        "Has Mortgage?",
        ["Yes", "No"],
        key="mortgage"
    )

    dependents = st.selectbox(
        "Has Dependents?",
        ["Yes", "No"],
        key="dependents"
    )

    loan_purpose = st.selectbox(
        "Loan Purpose",
        ["Other", "Auto", "Business", "Home", "Education"],
        key="purpose"
    )

    co_signer = st.selectbox(
        "Has Co-Signer?",
        ["Yes", "No"],
        key="cosigner"
    )

# ---------------- PREDICTION ----------------

st.divider()
st.header("🔍 Loan Default Prediction")

if st.button(
    "Predict Default 💗",
    type="primary",
    use_container_width=True
):

    new_applicant = pd.DataFrame([{
        "Age": age,
        "Income": income,
        "LoanAmount": loan_amount,
        "CreditScore": credit_score,
        "MonthsEmployed": months_employed,
        "NumCreditLines": num_credit_lines,
        "InterestRate": interest_rate,
        "LoanTerm": loan_term,
        "DTIRatio": dti_ratio,
        "Education": education,
        "EmploymentType": employment,
        "MaritalStatus": marital_status,
        "HasMortgage": mortgage,
        "HasDependents": dependents,
        "LoanPurpose": loan_purpose,
        "HasCoSigner": co_signer
    }])

    # Feature Engineering
    new_applicant["Loan_to_Income"] = (
        new_applicant["LoanAmount"] /
        (new_applicant["Income"] + 1)
    )

    try:

        prediction = model.predict(new_applicant)
        probability = model.predict_proba(new_applicant)[0][1]

        st.divider()
        st.subheader("📌 Prediction Result")

        st.metric(
            "Default Probability",
            f"{probability * 100:.2f}%"
        )

        st.progress(float(probability))

        if prediction[0] == 1:

            st.error("⚠️ Likely to Default")

            st.write(
                "The model predicts that this applicant "
                "may default on the loan."
            )

        else:

            st.success("✅ Likely to Not Default")

            st.write(
                "The model predicts that this applicant "
                "is less likely to default."
            )

    except Exception as e:

        st.error(f"Prediction Error: {e}")

# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<center>
<h4 style="color:#B83265;">Loan Default Prediction System 💗</h4>
<p>Machine Learning Academic Project</p>
<p style="font-size:12px;">
For academic purposes only. Predictions are estimates and
should not be used as the sole basis for real lending decisions.
</p>
</center>
""", unsafe_allow_html=True)
