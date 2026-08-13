# 🎓 Student Performance Predictor

A machine learning web application that predicts a student's final marks based on their academic and personal study-related information.

## 🚀 Project Overview

The **Student Performance Predictor** uses Machine Learning to estimate a student's final marks using:

* Study Hours
* Attendance
* Previous Marks
* Assignments Completed
* Sleep Hours

The trained model is integrated into a **Streamlit web application**, allowing users to enter their details and receive an instant prediction.

## 🤖 Machine Learning Model

Two models were tested:

* Linear Regression
* Random Forest Regression

After comparing their performance, **Linear Regression** was selected as the final model because it achieved better results on the test data.

### Model Performance

| Metric   | Linear Regression |
| -------- | ----------------: |
| MAE      |              2.54 |
| R² Score |              0.93 |

The model was trained using **160 samples** and evaluated using **40 test samples**.

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Joblib
* Streamlit

## 📂 Project Structure

```text
student-performance-predictor/
│
├── app.py
├── generate_data.py
├── train_model.py
├── model.pkl
├── student_data.csv
├── requirements.txt
└── README.md
```

## ▶️ How to Run

### 1. Install the required libraries

```bash
pip install -r requirements.txt
```

### 2. Run the Streamlit application

```bash
python -m streamlit run app.py
```

### 3. Open the application

Streamlit will open the application in your browser.

Enter the student's details and click:

**🎯 Predict Final Marks**

## 💡 Example

The user enters:

* Study Hours: 5
* Attendance: 75%
* Previous Marks: 70
* Assignments: 5
* Sleep Hours: 7

The model then predicts the student's expected final marks.

## 🎯 Purpose

This project was created to demonstrate a complete beginner-friendly Machine Learning workflow:

1. Generate and prepare data
2. Explore the dataset
3. Separate features and target
4. Split data into training and testing sets
5. Train Machine Learning models
6. Compare model performance
7. Save the best model
8. Build a web application
9. Make predictions using user input

## ⚠️ Disclaimer

The predictions are estimates produced by a Machine Learning model and should not be considered actual academic results.

## 👨‍💻 Author

**Arnav Chaudhary**

