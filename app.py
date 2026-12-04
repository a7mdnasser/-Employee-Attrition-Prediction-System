import os
import joblib
import pandas as pd
import streamlit as st


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "attrition_model.pkl")

artifact = joblib.load(MODEL_PATH)
model = artifact["model"]
feature_columns = artifact["feature_columns"]



st.set_page_config(
    page_title="Employee Attrition Prediction",
    page_icon="👥",
    layout="wide"
)



st.markdown("""
<style>
.stApp {
    background: #111116;
    color: #F4F4F5;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

h1, h2, h3, p, label {
    color: #F4F4F5 !important;
}

/* Hero */
.hero {
    background: linear-gradient(135deg, #211A35, #30204D);
    padding: 38px;
    border-radius: 20px;
    border: 1px solid #49336B;
    margin-bottom: 30px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 36px;
    font-weight: 750;
    margin-bottom: 12px;
}

.hero p {
    color: #C4B5FD !important;
    font-size: 16px;
}

/* Form */
div[data-testid="stForm"] {
    background: #1C1B24;
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #34313F;
}

div[data-testid="stForm"] h2,
div[data-testid="stForm"] h3 {
    color: #A78BFA !important;
    font-weight: 700;
}

[data-testid="stWidgetLabel"] p {
    color: #D4D4D8 !important;
    font-weight: 600;
}

/* Inputs */
.stNumberInput input {
    background: #272631 !important;
    color: #FFFFFF !important;
    border: 1px solid #454152 !important;
    border-radius: 9px;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #272631 !important;
    color: #FFFFFF !important;
    border-color: #454152 !important;
    border-radius: 9px;
}

/* Submit button */
div[data-testid="stFormSubmitButton"] button {
    background: #8B5CF6 !important;
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 13px 25px;
    font-weight: 700;
    width: 100%;
    transition: 0.2s;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #7C3AED !important;
    transform: translateY(-2px);
}

hr {
    border-color: #34313F !important;
}
</style>
""", unsafe_allow_html=True)



