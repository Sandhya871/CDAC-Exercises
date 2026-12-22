'''
File Structure & Script Design
This script uses a modular EDAReportGenerator class that:

Ingests any raw pandas DataFrame.

Automatically detects numerical and categorical columns.

Computes summary statistics, skewness metrics, and missing value ratios.

Generates and exports high-resolution diagnostic charts (Distribution plots, Correlation Matrix, Missingness Matrix).

Outputs a clean text and visual summary report.
'''

"""
===============================================================================
Module: Automated EDA Report Generator
File: 01_generate_eda_report.py
Directory: 01_data_preprocessing_eda/02_eda/03_realtime_solution/

Description:
    Production-grade, object-oriented script that ingests a raw DataFrame,
    computes automated statistical diagnostics (summary metrics, skewness, 
    missingness), and exports high-resolution visual plots to disk.
===============================================================================
"""

from pathlib import Path
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


class EDAReportGenerator:
    """Automated Exploratory Data Analysis (EDA) Report Generator."""

    def __init__(self, df: pd.DataFrame, output_dir: str = "eda_output"):
        """
        Initialize the generator with a DataFrame and output directory.

        :param df: Input pandas DataFrame.
        :param output_dir: Path to directory where visual charts will be saved.
        """
        self.df = df.copy()
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.numeric_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        self.categorical_cols = self.df.select_dtypes(exclude=[np.number]).columns.tolist()

        # Set Seaborn visual style
        sns.set_theme(style="whitegrid")

    def generate_summary_stats(self) -> pd.DataFrame:
        """Computes comprehensive numerical summary metrics including skewness."""
        if not self.numeric_cols:
            print("[Warning] No numerical columns found in DataFrame.")
            return pd.DataFrame()

        summary = self.df[self.numeric_cols].describe().T[["mean", "std", "min", "50%", "max"]]
        summary["skewness"] = self.df[self.numeric_cols].skew()
        summary["missing_count"] = self.df[self.numeric_cols].isnull().sum()
        summary["missing_pct (%)"] = (summary["missing_count"] / len(self.df) * 100).round(2)
        
        return summary.round(2)

    def plot_distributions(self, max_cols: int = 6):
        """Generates and exports histograms + KDEs for numerical features."""
        if not self.numeric_cols:
            return

        cols_to_plot = self.numeric_cols[:max_cols]
        n_cols = min(3, len(cols_to_plot))
        n_rows = (len(cols_to_plot) + n_cols - 1) // n_cols

        fig, axes = plt.subplots(n_rows, n_cols, figsize=(5 * n_cols, 4 * n_rows))
        axes = np.array(axes).flatten() if len(cols_to_plot) > 1 else [axes]

        for idx, col in enumerate(cols_to_plot):
            sns.histplot(data=self.df, x=col, kde=True, ax=axes[idx], color="skyblue")
            axes[idx].set_title(f"Distribution: {col}", fontsize=12)

        # Hide unused subplot axes
        for idx in range(len(cols_to_plot), len(axes)):
            fig.delaxes(axes[idx])

        plt.tight_layout()
        plot_path = self.output_dir / "distributions.png"
        plt.savefig(plot_path, dpi=300)
        plt.close()
        print(f"[Exported] Distribution plots saved to -> {plot_path}")

    def plot_correlation_heatmap(self):
        """Generates and exports a lower-triangle Pearson correlation heatmap."""
        if len(self.numeric_cols) < 2:
            print("[Info] Insufficient numerical columns for correlation heatmap.")
            return

        corr = self.df[self.numeric_cols].corr(method="pearson")
        mask = np.triu(np.ones_like(corr, dtype=bool))

        plt.figure(figsize=(9, 6))
        sns.heatmap(
            corr,
            mask=mask,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            vmin=-1,
            vmax=1,
            cbar_kws={"shrink": 0.8}
        )
        plt.title("Pearson Correlation Matrix", fontsize=14, pad=12)
        plt.tight_layout()

        plot_path = self.output_dir / "correlation_heatmap.png"
        plt.savefig(plot_path, dpi=300)
        plt.close()
        print(f"[Exported] Correlation heatmap saved to -> {plot_path}")

    def plot_missingness_matrix(self):
        """Generates and exports a visual missing value heatmap."""
        if self.df.isnull().sum().sum() == 0:
            print("[Info] No missing values detected in dataset.")
            return

        plt.figure(figsize=(9, 4))
        sns.heatmap(self.df.isnull(), cbar=False, cmap="viridis", yticklabels=False)
        plt.title("Missing Value Matrix (Yellow = NaN)", fontsize=13)
        plt.tight_layout()

        plot_path = self.output_dir / "missingness_matrix.png"
        plt.savefig(plot_path, dpi=300)
        plt.close()
        print(f"[Exported] Missingness matrix saved to -> {plot_path}")

    def run_pipeline(self):
        """Executes the full automated EDA pipeline."""
        print("=" * 60)
        print("🚀 RUNNING AUTOMATED EDA PIPELINE")
        print("=" * 60)
        print(f"Dataset Shape: {self.df.shape[0]} Rows x {self.df.shape[1]} Columns")
        print(f"Numerical Columns ({len(self.numeric_cols)}): {self.numeric_cols}")
        print(f"Categorical Columns ({len(self.categorical_cols)}): {self.categorical_cols}\n")

        print("--- NUMERICAL SUMMARY METRICS ---")
        summary_df = self.generate_summary_stats()
        print(summary_df.to_string())
        print("\n" + "-" * 60)

        # Generate Visual Artifacts
        self.plot_distributions()
        self.plot_correlation_heatmap()
        self.plot_missingness_matrix()

        print("\n✅ Automated EDA Pipeline Execution Complete!")
        print("=" * 60)


# =============================================================================
# VERIFICATION & ENTRY POINT
# =============================================================================
if __name__ == "__main__":
    # Generate Synthetic Dataset for Demonstration
    np.random.seed(42)
    n = 250

    sample_df = pd.DataFrame({
        "age": np.random.normal(loc=38, scale=10, size=n).round(),
        "annual_income": np.random.exponential(scale=45000, size=n) + 25000,
        "spending_score": np.random.uniform(1, 100, size=n),
        "credit_score": np.random.uniform(300, 850, size=n),
        "segment": np.random.choice(["Standard", "Premium", "VIP"], size=n, p=[0.5, 0.3, 0.2])
    })

    # Inject missing values
    sample_df.loc[sample_df.sample(frac=0.10, random_state=42).index, "annual_income"] = np.nan
    sample_df.loc[sample_df.sample(frac=0.05, random_state=42).index, "credit_score"] = np.nan

    # Instantiate and Run Pipeline
    report_gen = EDAReportGenerator(df=sample_df, output_dir="eda_reports")
    report_gen.run_pipeline()