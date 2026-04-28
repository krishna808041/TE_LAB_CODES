# =========================================================
# Data Wrangling II - Complete Python File
# =========================================================

# ---------------------------------------------------------
# 1. Import Required Libraries
# Explanation:
# pandas -> data handling
# numpy  -> numerical operations
# matplotlib & seaborn -> visualization
# ---------------------------------------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ---------------------------------------------------------
# 2. Create Academic Performance Dataset
# Explanation:
# Creating a sample dataset of student performance
# ---------------------------------------------------------
data = {
    "Name": ["A", "B", "C", "D", "E", "F", "G", "H"],
    "Maths": [85, 90, np.nan, 40, 95, 100, 30, 85],
    "Science": [78, 88, 84, np.nan, 92, 110, 35, 80],
    "English": [90, 85, 88, 45, np.nan, 95, 40, 85],
    "Attendance": [95, 88, 92, 70, 98, 105, 60, np.nan]
}

df = pd.DataFrame(data)


# ---------------------------------------------------------
# 3. Scan for Missing Values & Inconsistencies
# Explanation:
# - isnull() detects missing values
# - Fill missing values using mean
# - Fix inconsistencies (e.g., marks > 100)
# ---------------------------------------------------------
print(df.isnull().sum())

# Fill missing numeric values with mean
df.fillna(df.mean(numeric_only=True), inplace=True)

# Fix inconsistencies (marks should not exceed 100)
for col in ["Maths", "Science", "English", "Attendance"]:
    df[col] = np.where(df[col] > 100, 100, df[col])


# ---------------------------------------------------------
# 4. Detect Outliers in Numeric Variables
# Explanation:
# Use boxplot and IQR method to detect outliers
# ---------------------------------------------------------
numeric_cols = df.select_dtypes(include=np.number).columns

# Boxplot visualization
for col in numeric_cols:
    sns.boxplot(x=df[col])
    plt.title(f"Boxplot for {col}")
    plt.show()

# IQR Method
Q1 = df[numeric_cols].quantile(0.25)
Q3 = df[numeric_cols].quantile(0.75)
IQR = Q3 - Q1

outliers = ((df[numeric_cols] < (Q1 - 1.5 * IQR)) | 
            (df[numeric_cols] > (Q3 + 1.5 * IQR)))


# ---------------------------------------------------------
# 5. Handle Outliers
# Explanation:
# Replace outliers using capping technique
# ---------------------------------------------------------
for col in numeric_cols:
    lower = Q1[col] - 1.5 * IQR[col]
    upper = Q3[col] + 1.5 * IQR[col]
    df[col] = np.where(df[col] < lower, lower, df[col])
    df[col] = np.where(df[col] > upper, upper, df[col])


# ---------------------------------------------------------
# 6. Data Transformation
# Explanation:
# Apply log transformation to reduce skewness
# Reason:
# Helps in making data more normally distributed
# ---------------------------------------------------------
df["Maths_log"] = np.log1p(df["Maths"])


# ---------------------------------------------------------
# 7. Visualization Before & After Transformation
# Explanation:
# Compare distributions
# ---------------------------------------------------------
plt.hist(df["Maths"], bins=10)
plt.title("Original Maths Distribution")
plt.show()

plt.hist(df["Maths_log"], bins=10)
plt.title("Log Transformed Maths Distribution")
plt.show()


# ---------------------------------------------------------
# 8. Final Data Check
# Explanation:
# Verify cleaned and transformed dataset
# ---------------------------------------------------------
print(df.head())
print(df.info())

# =========================================================
# End of File
# =========================================================