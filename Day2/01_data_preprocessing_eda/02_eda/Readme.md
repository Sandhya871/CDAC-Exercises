# 📊 Exploratory Data Analysis (EDA)

Welcome! **Exploratory Data Analysis (EDA)** is the process of inspecting and analyzing datasets using **summary statistics** and **visualization techniques** before applying Machine Learning models or drawing business conclusions.

Think of EDA as playing detective: you are looking for patterns, catching data entry errors, and testing basic assumptions.

---


## ❓ Why Perform EDA?

* **Discover Patterns & Trends:** Uncover relationships between features.
* **Identify Errors & Anomalies:** Catch missing values, bad formatting, and outliers.
* **Guide Feature Selection:** Focus on variables that actually impact your target metric.

---

## 🔄 Is EDA Done Before or After Data Cleaning?
**They happen together in an iterative loop!**

1. **Initial EDA:** Discover raw data issues (missing entries, weird values, incorrect types).
2. **Data Cleaning:** Fix the issues found during exploration.
3. **Secondary EDA:** Re-inspect to verify that your fixes worked without introducing new bias.

---


## 🏛️ Core Analysis Types

| Type | Focus | Key Techniques & Plots |
| :--- | :--- | :--- |
| **Univariate** | One variable at a time | Summary Stats, Histograms, KDE Plots, Bar Charts |
| **Diagnostic** | Missingness & Outliers | Boxplots, Missing Value Heatmaps (`missingno`) |
| **Bivariate / Multivariate** | Relationships between 2+ variables | Scatter Plots, Pair Plots, Correlation Heatmaps |

---

## 🗺️ Step-by-Step EDA Workflow
### 1. Data Understanding & First Look
* **Dimensions:** Inspect total rows and columns (`df.shape`).
* **Data Types:** Categorize features into Numerical (continuous vs. discrete), Categorical (nominal vs. ordinal), or Datetime.
* **Preview:** View sample records using `.head()` and `.tail()`.

### 2. Data Cleaning & Sanity Checks
* **Missing Values:** Identify missing entries (`isna()`) and decide on deletion vs. imputation (mean, median, mode).
* **Duplicates:** Detect and drop duplicate rows.
* **Outliers:** Spot extreme anomalies via Boxplots or IQR / Z-score calculations.
* **Formatting Issues:** Standardize inconsistent text, fix wrong data types, and strip whitespace.

### 3. Univariate Analysis
* **Numerical Features:** Check central tendency (mean, median), spread (std, IQR), skewness, and kurtosis.
* **Categorical Features:** Compute frequency counts and percentages via Bar Charts.

### 4. Bivariate & Multivariate Analysis
* **Numeric vs. Numeric:** Examine linear or non-linear trends using Scatter Plots.
* **Category vs. Category:** Evaluate intersections using Cross-tabulations or Chi-Square tests.
* **Correlation:** Generate Pearson/Spearman correlation matrices to spot strong relationships and **Multicollinearity** (highly redundant input features).
* **Feature vs. Target:** Compare key features against your target variable using grouped Boxplots or Violin plots.


### 5. Feature Engineering Prep
* **Transforms:** Apply log scales or feature scaling (Standard/MinMax) to skewed distributions.
* **Derived Variables:** Extract date components (e.g., day of week) or calculate domain ratios (e.g., price per sq. ft.).
* **Feature Selection:** Remove zero-variance or irrelevant columns.


## 🛠️ Recommended Python Stack

* **Data Manipulation:** `pandas`, `numpy`
* **Static Visualization:** `matplotlib`, `seaborn`
* **Missingness Visuals:** `missingno`
* **Interactive Visuals:** `plotly`

---

## 💡  Checklist

- [ ] Inspect `.shape` and `.info()`
- [ ] Address missing values and duplicate rows
- [ ] Visualize single-variable distributions (histograms & boxplots)
- [ ] Check category frequencies (bar charts)
- [ ] Plot correlation heatmaps to evaluate feature relationships
- [ ] Document conclusions and next steps for modeling