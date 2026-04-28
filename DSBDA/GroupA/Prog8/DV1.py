# ============================================================
# Data Visualization I
# Assignment: Titanic Dataset Analysis using Seaborn
# Dataset: Seaborn inbuilt 'titanic' (891 rows)
# ============================================================


# ----------------------------------------------------------
# POINT 1: Import Required Libraries
# Purpose: Load all libraries needed for data analysis
#          and visualization.
# ----------------------------------------------------------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ----------------------------------------------------------
# POINT 2: Load the Inbuilt Titanic Dataset
# Purpose: Load the dataset directly from seaborn's built-in
#          datasets — no CSV download needed.
# Note (CORRECTED): Original code loaded from an external URL.
#                   Question specifically says "inbuilt dataset
#                   'titanic'" so use sns.load_dataset().
#                   Column names are all lowercase in this version.
# ----------------------------------------------------------

data = sns.load_dataset('titanic')
print(data.head())
print(data.shape)


# ----------------------------------------------------------
# POINT 3: Explore the Dataset
# Purpose: Understand data types, statistics, and structure.
# ----------------------------------------------------------

print(data.describe())                    # Numeric column stats
print(data.describe(include='object'))    # Categorical column stats


# ----------------------------------------------------------
# POINT 4: Check and Handle Null Values
# Purpose: Missing values can break models and skew visuals.
#          Fill them with appropriate values before plotting.
# ----------------------------------------------------------

print(data.isnull().sum())

# Fill numeric missing values with mean
data['age'] = data['age'].fillna(np.mean(data['age']))

# Fill categorical missing values with mode (most frequent value)
data['embarked'] = data['embarked'].fillna(data['embarked'].mode()[0])
data['deck']     = data['deck'].fillna(data['deck'].mode()[0])

print(data.isnull().sum())   # Verify nulls are handled


# ----------------------------------------------------------
# POINT 5: Count Plots — Categorical Columns
# Purpose: Count plots show frequency of each category.
#          Useful to see distribution of survived, class, etc.
# Note (CORRECTED): Original used sns.countplot(data['col'])
#                   which is deprecated. Use x= parameter.
# ----------------------------------------------------------

# Survival Count
sns.countplot(x='survived', data=data)
plt.title('Survival Count (0=No, 1=Yes)')
plt.show()

# Passenger Class Count
sns.countplot(x='pclass', data=data)
plt.title('Passenger Class Count')
plt.show()

# Embarked Port Count
sns.countplot(x='embarked', data=data)
plt.title('Embarked Port Count')
plt.show()

# Gender Count
sns.countplot(x='sex', data=data)
plt.title('Gender Count')
plt.show()


# ----------------------------------------------------------
# POINT 6: Box Plots — Spread and Outliers
# Purpose: Box plots show median, IQR, and outliers for
#          numeric columns like Age, Fare, SibSp, Pclass.
# ----------------------------------------------------------

sns.boxplot(x=data['age'])
plt.title('Age Distribution (Boxplot)')
plt.show()

sns.boxplot(x=data['fare'])
plt.title('Fare Distribution (Boxplot)')
plt.show()

sns.boxplot(x=data['pclass'])
plt.title('Pclass Distribution (Boxplot)')
plt.show()

sns.boxplot(x=data['sibsp'])
plt.title('SibSp Distribution (Boxplot)')
plt.show()


# ----------------------------------------------------------
# POINT 7: Cat Plots — Category vs Numeric Comparisons
# Purpose: Visualize how numeric values vary across categories.
# ----------------------------------------------------------

# Age distribution across Passenger Classes (box)
sns.catplot(x='pclass', y='age', data=data, kind='box')
plt.title('Age by Passenger Class')
plt.show()

# Fare distribution across Passenger Classes (strip)
sns.catplot(x='pclass', y='fare', data=data, kind='strip')
plt.title('Fare by Passenger Class')
plt.show()

# Fare distribution by Gender (strip)
sns.catplot(x='sex', y='fare', data=data, kind='strip')
plt.title('Fare by Gender')
plt.show()

# Age distribution by Gender (strip)
sns.catplot(x='sex', y='age', data=data, kind='strip')
plt.title('Age by Gender')
plt.show()


# ----------------------------------------------------------
# POINT 8: Pair Plot
# Purpose: Shows pairwise relationships between all numeric
#          columns in one grid — useful for pattern detection.
# ----------------------------------------------------------

sns.pairplot(data)
plt.show()


# ----------------------------------------------------------
# POINT 9: Scatter Plots
# Purpose: Show relationship between two numeric variables.
#          hue adds a third dimension using color.
# ----------------------------------------------------------

# Fare vs Pclass colored by Survival
sns.scatterplot(x='fare', y='pclass', hue='survived', data=data)
plt.title('Fare vs Pclass (colored by Survival)')
plt.show()

# Fare vs Survived
sns.scatterplot(x='survived', y='fare', data=data)
plt.title('Fare vs Survived')
plt.show()


# ----------------------------------------------------------
# POINT 10: Distribution Plots (histplot)
# Purpose: Show the frequency distribution of numeric columns.
# Note (CORRECTED): Original used sns.distplot() which is
#                   DEPRECATED since Seaborn 0.11.
#                   Use sns.histplot() instead.
# ----------------------------------------------------------

# Age distribution
sns.histplot(data['age'], kde=True)
plt.title('Age Distribution')
plt.show()

# Fare distribution
sns.histplot(data['fare'], kde=True)
plt.title('Fare Distribution')
plt.show()


# ----------------------------------------------------------
# POINT 11: Joint Plot — Bivariate Distribution
# Purpose: Shows scatter + distribution of two variables together.
# ----------------------------------------------------------

sns.jointplot(x='survived', y='fare', kind='scatter', data=data)
plt.show()


# ----------------------------------------------------------
# POINT 12: Heatmap — Correlation Matrix
# Purpose: Visualize correlation between all numeric columns.
#          Values close to 1 or -1 = strong correlation.
# Note (CORRECTED): data.corr() deprecated in newer pandas.
#                   Use numeric_only=True to avoid warning.
# ----------------------------------------------------------

tc = data.corr(numeric_only=True)
sns.heatmap(tc, cmap='YlGnBu', annot=True, fmt='.2f')
plt.title('Correlation Heatmap')
plt.show()


# ----------------------------------------------------------
# POINT 13: Histogram — Price (Fare) Distribution
# Purpose: Assignment Question 2 — Show how ticket prices
#          are distributed across all passengers using a
#          histogram (frequency plot of fare column).
# Note (CORRECTED): Original used sns.catplot(kind='bar')
#                   which is a BAR chart (wrong for this ask).
#                   A histogram is the correct plot to show
#                   how a continuous value is distributed.
# ----------------------------------------------------------

sns.histplot(data['fare'], bins=30, kde=True, color='steelblue')
plt.title('Distribution of Ticket Price (Fare) for Each Passenger')
plt.xlabel('Fare')
plt.ylabel('Number of Passengers')
plt.show()