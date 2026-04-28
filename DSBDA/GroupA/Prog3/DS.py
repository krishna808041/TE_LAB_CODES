# =========================================================
# Descriptive Statistics - Central Tendency & Variability
# =========================================================

# ---------------------------------------------------------
# 1. Import Required Libraries
# Explanation:
# pandas -> data handling
# numpy  -> numerical operations
# ---------------------------------------------------------
import pandas as pd
import numpy as np


# ---------------------------------------------------------
# 2. Load Dataset
# Explanation:
# Load dataset (example: data.csv with columns like Age, Income, Gender)
# ---------------------------------------------------------
df = pd.read_csv("data.csv")   # replace with your dataset


# ---------------------------------------------------------
# 3. Summary Statistics Grouped by Categorical Variable
# Explanation:
# Group numeric variable (Income) by categorical variable (e.g., Gender/Age Group)
# Calculate mean, median, min, max, std deviation
# ---------------------------------------------------------

# Example: grouping by a categorical column
group_col = df.select_dtypes(include='object').columns[0]   # pick any categorical column
num_col = df.select_dtypes(include=np.number).columns[0]    # pick any numeric column

grouped_stats = df.groupby(group_col)[num_col].agg(
    ['mean', 'median', 'min', 'max', 'std']
)

print(grouped_stats)


# ---------------------------------------------------------
# 4. Create List for Each Category
# Explanation:
# Store numeric values corresponding to each category
# ---------------------------------------------------------
category_lists = df.groupby(group_col)[num_col].apply(list)

print(category_lists)


# ---------------------------------------------------------
# 5. Load Iris Dataset
# Explanation:
# Load iris dataset (iris.csv)
# ---------------------------------------------------------
iris = pd.read_csv("iris.csv")   # dataset should contain species column


# ---------------------------------------------------------
# 6. Filter by Species
# Explanation:
# Separate data for each species:
# Iris-setosa, Iris-versicolor, Iris-virginica
# ---------------------------------------------------------
setosa = iris[iris['species'] == 'Iris-setosa']
versicolor = iris[iris['species'] == 'Iris-versicolor']
virginica = iris[iris['species'] == 'Iris-virginica']


# ---------------------------------------------------------
# 7. Basic Statistical Details
# Explanation:
# Calculate mean, std deviation, percentiles using describe()
# ---------------------------------------------------------

print("Setosa Statistics:")
print(setosa.describe())

print("Versicolor Statistics:")
print(versicolor.describe())

print("Virginica Statistics:")
print(virginica.describe())


# ---------------------------------------------------------
# 8. Percentile Calculation (Optional Detailed)
# Explanation:
# Calculate specific percentiles manually
# ---------------------------------------------------------
print("Setosa Percentiles:")
print(setosa.quantile([0.25, 0.5, 0.75]))

print("Versicolor Percentiles:")
print(versicolor.quantile([0.25, 0.5, 0.75]))

print("Virginica Percentiles:")
print(virginica.quantile([0.25, 0.5, 0.75]))


# ---------------------------------------------------------
# 9. Final Check
# Explanation:
# Verify datasets
# ---------------------------------------------------------
print(df.head())
print(iris.head())

# =========================================================
# End of File
# =========================================================