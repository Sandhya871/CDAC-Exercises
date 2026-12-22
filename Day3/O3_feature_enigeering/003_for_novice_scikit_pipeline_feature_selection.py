'''
Here is a clean, production-ready implementation showing how to combine ColumnTransformer, 
VarianceThreshold, and statistical feature selection (SelectKBest) inside a 
unified Scikit-Learn Pipeline.

Key Architectural Pattern

1. ColumnTransformer (Data Preparation): Handles scaling for numeric columns and encoding for categorical columns separately.
2. VarianceThreshold (Filter 1): Automatically drops zero-variance and quasi-constant features across the entire transformed dataset.
3. SelectKBest (Filter 2): Performs statistical feature selection (e.g., using Mutual Information or ANOVA F-test) to select the K most informative features.
4. Final Estimator: A classifier or regressor (e.g., LogisticRegression).

'''

# Python Implementation (pipeline_feature_selection.py

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.feature_selection import VarianceThreshold, SelectKBest, mutual_info_classif
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# =====================================================================
# 1. Create a Synthetic Dataset
# =====================================================================
np.random.seed(42)
n_samples = 200

data = {
    # Numerical Features
    "age": np.random.randint(18, 70, size=n_samples),
    "income": np.random.exponential(scale=50000, size=n_samples),
    "constant_num": np.ones(n_samples),  # Zero variance (Will be dropped!)
    
    # Categorical Features
    "city": np.random.choice(["Bengaluru", "Chennai", "Mumbai"], size=n_samples),
    "quasi_const_cat": np.random.choice(["TypeA", "TypeB"], size=n_samples, p=[0.99, 0.01]), # Quasi-constant
    
    # Target Variable
    "purchased": np.random.choice([0, 1], size=n_samples)
}

df = pd.DataFrame(data)

X = df.drop(columns=["purchased"])
y = df["purchased"]

# Split data to prevent data leakage
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define feature groups
num_features = ["age", "income", "constant_num"]
cat_features = ["city", "quasi_const_cat"]


# =====================================================================
# 2. Build ColumnTransformer (Preprocessing Layer)
# =====================================================================
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), num_features),
        ("cat", OneHotEncoder(drop="first", sparse_output=False, handle_unknown="error"), cat_features)
    ],
    verbose_feature_names_out=False
)


# =====================================================================
# 3. Construct End-to-End Pipeline
# =====================================================================
# Pipeline steps run sequentially:
# Preprocess -> Filter Low Variance -> Select Top K Features -> Train Model

pipeline = Pipeline([
    # Step 1: Scale numerics & One-Hot Encode categoricals
    ("preprocessing", preprocessor),
    
    # Step 2: Remove zero & quasi-constant features (threshold = 0.01)
    ("variance_filter", VarianceThreshold(threshold=0.01)),
    
    # Step 3: Select top K features based on Mutual Information score
    ("feature_selection", SelectKBest(score_func=mutual_info_classif, k=3)),
    
    # Step 4: Final Estimator
    ("classifier", LogisticRegression())
])


# =====================================================================
# 4. Train Pipeline & Inspect Selected Features
# =====================================================================
# Fit pipeline strictly on training data
pipeline.fit(X_train, y_train)

# Retrieve transformed feature names step-by-step
raw_feature_names = pipeline.named_steps["preprocessing"].get_feature_names_out()

# Mask for VarianceThreshold
variance_mask = pipeline.named_steps["variance_filter"].get_support()
features_after_variance = raw_feature_names[variance_mask]

# Mask for SelectKBest
kbest_mask = pipeline.named_steps["feature_selection"].get_support()
final_selected_features = features_after_variance[kbest_mask]

print("--- PIPELINE FEATURE SELECTION SUMMARY ---")
print(f"1. Raw Features Transformed ({len(raw_feature_names)}): {list(raw_feature_names)}")
print(f"2. Features after Variance Thresholding ({len(features_after_variance)}): {list(features_after_variance)}")
print(f"3. Final Selected Top {len(final_selected_features)} Features: {list(final_selected_features)}")

# Evaluate on test set
test_accuracy = pipeline.score(X_test, y_test)
print(f"\nTest Set Accuracy: {test_accuracy:.2f}")


'''
Why This Design Prevents Data Leakage
Strict Train/Test Isolation: When you call pipeline.fit(X_train, y_train), 
parameters for StandardScaler, OneHotEncoder, VarianceThreshold, and SelectKBest are learned exclusively from X_train.

Clean Inference: Calling pipeline.predict(X_test) runs X_test through the exact 
same scaling, encoding, and feature filtering steps without re-calculating statistics on the test set.

'''