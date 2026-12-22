"""
naive_feature_selection_demo.py

A simple, beginner-friendly example demonstrating how to identify and remove
unhelpful features (quasi-constant and redundant features) using pandas and 
Scikit-Learn.
"""

import numpy as np
import pandas as pd
from sklearn.feature_selection import VarianceThreshold

# =====================================================================
# STEP 1: Create a Toy Dataset (Predicting Exam Success)
# =====================================================================
# We want to predict if a student PASSES an exam based on 4 features:
#
# 1. hours_studied   --> Useful! Directly impacts passing.
# 2. has_pencil      --> Quasi-constant! 99% of students have a pencil (0 variance).
# 3. minutes_studied --> Redundant! Exactly hours_studied * 60 (100% correlated).
# 4. breakfast_eaten --> Binary feature (1 = ate breakfast, 0 = skipped).

data = {
    "hours_studied": [1, 2, 5, 6, 8, 9, 10, 12, 14, 15],
    "has_pencil": [1, 1, 1, 1, 1, 1, 1, 1, 1, 0],  # 9 out of 10 students have a pencil!
    "minutes_studied": [60, 120, 300, 360, 480, 540, 600, 720, 840, 900],  # Redundant!
    "breakfast_eaten": [0, 1, 0, 1, 1, 0, 1, 0, 1, 1],
    "passed_exam": [0, 0, 0, 0, 1, 1, 1, 1, 1, 1],  # Our target variable (Y)
}

df = pd.DataFrame(data)

# Separate predictors (X) from the target (y)
X = df[["hours_studied", "has_pencil", "minutes_studied", "breakfast_eaten"]]
y = df["passed_exam"]

print("--- Original Features (X) ---")
print(X)
print("\n" + "=" * 50 + "\n")


# =====================================================================
# STEP 2: Filter Method 1 - Removing Quasi-Constant Features
# =====================================================================
# Features that rarely change (like 'has_pencil') don't help the model learn.
# We use VarianceThreshold to drop features where > 85% of values are identical.
#
# Formula for binary threshold: p * (1 - p)
# If 85% of values are identical (p = 0.85), variance cutoff = 0.85 * 0.15 = 0.1275

variance_selector = VarianceThreshold(threshold=0.1275)
X_variance_filtered = variance_selector.fit_transform(X)

# Retrieve feature names that survived the filter
surviving_features_step1 = X.columns[variance_selector.get_support()]
dropped_step1 = X.columns[~variance_selector.get_support()]

print("--- STEP 1: Quasi-Constant Feature Removal ---")
print(f"Dropped Feature(s): {list(dropped_step1)}")
print(f"Remaining Feature(s): {list(surviving_features_step1)}")

# Rebuild DataFrame with remaining features
X_step1_df = pd.DataFrame(X_variance_filtered, columns=surviving_features_step1)
print("\n" + "=" * 50 + "\n")


# =====================================================================
# STEP 3: Filter Method 2 - Removing Redundant (Correlated) Features
# =====================================================================
# Features that are heavily correlated with each other (like 'hours_studied'
# and 'minutes_studied') carry duplicate information. We only need one!

# Calculate correlation matrix
corr_matrix = X_step1_df.corr().abs()

print("--- Correlation Matrix ---")
print(corr_matrix)
print("\n")

# Find feature pairs with correlation > 0.85
threshold = 0.85
features_to_drop = set()

for i in range(len(corr_matrix.columns)):
    for j in range(i):
        # If correlation between two features exceeds threshold, pick one to drop
        if corr_matrix.iloc[i, j] > threshold:
            col_name = corr_matrix.columns[i]
            features_to_drop.add(col_name)

# Drop redundant features
X_final = X_step1_df.drop(columns=features_to_drop)

print("--- STEP 2: Redundant (Collinear) Feature Removal ---")
print(f"Dropped Duplicate Feature(s): {list(features_to_drop)}")
print("\n" + "=" * 50 + "\n")


# =====================================================================
# STEP 4: Final Output
# =====================================================================
print("--- FINAL SELECTED FEATURES FOR MODEL TRAINING ---")
print(X_final)
print("\nSummary of Decisions:")
print("1. 'has_pencil' was DROPPED because almost everyone had a pencil (quasi-constant).")
print("2. 'minutes_studied' was DROPPED because it was a 100% copy of 'hours_studied' (redundant).")
print("3. 'hours_studied' and 'breakfast_eaten' were KEPT for training!")