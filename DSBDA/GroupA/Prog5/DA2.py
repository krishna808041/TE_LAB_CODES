# =========================================================
# Data Analytics II - Logistic Regression (Classification)
# =========================================================

# ---------------------------------------------------------
# 1. Import Required Libraries
# Explanation:
# pandas -> data handling
# numpy  -> numerical operations
# matplotlib -> visualization
# sklearn -> machine learning (Logistic Regression)
# ---------------------------------------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------------------------
# 2. Load Dataset
# Explanation:
# Dataset: Social_Network_Ads.csv
# Contains user data to predict purchase (0 or 1)
# ---------------------------------------------------------
df = pd.read_csv("Social_Network_Ads.csv")


# ---------------------------------------------------------
# 3. Basic Data Understanding
# Explanation:
# Inspect structure and dataset details
# ---------------------------------------------------------
print(df.head())
print(df.info())
print(df.describe())


# ---------------------------------------------------------
# 4. Feature and Target Selection
# Explanation:
# X -> independent variables (Age, EstimatedSalary)
# y -> dependent variable (Purchased)
# ---------------------------------------------------------
X = df.iloc[:, :-1].values
y = df.iloc[:, -1].values


# ---------------------------------------------------------
# 5. Train-Test Split
# Explanation:
# Split dataset into training and testing sets
# ---------------------------------------------------------
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)


# ---------------------------------------------------------
# 6. Feature Scaling
# Explanation:
# Scale features for better performance
# ---------------------------------------------------------
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)


# ---------------------------------------------------------
# 7. Logistic Regression Model Training
# Explanation:
# Train classification model
# ---------------------------------------------------------
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train, y_train)


# ---------------------------------------------------------
# 8. Predictions
# Explanation:
# Predict class labels for test data
# ---------------------------------------------------------
y_pred = model.predict(X_test)


# ---------------------------------------------------------
# 9. Confusion Matrix
# Explanation:
# Compute TP, TN, FP, FN
# ---------------------------------------------------------
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)

TN = cm[0][0]
FP = cm[0][1]
FN = cm[1][0]
TP = cm[1][1]


# ---------------------------------------------------------
# 10. Performance Metrics
# Explanation:
# Calculate Accuracy, Error Rate, Precision, Recall
# ---------------------------------------------------------
accuracy = (TP + TN) / (TP + TN + FP + FN)
error_rate = (FP + FN) / (TP + TN + FP + FN)
precision = TP / (TP + FP)
recall = TP / (TP + FN)


# ---------------------------------------------------------
# 11. Display Results
# Explanation:
# Print confusion matrix and evaluation metrics
# ---------------------------------------------------------
print("Confusion Matrix:\n", cm)
print("TP:", TP)
print("TN:", TN)
print("FP:", FP)
print("FN:", FN)

print("Accuracy:", accuracy)
print("Error Rate:", error_rate)
print("Precision:", precision)
print("Recall:", recall)


# ---------------------------------------------------------
# 12. Visualization (Optional)
# Explanation:
# Scatter plot of Age vs Salary
# ---------------------------------------------------------
plt.scatter(X[:, 0], X[:, 1], c=y)
plt.xlabel("Age")
plt.ylabel("Estimated Salary")
plt.title("User Data Distribution")
plt.show()


# =========================================================
# End of File
# =========================================================