# =========================================================
# Data Wrangling I - Complete Python File
# =========================================================

# ---------------------------------------------------------
# 1. Import Required Libraries
# Explanation:
# pandas -> data manipulation
# numpy  -> numerical operations
# ---------------------------------------------------------
import pandas as pd
import numpy as np


# ---------------------------------------------------------
# 2. Load Dataset (Open Source Data)
# Explanation:
# Dataset example: Titanic Dataset
# Source: https://www.kaggle.com/datasets/yasserh/titanic-dataset
# Load dataset into pandas DataFrame
# ---------------------------------------------------------
df = pd.read_csv("data.csv")   # replace with your dataset file


# ---------------------------------------------------------
# 3. Basic Data Understanding
# Explanation:
# Inspect structure, size, columns, and summary statistics
# ---------------------------------------------------------
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())


# ---------------------------------------------------------
# 4. Check Missing Values & Data Preprocessing
# Explanation:
# isnull() -> detect missing values
# describe() -> statistical summary
# ---------------------------------------------------------
print(df.isnull().sum())
print(df.describe())


# ---------------------------------------------------------
# 5. Data Types & Formatting
# Explanation:
# Check data types and convert if necessary
# ---------------------------------------------------------
print(df.dtypes)

# Example conversions (uncomment if needed)
# df['Age'] = df['Age'].astype(float)
# df['Salary'] = df['Salary'].astype(int)


# ---------------------------------------------------------
# 6. Data Normalization (Scaling)
# Explanation:
# Normalize numeric data to range (0 to 1)
# ---------------------------------------------------------
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

numeric_cols = df.select_dtypes(include=np.number).columns
df[numeric_cols] = scaler.fit_transform(df[numeric_cols])


# ---------------------------------------------------------
# 7. Convert Categorical → Numerical
# Explanation:
# Convert categorical variables into numeric using encoding
# ---------------------------------------------------------
df = pd.get_dummies(df, drop_first=True)


# ---------------------------------------------------------
# 8. Final Data Check
# Explanation:
# Verify cleaned dataset
# ---------------------------------------------------------
print(df.head())
print(df.info())

# =========================================================
# End of File
# =========================================================