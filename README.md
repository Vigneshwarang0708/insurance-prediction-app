# Insurance Prediction App

A Machine Learning project that predicts medical insurance charges based on personal information such as age, gender, BMI, number of children, smoking habits, and residential region.

The project uses **Linear Regression** to predict insurance charges and **Streamlit** to provide a simple, interactive web application.

## Project Overview

The main objective of this project is to build a machine learning model that estimates medical insurance costs based on user-provided information.

Users can enter their details through the Streamlit interface and receive an estimated insurance charge.

## Live Demo

https://insurance-prediction-app-yhb3dvargpcm7y5aqxyruh.streamlit.app/

## Technologies Used

- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical computations
- **Matplotlib & Seaborn** – Data visualization
- **Scikit-learn** – Machine Learning model development
- **Linear Regression** – Prediction algorithm
- **Joblib** – Saving and loading the trained model
- **Streamlit** – Web application development

## Features

- Interactive and user-friendly interface
- Predicts medical insurance charges
- Takes user details as input
- Uses a trained Linear Regression model
- Supports currency display in INR and USD

## Input Features

The model uses the following features:

- Age
- Gender
- BMI (Body Mass Index)
- Number of Children
- Smoking Status
- Residential Region

## Project Structure

```text
Insurance_Prediction/
│
├── app.py
├── insurance_model.pkl
├── Insurance_Prediction.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/Vigneshwarang0708/insurance-prediction-app.git
```

**2. Navigate to the project folder**

```bash
cd insurance-prediction-app
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## Machine Learning Workflow

1. Dataset loading
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Handling categorical variables using One-Hot Encoding
5. Splitting data into training and testing sets
6. Training the Linear Regression model
7. Saving the trained model using Joblib
8. Building the Streamlit application
9. Predicting insurance charges using user inputs

## Future Improvements

- Experiment with other Machine Learning algorithms.
- Improve prediction accuracy through model tuning.
- Add more data visualizations.
- Deploy the application online.

## Author

**Vigneshwaran G**

GitHub: [Vigneshwarang0708](https://github.com/Vigneshwarang0708)

---

*This project was developed as part of my learning journey in Machine Learning and application development.*
