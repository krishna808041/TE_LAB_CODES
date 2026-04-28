# ============================================================
# Data Analytics III
# Assignment: Naive Bayes Classification + Confusion Matrix
# Dataset: iris.csv
# ============================================================


# ----------------------------------------------------------
# POINT 1: Import Required Libraries
# Purpose: Load all necessary libraries for data handling,
#          model building, and evaluation.
# ----------------------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay


# ----------------------------------------------------------
# POINT 2: Load and Explore the Dataset
# Purpose: Load iris dataset and understand its structure.
# ----------------------------------------------------------

data = pd.read_csv("https://raw.githubusercontent.com/plotly/datasets/master/iris-data.csv")

print(data.head())       # First 5 rows
print(data.tail())       # Last 5 rows
print(data.shape)        # Rows x Columns
print(data.info())       # Column types and non-null counts
print(data.describe())   # Statistical summary


# ----------------------------------------------------------
# POINT 3: Check for Null Values
# Purpose: Ensure no missing data before training the model.
# ----------------------------------------------------------

print(data.isnull().sum())


# ----------------------------------------------------------
# POINT 4: Define Features (X) and Target (y)
# Purpose: Separate input features from the output label.
# Note (CORRECTED): Use data['class'] directly for y instead
#                   of dropping columns — cleaner and correct.
# ----------------------------------------------------------

X = data.drop(['class'], axis=1)    # Features: sepal/petal length & width
y = data['class']                   # Target: flower species (3 classes)

print(X.shape)
print(y.shape)


# ----------------------------------------------------------
# POINT 5: Split Dataset into Train and Test Sets
# Purpose: 80% data for training, 20% for testing.
# ----------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)


# ----------------------------------------------------------
# POINT 6: Build and Train the Naive Bayes Model
# Purpose: GaussianNB assumes features follow normal
#          distribution — suitable for continuous iris data.
# ----------------------------------------------------------

model = GaussianNB()
model.fit(X_train, y_train)


# ----------------------------------------------------------
# POINT 7: Predict and Check Model Score
# Purpose: Predict class labels for test data and get accuracy.
# ----------------------------------------------------------

y_pred = model.predict(X_test)
print("Model Score:", model.score(X_test, y_test))


# ----------------------------------------------------------
# POINT 8: Confusion Matrix
# Purpose: Visualize how many predictions were correct/wrong
#          for each class (3x3 matrix for iris).
# ----------------------------------------------------------

cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:")
print(cm)

disp = ConfusionMatrixDisplay(confusion_matrix=cm)
disp.plot()
plt.title("Confusion Matrix - Naive Bayes (Iris)")
plt.show()


# ----------------------------------------------------------
# POINT 9: Compute TP, FP, FN, TN, and All Metrics
# Purpose: For multiclass (iris has 3 classes), TP/FP/FN/TN
#          are computed using overall (micro) aggregation:
#
#  TP  = Sum of diagonal elements (correct predictions)
#  FP  = Sum of all column values minus diagonal (predicted
#          as class X but actually not X)
#  FN  = Sum of all row values minus diagonal (actually X
#          but predicted as something else)
#  TN  = Total - TP - FP - FN
#
# Note (CORRECTED): Original code assumed 2x2 (binary) matrix
#                   which is WRONG for iris (3 classes).
#                   This version correctly handles multiclass.
# ----------------------------------------------------------

total = np.sum(cm)

TP = np.sum(np.diag(cm))                          # Correct predictions
FP = np.sum(cm, axis=0) - np.diag(cm)             # Per class FP (column sum - diagonal)
FN = np.sum(cm, axis=1) - np.diag(cm)             # Per class FN (row sum - diagonal)

FP_total = np.sum(FP)
FN_total = np.sum(FN)
TN = total - TP - FP_total - FN_total

print("TP:", TP)
print("FP Total:", FP_total)
print("FN Total:", FN_total)
print("TN:", TN)


# ----------------------------------------------------------
# POINT 10: Accuracy, Error Rate, Precision, Recall
# Purpose: Final evaluation metrics for the model.
#
#  Accuracy   = (TP + TN) / (TP + TN + FP + FN)
#  Error Rate = 1 - Accuracy
#  Precision  = TP / (TP + FP)
#  Recall     = TP / (TP + FN)
# ----------------------------------------------------------

accuracy   = (TP + TN) / (TP + TN + FP_total + FN_total)
error_rate = 1 - accuracy
precision  = TP / (TP + FP_total)
recall     = TP / (TP + FN_total)

print("Accuracy   :", round(accuracy, 4))
print("Error Rate :", round(error_rate, 4))
print("Precision  :", round(precision, 4))
print("Recall     :", round(recall, 4))

# Cross-verify accuracy using sklearn
print("Sklearn Accuracy:", round(accuracy_score(y_test, y_pred), 4))