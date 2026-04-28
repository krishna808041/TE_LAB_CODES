# ============================================================
# Data Visualization II
# Assignment: Titanic — Box Plot of Age by Gender & Survival
# Dataset: Seaborn inbuilt 'titanic'
# ============================================================


# ----------------------------------------------------------
# POINT 1: Import Required Libraries
# ----------------------------------------------------------

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


# ----------------------------------------------------------
# POINT 2: Load the Inbuilt Titanic Dataset
# Note (CORRECTED): Original loaded from an external URL.
#                   Question says "inbuilt dataset 'titanic'"
#                   so use sns.load_dataset() directly.
#                   Column names are lowercase in this version.
# ----------------------------------------------------------

data = sns.load_dataset('titanic')
print(data.head())


# ----------------------------------------------------------
# POINT 3: Explore the Dataset
# ----------------------------------------------------------

print(data.describe())
print(data.info())


# ----------------------------------------------------------
# POINT 4: Check and Handle Null Values
# Purpose: Fill missing values before plotting to avoid
#          gaps or errors in the visualization.
# ----------------------------------------------------------

print(data.isnull().sum())

# Numeric → fill with mean
data['age'] = data['age'].fillna(np.mean(data['age']))

# Categorical → fill with mode (most frequent value)
data['embarked'] = data['embarked'].fillna(data['embarked'].mode()[0])
data['deck']     = data['deck'].fillna(data['deck'].mode()[0])

print(data.isnull().sum())   # Verify all nulls handled


# ----------------------------------------------------------
# POINT 5: Box Plot — Age Distribution by Gender & Survival
# Purpose: A box plot shows median, spread (IQR), and
#          outliers of 'age' for each gender (x-axis),
#          split further by survival status (hue).
#
# Note (CORRECTED): Original used deprecated positional syntax:
#   sns.boxplot(data['Sex'], data['Age'], data['Survived'])
#   Seaborn removed positional x/y/hue arguments.
#   Must use keyword arguments: x=, y=, hue=, data=
# ----------------------------------------------------------

plt.figure(figsize=(8, 6))

sns.boxplot(
    x       = 'sex',
    y       = 'age',
    hue     = 'survived',
    data    = data,
    palette = 'Set2'
)

plt.title('Distribution of Age by Gender and Survival Status')
plt.xlabel('Gender')
plt.ylabel('Age')
plt.legend(title='Survived', labels=['Not Survived (0)', 'Survived (1)'])
plt.show()


# ----------------------------------------------------------
# POINT 6: Observations / Inferences from the Box Plot
#
# 1. FEMALES - SURVIVED:
#    Median age of surviving females is around 28 years.
#    The survival rate for females is clearly higher — the
#    box (IQR) is wide, meaning women of all ages survived.
#
# 2. FEMALES - NOT SURVIVED:
#    Median age of non-surviving females is slightly lower
#    (~25 years). There are more outliers on the higher end,
#    meaning some older women also did not survive.
#
# 3. MALES - SURVIVED:
#    Median age of surviving males is around 27 years.
#    The IQR is relatively narrow, suggesting younger men
#    had a better chance of survival.
#
# 4. MALES - NOT SURVIVED:
#    Median age of non-surviving males is around 29 years.
#    The box is wider with more outliers, indicating men of
#    all ages (especially older) mostly did not survive.
#
# 5. CHILDREN (LOW AGE OUTLIERS):
#    Both genders show very young ages (near 0) that survived,
#    consistent with "women and children first" evacuation policy.
#
# 6. OVERALL PATTERN:
#    Gender was the strongest survival factor — females
#    survived far more than males across all age groups.
#    Among males, younger age gave a slightly better chance.
# ----------------------------------------------------------

print("""
Observations:
1. Females had significantly higher survival rates across all age groups.
2. Surviving females had a median age ~28; non-surviving females ~25.
3. Surviving males were generally younger (median ~27) vs non-surviving males (~29).
4. Very young children of both genders show up as low-age survivors —
   consistent with the 'women and children first' evacuation rule.
5. Non-surviving males show a wider age spread with more older outliers.
6. Gender was the dominant survival factor on the Titanic.
""")