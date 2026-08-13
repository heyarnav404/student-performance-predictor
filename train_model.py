import pandas as pd

df = pd.read_csv("student_data.csv")

print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())


X = df[[
    "Hours",
    "Attendance",
    "PreviousMarks",
    "Assignments",
    "SleepHours"
]]

Y = df["FinalMarks"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(Y.head())

from sklearn.model_selection import train_test_split

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.20,
    random_state=42
)

print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))

from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(X_train, Y_train)

print("Model trained successfully!")

predictions = model.predict(X_test)

print("Actual Marks:")
print(Y_test.values)

print("\nPredicted Marks:")
print(predictions)

from sklearn.metrics import mean_absolute_error, r2_score

mae = mean_absolute_error(Y_test, predictions)
r2 = r2_score(Y_test, predictions)

print("MAE:", mae)
print("R² Score:", r2)

#Comparing Models

from sklearn.ensemble import RandomForestRegressor

rf_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, Y_train)

rf_predictions = rf_model.predict(X_test)

rf_mae = mean_absolute_error(Y_test, rf_predictions)
rf_r2 = r2_score(Y_test, rf_predictions)

print("\nRandom Forest Results")
print("MAE:", rf_mae)
print("R² Score:", rf_r2)

import joblib

joblib.dump(model, "model.pkl")

print("Linear Regression model saved successfully!")