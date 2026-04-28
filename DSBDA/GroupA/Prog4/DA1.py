# =========================================================
# Data Analytics I - Linear Regression (Boston Housing)
# =========================================================

# ---------------------------------------------------------
# 1. Import Required Libraries
# Explanation:
# pandas -> data handling
# numpy  -> numerical operations
# matplotlib -> visualization
# sklearn -> machine learning (Linear Regression)
# ---------------------------------------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------------------------
# 2. Load Dataset
# Explanation:
# Dataset: Boston Housing Dataset
# Source: https://www.kaggle.com/c/boston-housing
# Load dataset into pandas DataFrame
# ---------------------------------------------------------
df = pd.read_csv("boston.csv")   # replace with your dataset file


# ---------------------------------------------------------
# 3. Basic Data Understanding
# Explanation:
# Inspect structure, columns, and statistics
# ---------------------------------------------------------
print(df.head())
print(df.shape)
print(df.info())
print(df.describe())


# ---------------------------------------------------------
# 4. Check Missing Values
# Explanation:
# Identify missing values and handle if present
# ---------------------------------------------------------
print(df.isnull().sum())

# Optional: fill missing values
df.fillna(df.mean(numeric_only=True), inplace=True)


# ---------------------------------------------------------
# 5. Feature and Target Split
# Explanation:
# X -> independent variables (features)
# y -> dependent variable (target: house price)
# ---------------------------------------------------------
X = df.drop("MEDV", axis=1)   # MEDV = price column
y = df["MEDV"]


# ---------------------------------------------------------
# 6. Train-Test Split
# Explanation:
# Split dataset into training and testing sets
# ---------------------------------------------------------
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# ---------------------------------------------------------
# 7. Feature Scaling
# Explanation:
# Scale features for better model performance
# ---------------------------------------------------------
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)


# ---------------------------------------------------------
# 8. Model Training (Linear Regression)
# Explanation:
# Train Linear Regression model using training data
# ---------------------------------------------------------
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)


# ---------------------------------------------------------
# 9. Predictions
# Explanation:
# Predict house prices using test data
# ---------------------------------------------------------
y_pred = model.predict(X_test)


# ---------------------------------------------------------
# 10. Model Evaluation
# Explanation:
# Evaluate model using MAE, MSE, RMSE, R2 Score
# ---------------------------------------------------------
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)


# ---------------------------------------------------------
# 11. Visualization
# Explanation:
# Compare actual vs predicted values
# ---------------------------------------------------------
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs Predicted Prices")
plt.show()


# ---------------------------------------------------------
# 12. Final Check
# Explanation:
# Display model coefficients
# ---------------------------------------------------------
print(model.coef_)
print(model.intercept_)

# =========================================================
# End of File
# =========================================================