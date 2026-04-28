# ============================================================
# Data Visualization III
# Assignment: Iris Dataset — Feature Analysis, Histograms,
#             Boxplots, Distribution Comparison & Outliers
# Dataset: Iris (loaded via seaborn inbuilt or URL)
# ============================================================


# ----------------------------------------------------------
# POINT 1: Import Required Libraries
# ----------------------------------------------------------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ----------------------------------------------------------
# POINT 2: Load the Iris Dataset
# Purpose: Load iris using seaborn's inbuilt loader —
#          cleaner than a raw URL and always available.
# Note (CORRECTED): Original loaded from a GitHub raw URL
#                   which can break if the link goes down.
#                   sns.load_dataset('iris') is the standard
#                   approach for inbuilt datasets.
# ----------------------------------------------------------

data = sns.load_dataset('iris')
print(data.head())
print(data.shape)


# ----------------------------------------------------------
# POINT 3: Explore the Dataset
# ----------------------------------------------------------

print(data.describe())                  # Numeric stats
print(data.describe(include='object'))  # Categorical stats
print(data.isnull().sum())              # Check for nulls


# ----------------------------------------------------------
# POINT 4: Feature Types
# Purpose: List all features and classify them as numeric
#          (measurable quantities) or nominal (categories).
#
# FEATURES:
#   1. sepal_length → float64 → NUMERIC (continuous)
#   2. sepal_width  → float64 → NUMERIC (continuous)
#   3. petal_length → float64 → NUMERIC (continuous)
#   4. petal_width  → float64 → NUMERIC (continuous)
#   5. species      → object  → NOMINAL (categorical: setosa,
#                               versicolor, virginica)
# ----------------------------------------------------------

print("\nFeatures and their types:")
print("1. sepal_length :", data['sepal_length'].dtype, "→ Numeric (continuous)")
print("2. sepal_width  :", data['sepal_width'].dtype,  "→ Numeric (continuous)")
print("3. petal_length :", data['petal_length'].dtype, "→ Numeric (continuous)")
print("4. petal_width  :", data['petal_width'].dtype,  "→ Numeric (continuous)")
print("5. species      :", data['species'].dtype,      "→ Nominal (categorical)")


# ----------------------------------------------------------
# POINT 5: Histograms for Each Numeric Feature
# Purpose: Histograms show the frequency distribution of
#          each feature — how values are spread across ranges.
#          kde=True adds a smooth density curve on top.
# Note (CORRECTED): Original plotted each in a separate cell
#                   with no titles. Added titles + all 4 in
#                   one organised subplot grid for clarity.
# ----------------------------------------------------------

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle('Histograms of Iris Features', fontsize=16)

sns.histplot(x=data['sepal_length'], kde=True, ax=axes[0, 0], color='steelblue')
axes[0, 0].set_title('Sepal Length')

sns.histplot(x=data['sepal_width'], kde=True, ax=axes[0, 1], color='coral')
axes[0, 1].set_title('Sepal Width')

sns.histplot(x=data['petal_length'], kde=True, ax=axes[1, 0], color='green')
axes[1, 0].set_title('Petal Length')

sns.histplot(x=data['petal_width'], kde=True, ax=axes[1, 1], color='purple')
axes[1, 1].set_title('Petal Width')

plt.tight_layout()
plt.show()


# ----------------------------------------------------------
# POINT 6: Box Plots for Each Numeric Feature (Overall)
# Purpose: Box plots show the median, IQR (25th–75th
#          percentile), and outliers for each feature.
#          Points beyond 1.5×IQR are marked as outliers.
# Note (CORRECTED): Original used deprecated positional syntax
#                   sns.boxplot(data['col']). Must use x= or
#                   y= keyword to avoid FutureWarning/error.
# ----------------------------------------------------------

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle('Box Plots of Iris Features (Overall)', fontsize=16)

sns.boxplot(y=data['sepal_length'], ax=axes[0, 0], color='steelblue')
axes[0, 0].set_title('Sepal Length')

sns.boxplot(y=data['sepal_width'], ax=axes[0, 1], color='coral')
axes[0, 1].set_title('Sepal Width')

