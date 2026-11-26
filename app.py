
import streamlit as st
import pandas as pd
import joblib

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="InsurePredict",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Indicative conversion rate - update when needed
USD_TO_INR = 92.57


# =====================================
# 2. CUSTOM DESIGN
# =====================================

st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #0B1220;
    color: #F1F5F9;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Headings */
h1, h2, h3 {
    color: #F8FAFC !important;
}

p {
    color: #AAB8CC;
}

/* Hero container */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #111D30;
    border: 1px solid #263B55;
    border-radius: 16px;
}

/* Form */
div[data-testid="stForm"] {
    background-color: #111D30;
    border: 1px solid #263B55;
    border-radius: 16px;
    padding: 24px;
}

/* Input boxes */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #17263C;
    border-color: #344963;
    border-radius: 9px;
}

/* Labels */
label {
    color: #D8E2F0 !important;
}

/* Main button */
div[data-testid="stFormSubmitButton"] button {
    width: 100%;
    height: 52px;
    border-radius: 10px;
    border: none;
    background: linear-gradient(90deg, #087F8C, #13B8A5);
    color: white;
    font-size: 16px;
    font-weight: 700;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #087F8C;
    color: white;
    border: none;
}

/* Metric */
div[data-testid="stMetric"] {
    background-color: #142238;
    border: 1px solid #29425D;
    border-radius: 12px;
    padding: 16px;
}

/* Result styling */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Radio */
div[role="radiogroup"] label {
    color: #E2E8F0 !important;
}

/* Divider */
hr {
    border-color: #293B52;
}

/* Footer */
.footer {
    text-align: center;
    color: #718096;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 3. LOAD MODEL
# =====================================

@st.cache_resource
def load_model():
    return joblib.load("insurance_model.pkl")


try:
    model_data = load_model()

    model = model_data["model"]
    columns = model_data["columns"]

except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()


# =====================================
# 4. INDIAN CURRENCY FORMAT
# =====================================

def format_inr(amount):

    amount = round(amount, 2)

    whole, decimal = f"{amount:.2f}".split(".")

    if len(whole) > 3:

        last_three = whole[-3:]
        remaining = whole[:-3]

        groups = []

        while remaining:
            groups.insert(0, remaining[-2:])
            remaining = remaining[:-2]

        whole = ",".join(groups) + "," + last_three

    return f"₹{whole}.{decimal}"


# =====================================
# 5. HERO SECTION
# =====================================

with st.container(border=True):

    st.caption("✦ SMART INSURANCE ANALYTICS")

    st.title("Insurance, made smarter.")

    st.write(
        "Estimate your medical insurance charges "
        "using Machine Learning. Enter your details "
        "and get your prediction instantly."
    )


st.write("")


# =====================================
# 6. FEATURE CARDS
# =====================================

c1, c2, c3 = st.columns(3)

with c1:
    with st.container(border=True):
        st.subheader("✦ ML Powered")
        st.caption("Linear Regression model")

with c2:
    with st.container(border=True):
        st.subheader("⌘ Simple Inputs")
        st.caption("Six insurance parameters")

with c3:
    with st.container(border=True):
        st.subheader("◎ Instant Results")
        st.caption("Prediction in your currency")


st.write("")


# =====================================
# 7. CURRENCY SELECTION
# =====================================

st.subheader("Choose your currency")

currency = st.radio(
    "Select display currency",
    ["INR (₹) - Indian Rupee", "USD ($) - US Dollar"],
    horizontal=True,
    label_visibility="collapsed"
)


# =====================================
# 8. INPUT FORM
# =====================================

st.write("")

st.subheader("Your Insurance Profile")

st.caption(
    "Provide your details below to estimate your insurance charges."
)

with st.form("insurance_form"):

    st.markdown("#### Personal Information")

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=25
        )

        sex = st.selectbox(
            "Gender",
            ["male", "female"]
        )

        bmi = st.number_input(
            "Body Mass Index (BMI)",
            min_value=10.0,
            max_value=60.0,
            value=25.0,
            step=0.1
        )

    with col2:

        children = st.number_input(
            "Number of Children",
            min_value=0,
            max_value=10,
            value=0
        )

        smoker = st.selectbox(
            "Smoking Status",
            ["no", "yes"]
        )

        region = st.selectbox(
            "Region",
            ["northeast", "northwest", "southeast", "southwest"]
        )

    st.write("")

    predict_button = st.form_submit_button(
        "✦ Predict Insurance Charges"
    )


# =====================================
# 9. PREDICTION
# =====================================

if predict_button:

    input_data = pd.DataFrame({
        "age": [age],
        "sex": [sex],
        "bmi": [bmi],
        "children": [children],
        "smoker": [smoker],
        "region": [region]
    })

    input_encoded = pd.get_dummies(input_data)

    input_encoded = input_encoded.reindex(
        columns=columns,
        fill_value=0
    )

    try:

        prediction = float(
            model.predict(input_encoded)[0]
        )

        if prediction < 0:
            st.error("Invalid negative prediction. Please check your model.")
            st.stop()

        st.session_state["prediction_usd"] = prediction

    except Exception as e:

        st.error(f"Prediction failed: {e}")


# =====================================
# 10. DISPLAY RESULT
# =====================================

if "prediction_usd" in st.session_state:

    prediction_usd = st.session_state["prediction_usd"]

    st.write("")

    st.subheader("Your Prediction")

    if currency == "INR (₹) - Indian Rupee":

        final_amount = prediction_usd * USD_TO_INR

        display_amount = format_inr(final_amount)

        equivalent = f"${prediction_usd:,.2f}"

    else:

        display_amount = f"${prediction_usd:,.2f}"

        equivalent = format_inr(
            prediction_usd * USD_TO_INR
        )

    with st.container(border=True):

        st.caption("ESTIMATED INSURANCE CHARGES")

        st.title(display_amount)

        st.caption(
            f"Equivalent amount: {equivalent}"
        )

        st.divider()

        r1, r2, r3 = st.columns(3)

        r1.metric("Age", f"{age} years")
        r2.metric("BMI", f"{bmi:.1f}")
        r3.metric("Smoker", smoker.capitalize())

    st.caption(
        f"Conversion reference: 1 USD = ₹{USD_TO_INR:.2f}. "
        "Indicative rate only, not live exchange data."
    )

    st.info(
        "This is an estimated result generated by your "
        "Linear Regression model. It is not an actual "
        "insurance quotation."
    )


# =====================================
# 11. FOOTER
# =====================================

st.write("")
st.divider()

st.markdown(
    '<div class="footer">'
    'INSUREPREDICT | POWERED BY PYTHON, STREAMLIT & SCIKIT-LEARN'
    '</div>',
    unsafe_allow_html=True
)
