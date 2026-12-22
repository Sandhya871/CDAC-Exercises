## 🎯😁😂🗣️ Learning Objectives

By the end of this submodule, students will be able to:

* **Choose and apply feature scaling techniques:** Select appropriate scaling methods (`StandardScaler`, `MinMaxScaler`, `RobustScaler`) based on underlying feature distribution shapes and the presence of outliers.
* **Transform skewed numerical features:** Normalize skewed distributions using logarithmic (`np.log1p`) and power transformations (Box-Cox, Yeo-Johnson).
* **Encode categorical features properly:** Apply `OneHotEncoder` and `OrdinalEncoder` correctly while preventing data leakage and handling unseen categories during testing.
* **Identify and remove redundant features:** Filter out uninformative features using variance thresholds, correlation cutoff thresholds, and statistical feature selection methods (`SelectKBest`, Mutual Information).
* **Construct end-to-end Scikit-Learn pipelines:** Build production-ready, leakage-free feature engineering workflows using `Pipeline` and `ColumnTransformer`.



## 🗓️ Detailed Lesson Agenda




* **Feature Scaling Mechanics:**
  * **StandardScaler:** $z = \frac{x - \mu}{\sigma}$ (Zero mean, unit variance — ideal for Gaussian distributions).
  * **MinMaxScaler:** $x' = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$ (Bound values to $[0, 1]$ — sensitive to outliers).
  * **RobustScaler:** $x' = \frac{x - \text{Q2}}{\text{IQR}}$ (Uses median and IQR — robust against outliers).
* **Non-Linear Transformations:**
  * **Logarithmic transform:** (`np.log1p`) to fix right-skewed distributions.
  * **Power Transformations:** (`PowerTransformer`: Box-Cox and Yeo-Johnson).


* **Nominal vs. Ordinal Categorical Variables:**
  * **OneHotEncoder:** Creating binary dummy variables for unordered categories (`sparse_output=False`, `drop='first'`).
  * **OrdinalEncoder:** Assigning explicit integer ranks for ordered categories (e.g., Low $\rightarrow$ Medium $\rightarrow$ High).
* **Production Best Practices:**
  * **Preventing Data Leakage:** Fitting encoders strictly on training data (`fit_transform` on Train, `transform` on Test).
  * **Handling Unseen Categories:** Safely handling new values in production using `handle_unknown='ignore'`.


* **Filter Methods:**
  * **VarianceThreshold:** Removing zero-variance (constant) and low-variance features.
  * **Correlation Filtering:** Dropping highly collinear predictor features ($|r| > 0.85$) to prevent multicollinearity.
  * **Statistical Tests:** `SelectKBest` using ANOVA F-score (`f_classif`) and Mutual Information (`mutual_info_classif`).

---