sns.boxplot(y=data['petal_length'], ax=axes[1, 0], color='green')
axes[1, 0].set_title('Petal Length')

sns.boxplot(y=data['petal_width'], ax=axes[1, 1], color='purple')
axes[1, 1].set_title('Petal Width')

plt.tight_layout()
plt.show()


# ----------------------------------------------------------
# POINT 7: Box Plots by Species (Feature vs Class)
# Purpose: Compare how each feature is distributed across
#          the 3 iris species — reveals which features best
#          separate the species (useful for classification).
# Note (CORRECTED): Original only did sepal_length and
#                   petal_length by species — missing
#                   sepal_width and petal_width.
#                   Also x and y were swapped: x should be
#                   the categorical (species), y the numeric.
# ----------------------------------------------------------

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle('Box Plots of Features by Species', fontsize=16)

sns.boxplot(x='species', y='sepal_length', data=data, ax=axes[0, 0], palette='Set2')
axes[0, 0].set_title('Sepal Length by Species')

sns.boxplot(x='species', y='sepal_width', data=data, ax=axes[0, 1], palette='Set2')
axes[0, 1].set_title('Sepal Width by Species')

sns.boxplot(x='species', y='petal_length', data=data, ax=axes[1, 0], palette='Set2')
axes[1, 0].set_title('Petal Length by Species')

sns.boxplot(x='species', y='petal_width', data=data, ax=axes[1, 1], palette='Set2')
axes[1, 1].set_title('Petal Width by Species')

plt.tight_layout()
plt.show()


# ----------------------------------------------------------
# POINT 8: Pair Plot — Compare All Distributions Together
# Purpose: Visualise all feature pair relationships in one
#          grid. Diagonal = distribution per species,
#          Off-diagonal = scatter between two features.
#          Best tool to see overall separation of classes.
# ----------------------------------------------------------

sns.pairplot(data, hue='species', palette='Set2')
plt.suptitle('Pair Plot of All Iris Features by Species', y=1.02)
plt.show()


# ----------------------------------------------------------
# POINT 9: Observations — Distributions and Outliers
#
# SEPAL LENGTH:
#   - Range: ~4.3 to 7.9 cm. Roughly bell-shaped (normal).
#   - Virginica > Versicolor > Setosa in sepal length.
#   - No significant outliers overall.
#
# SEPAL WIDTH:
#   - Range: ~2.0 to 4.4 cm. Most values cluster around 3 cm.
#   - Setosa has the widest sepals with a few HIGH outliers.
#   - Several outliers visible above the whisker for setosa.
#
# PETAL LENGTH:
#   - Range: ~1.0 to 6.9 cm. Bimodal distribution overall
#     (two peaks — one for setosa, one for versicolor+virginica).
#   - Setosa petals are very short (1–2 cm), clearly separated.
#   - Virginica > Versicolor. Slight overlap between the two.
#   - No major outliers.
#
# PETAL WIDTH:
#   - Range: ~0.1 to 2.5 cm. Also bimodal.
#   - Setosa tightly clustered near 0.1–0.6 cm.
#   - Versicolor and Virginica well separated from setosa.
#   - A few low outliers visible in versicolor.
#
# OUTLIERS SUMMARY:
#   - Sepal Width: Setosa has outliers on the high side.
#   - Petal Width: Versicolor has a couple of low outliers.
#   - Petal Length and Sepal Length: Mostly clean, no major outliers.
#
# KEY INFERENCE:
#   - Petal Length and Petal Width are the best features to
#     distinguish iris species — setosa is perfectly separated,
#     versicolor and virginica have slight overlap.
#   - Sepal Width is the weakest discriminating feature since
#     distributions overlap heavily across species.
# ----------------------------------------------------------

print("""
Observations:
1. Sepal Length: Bell-shaped, virginica > versicolor > setosa. No major outliers.
2. Sepal Width: Clustered near 3 cm. Setosa has high-end outliers.
3. Petal Length: Bimodal (setosa clearly separate). Best separating feature.
4. Petal Width: Also bimodal. Setosa tightly clustered near 0. Versicolor has low outliers.
5. Petal Length and Petal Width separate the 3 species most effectively.
6. Sepal Width has the most outliers and least discriminating power.
""")