st.markdown("""
<div class="hero">
    <h1>Employee Attrition Prediction</h1>
    <p>
        Intelligent HR Analytics Platform<br>
        Predict employee attrition risk using Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)

st.header("Employee Information")



with st.form("employee_form"):


    st.subheader("Personal Information")
    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input("Age", 18, 60, 30)
        gender = st.selectbox("Gender", ["Female", "Male"])
        marital_status = st.selectbox(
            "Marital Status",
            ["Divorced", "Married", "Single"]
        )

    with col2:
        education = st.number_input("Education Level", 1, 5, 3)
        education_field = st.selectbox(
            "Education Field",
            [
                "Human Resources",
                "Life Sciences",
                "Marketing",
                "Medical",
                "Other",
                "Technical Degree"
            ]
        )
        distance = st.number_input("Distance From Home", 1, 29, 5)

    with col3:
        department = st.selectbox(
            "Department",
            ["Human Resources", "Research & Development", "Sales"]
        )
        job_role = st.selectbox(
            "Job Role",
            [
                "Healthcare Representative",
                "Human Resources",
                "Laboratory Technician",
                "Manager",
                "Manufacturing Director",
                "Research Director",
                "Research Scientist",
                "Sales Executive",
                "Sales Representative"
            ]
        )
        business_travel = st.selectbox(
            "Business Travel",
            ["Non-Travel", "Travel_Frequently", "Travel_Rarely"]
        )

    st.divider()


    st.subheader("Job & Compensation")
    col1, col2, col3 = st.columns(3)

    with col1:
        daily_rate = st.number_input("Daily Rate", 103, 1499, 800)
        hourly_rate = st.number_input("Hourly Rate", 30, 100, 65)
        monthly_income = st.number_input(
            "Monthly Income", 1009, 19973, 5000
        )

    with col2:
        monthly_rate = st.number_input(
            "Monthly Rate", 2094, 26999, 14000
        )
        job_level = st.number_input("Job Level", 1, 5, 2)
        percent_salary_hike = st.number_input(
            "Percent Salary Hike", 11, 25, 14
        )

    with col3:
        stock_option = st.number_input("Stock Option Level", 0, 3, 1)
        num_companies = st.number_input(
            "Number of Previous Companies", 0, 9, 2
        )
        overtime = st.selectbox("OverTime", ["No", "Yes"])

    st.divider()


    st.subheader("Work Experience & Satisfaction")
    col1, col2, col3 = st.columns(3)

    with col1:
        total_working_years = st.number_input(
            "Total Working Years", 0, 40, 8
        )
        years_at_company = st.number_input(
            "Years At Company", 0, 37, 5
        )
        years_in_current_role = st.number_input(
            "Years In Current Role", 0, 17, 3
        )
        years_with_manager = st.number_input(
            "Years With Current Manager", 0, 17, 3
        )

    with col2:
        years_since_promotion = st.number_input(
            "Years Since Last Promotion", 0, 15, 1
        )
        training_times = st.number_input(
            "Training Times Last Year", 0, 6, 3
        )
        environment_satisfaction = st.number_input(
            "Environment Satisfaction", 1, 4, 3
        )
        job_satisfaction = st.number_input(
            "Job Satisfaction", 1, 4, 3
        )

    with col3:
        job_involvement = st.number_input(
            "Job Involvement", 1, 4, 3
        )
        relationship_satisfaction = st.number_input(
            "Relationship Satisfaction", 1, 4, 3
        )
        work_life_balance = st.number_input(
            "Work Life Balance", 1, 4, 3
        )
        performance_rating = st.number_input(
            "Performance Rating", 3, 4, 3
        )

    st.divider()
    submitted = st.form_submit_button("Predict Attrition")


# -------------------------------------------------
# 6. Prepare input, predict, and display result
# -------------------------------------------------
if submitted:

    input_data = {
        "Age": age,
        "DailyRate": daily_rate,
        "DistanceFromHome": distance,
        "Education": education,
        "EnvironmentSatisfaction": environment_satisfaction,
        "Gender": 0 if gender == "Female" else 1,
        "HourlyRate": hourly_rate,
        "JobInvolvement": job_involvement,
        "JobLevel": job_level,
        "JobSatisfaction": job_satisfaction,
        "MonthlyIncome": monthly_income,
        "MonthlyRate": monthly_rate,
        "NumCompaniesWorked": num_companies,
        "OverTime": 0 if overtime == "No" else 1,
        "PercentSalaryHike": percent_salary_hike,
        "PerformanceRating": performance_rating,
        "RelationshipSatisfaction": relationship_satisfaction,
        "StockOptionLevel": stock_option,
        "TotalWorkingYears": total_working_years,
        "TrainingTimesLastYear": training_times,
        "WorkLifeBalance": work_life_balance,
        "YearsAtCompany": years_at_company,
        "YearsInCurrentRole": years_in_current_role,
        "YearsSinceLastPromotion": years_since_promotion,
        "YearsWithCurrManager": years_with_manager
    }

    input_df = pd.DataFrame([input_data])

    # One-Hot Encoding: Business Travel
    input_df["BusinessTravel_Travel_Frequently"] = int(
        business_travel == "Travel_Frequently"
    )
    input_df["BusinessTravel_Travel_Rarely"] = int(
        business_travel == "Travel_Rarely"
    )

    # One-Hot Encoding: Department
    input_df["Department_Research & Development"] = int(
        department == "Research & Development"
    )
    input_df["Department_Sales"] = int(department == "Sales")

    # One-Hot Encoding: Education Field
    input_df["EducationField_Life Sciences"] = int(
        education_field == "Life Sciences"
    )
    input_df["EducationField_Marketing"] = int(
        education_field == "Marketing"
    )
    input_df["EducationField_Medical"] = int(
        education_field == "Medical"
    )
    input_df["EducationField_Other"] = int(
        education_field == "Other"
    )
    input_df["EducationField_Technical Degree"] = int(
        education_field == "Technical Degree"
    )

    # One-Hot Encoding: Job Role
    input_df["JobRole_Human Resources"] = int(
        job_role == "Human Resources"
    )
    input_df["JobRole_Laboratory Technician"] = int(
        job_role == "Laboratory Technician"
    )
    input_df["JobRole_Manager"] = int(job_role == "Manager")
    input_df["JobRole_Manufacturing Director"] = int(
        job_role == "Manufacturing Director"
    )
    input_df["JobRole_Research Director"] = int(
        job_role == "Research Director"
    )
    input_df["JobRole_Research Scientist"] = int(
        job_role == "Research Scientist"
    )
    input_df["JobRole_Sales Executive"] = int(
        job_role == "Sales Executive"
    )
    input_df["JobRole_Sales Representative"] = int(
        job_role == "Sales Representative"
    )

    # One-Hot Encoding: Marital Status
    input_df["MaritalStatus_Married"] = int(
        marital_status == "Married"
    )
    input_df["MaritalStatus_Single"] = int(
        marital_status == "Single"
    )

    # Match the exact feature order used during model training
    input_df = input_df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Prediction
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    # Risk level (display category only)
    if probability < 0.30:
        risk_level = "Low Risk"
        risk_color = "#22C55E"
    elif probability < 0.60:
        risk_level = "Medium Risk"
        risk_color = "#F59E0B"
    else:
        risk_level = "High Risk"
        risk_color = "#EF4444"

    # Prediction status
    if prediction == 1:
        result_title = "Employee Likely to Leave"
        result_description = (
            "The model predicts potential employee attrition."
        )
        result_icon = "⚠️"
        result_color = "#EF4444"
    else:
        result_title = "Employee Likely to Stay"
        result_description = (
            "The model predicts that the employee will stay."
        )
        result_icon = "✓"
        result_color = "#22C55E"

    # Result section
    st.divider()
    st.subheader("Prediction Analysis")

    result_card = f"""
    <div style="
        background-color: #1C1B24;
        border: 1px solid #454152;
        border-radius: 18px;
        padding: 28px;
        margin-top: 15px;
    ">
        <h2 style="color: {result_color}; margin: 0 0 10px 0;">
            {result_icon} {result_title}
        </h2>

        <p style="color: #A1A1AA;">
            {result_description}
        </p>

        <hr style="border-color: #34313F;">

        <div style="
            display: flex;
            justify-content: space-between;
            align-items: center;
        ">
            <span style="color: #D4D4D8;">
                Attrition Probability
            </span>
            <span style="
                color: #A78BFA;
                font-size: 28px;
                font-weight: bold;
            ">
                {probability:.2%}
            </span>
        </div>

        <div style="
            background: #34313F;
            height: 12px;
            border-radius: 10px;
            margin-top: 15px;
            overflow: hidden;
        ">
            <div style="
                background: #8B5CF6;
                width: {probability * 100}%;
                height: 100%;
                border-radius: 10px;
            "></div>
        </div>

        <div style="
            display: flex;
            justify-content: space-between;
            margin-top: 22px;
        ">
            <span style="color: #A1A1AA;">
                Risk Classification
            </span>
            <span style="color: {risk_color}; font-weight: bold;">
                {risk_level}
            </span>
        </div>
    </div>
    """

    # Streamlit 1.63.0 supports st.html()
    st.html(result_card)

    st.caption(
        "Note: Risk levels are illustrative display categories. "
        "The probability is a model estimate, not a guarantee."
    )
