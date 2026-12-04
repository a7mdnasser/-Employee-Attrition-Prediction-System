# Employee Attrition Prediction System

## Project Overview

Employee Attrition Prediction System is a Machine Learning project that aims to predict whether an employee is likely to leave a company based on their personal and work-related information.

The project uses the IBM HR Analytics Employee Attrition & Performance dataset to explore employee attrition patterns, perform data preprocessing, train and evaluate multiple machine learning models, and build a prediction application using Streamlit.

The main goal is to help organizations identify employees who may be at risk of leaving and support better data-driven HR decisions.

## Dataset Description

The project uses the **IBM HR Analytics Employee Attrition & Performance** dataset.

- **Number of Records:** 1,470 employees
- **Number of Features:** 34 input features
- **Target Variable:** `Attrition`
- **Target Classes:** `Yes` and `No`

The dataset contains employee-related information, including:

- Personal details such as age, gender, and education.
- Job-related information such as job role, department, and job level.
- Salary and compensation details.
- Work experience and satisfaction ratings.
- Work-life balance and overtime information.

The target variable, `Attrition`, indicates whether an employee has left the company.

## Project Workflow

The project follows these main steps:

1. **Data Understanding:** Exploring the dataset, understanding its features, and analyzing the target variable.
2. **Exploratory Data Analysis (EDA):** Investigating employee attrition patterns and relationships between features.
3. **Data Preprocessing:** Preparing the data for machine learning, including encoding categorical features and splitting the data.
4. **Handling Class Imbalance:** Applying Random Oversampling and SMOTE to address the imbalance in the target variable.
5. **Model Training:** Training and comparing multiple classification models:
   - Logistic Regression
   - Support Vector Classifier (SVC)
   - K-Nearest Neighbors (KNN)
6. **Model Evaluation:** Evaluating model performance using classification metrics and confusion matrices.
7. **Model Selection:** Selecting Logistic Regression with Random Oversampling based on its recall performance.
8. **Deployment:** Building an interactive prediction interface using Streamlit.

## Model Performance

After experimenting with different models and class imbalance handling techniques, Logistic Regression with Random Oversampling was selected as the final model.

The model achieved the following results:

| Metric |  Score |
| ------ | -----: |
| Recall | 0.6809 |

### Confusion Matrix

|             | Predicted: No | Predicted: Yes |
| ----------- | ------------: | -------------: |
| Actual: No  |           194 |             53 |
| Actual: Yes |            15 |             32 |

The model achieved a recall of approximately 68.09% for the Attrition class, helping identify employees who are likely to leave the company.

## Application Features

The project includes an interactive web application built with Streamlit.

Users can:

- Enter employee personal and job-related information.
- Submit the entered data to the trained machine learning model.
- Get an attrition prediction (Yes or No).
- View the prediction result through an interactive interface.

## Installation & Usage

### 1. Clone the Repository

```bash
git clone https://github.com/a7mdnasser/-Employee-Attrition-Prediction-System.git Employee-Attrition-Prediction
cd Employee-Attrition-Prediction
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## Run with Docker

You can run the application using Docker without manually installing Python or the required dependencies.

### 1. Pull the Docker Image

```bash
docker pull ahmdnasser/employee-attrition-app:latest
```

### 2. Run the Container

```bash
docker run -d -p 8501:8501 --name employee-attrition-container ahmdnasser/employee-attrition-app:latest
```
