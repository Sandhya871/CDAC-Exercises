'''
Production-grade Data Cleaning Pipeline for Transactional Datasets.
Demonstrates:
- Object-Oriented Pipeline Design
- Schema Standardization (snake_case)
- String Normalization & Structural Mapping
- Automated Missing Value Imputation (Median / Mode)
- IQR-based Outlier Detection & Capping
- Logging & Type Annotations
'''

import logging
from typing import Dict, List, Optional
import numpy as np
import pandas as pd


# Configure logging format
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


class TransactionDataCleaner:
    """A production data cleaning pipeline for raw transactional DataFrames."""

    def __init__(self, region_mapping: Optional[Dict[str, str]] = None) -> None:
        """
        Initialize cleaner with optional domain mappings.

        :param region_mapping: Dictionary mapping inconsistent city strings to standard labels.
        """
        self.region_mapping = region_mapping or {
            "BLR": "Bengaluru",
            "Bengaluru": "Bengaluru",
            "MUM": "Mumbai",
            "Mumbai": "Mumbai",
            "DEL": "Delhi",
        }

    def standardize_schema(self, df: pd.DataFrame) -> pd.DataFrame:
        """Trim whitespace, lower case, and convert spaces to underscores in headers."""
        df = df.copy()
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
        logger.info(f"Standardized column headers: {list(df.columns)}")
        return df

    def sanitize_text(self, df: pd.DataFrame) -> pd.DataFrame:
        """Strip leading/trailing whitespace across string columns and normalize casing."""
        df = df.copy()
        # Explicitly include 'object' and 'string' for forward compatibility
        string_cols = df.select_dtypes(include=["object", "string"]).columns

        df[string_cols] = df[string_cols].apply(lambda col: col.str.strip())

        if "full_name" in df.columns:
            df["full_name"] = df["full_name"].str.title()

        logger.info("Sanitized whitespace and casing across string columns.")
        return df

    def deduplicate(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove exact duplicate rows post-text cleaning."""
        initial_len = len(df)
        df = df.drop_duplicates().reset_index(drop=True)
        dropped_count = initial_len - len(df)
        logger.info(f"Deduplication complete. Dropped {dropped_count} duplicate row(s).")
        return df

    def map_categoricals(self, df: pd.DataFrame) -> pd.DataFrame:
        """Map structural categoricals to unified standard labels."""
        df = df.copy()
        if "region" in df.columns:
            df["region"] = df["region"].replace(self.region_mapping)
            logger.info("Mapped region categories to standardized values.")
        return df

    def cast_types(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean string currency symbols and parse ISO date strings."""
        df = df.copy()

        if "purchase_amount" in df.columns:
            df["purchase_amount"] = (
                df["purchase_amount"]
                .astype(str)
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
                .str.strip()
            )
            df["purchase_amount"] = pd.to_numeric(df["purchase_amount"], errors="coerce")

        if "join_date" in df.columns:
            df["join_date"] = pd.to_datetime(df["join_date"], errors="coerce")

        logger.info("Cast 'purchase_amount' to float64 and 'join_date' to datetime64.")
        return df

    def impute_missing(self, df: pd.DataFrame) -> pd.DataFrame:
        """Impute missing numerical features with Median and categoricals with Mode."""
        df = df.copy()

        if "age" in df.columns and df["age"].isnull().any():
            median_age = df["age"].median()
            df["age"] = df["age"].fillna(median_age)
            logger.info(f"Imputed missing 'age' with median: {median_age}")

        if "purchase_amount" in df.columns and df["purchase_amount"].isnull().any():
            median_amount = df["purchase_amount"].median()
            df["purchase_amount"] = df["purchase_amount"].fillna(median_amount)
            logger.info(f"Imputed missing 'purchase_amount' with median: {median_amount}")

        if "region" in df.columns and df["region"].isnull().any():
            mode_region = df["region"].mode()[0]
            df["region"] = df["region"].fillna(mode_region)
            logger.info(f"Imputed missing 'region' with mode: {mode_region}")

        return df

    def handle_outliers_iqr(self, df: pd.DataFrame, column: str = "purchase_amount") -> pd.DataFrame:
        """Detect and cap numerical outliers using 1.5 * IQR bounds."""
        df = df.copy()

        if column not in df.columns:
            logger.warning(f"Column '{column}' not found. Skipping outlier capping.")
            return df

        q1 = df[column].quantile(0.25)
        q3 = df[column].quantile(0.75)
        iqr = q3 - q1
        upper_bound = q3 + 1.5 * iqr

        output_col = f"{column}_capped"
        df[output_col] = np.where(df[column] > upper_bound, upper_bound, df[column])
        logger.info(f"Outlier capping on '{column}': Upper bound = {upper_bound:.2f}")

        return df

    def fit_transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """Execute the full end-to-end cleaning pipeline."""
        logger.info("Starting Data Cleaning Pipeline...")
        df_clean = (
            df.pipe(self.standardize_schema)
            .pipe(self.sanitize_text)
            .pipe(self.deduplicate)
            .pipe(self.map_categoricals)
            .pipe(self.cast_types)
            .pipe(self.impute_missing)
            .pipe(self.handle_outliers_iqr, column="purchase_amount")
        )
        logger.info("Data Cleaning Pipeline finished successfully.")
        return df_clean


if __name__ == "__main__":
    # Sample dirty transaction payload
    raw_data = {
        " Customer_ID ": ["CUST_001", "CUST_002", "CUST_001", "CUST_004", "CUST_005", "CUST_006", "CUST_007"],
        " Full Name ": ["  aarav sharma ", "BHAVNA PATEL", "  aarav sharma ", "chirag gupta", "divya REDDY ", " eshan verma", "Fiona Gallagher"],
        " Purchase_Amount ": [" $1,200.50 ", " $450.00 ", " $1,200.50 ", " $89.99 ", " $15,000.00 ", " $150.25 ", np.nan],
        " Join Date ": ["2024-01-15", "2023-11-20", "2024-01-15", "2022-05-10", "2024-03-01", "2023-08-19", "2024-02-12"],
        " Region ": ["BLR", " Bengaluru ", "BLR", "MUM", " Mumbai ", "DEL", np.nan],
        " Age ": [28, 34, 28, np.nan, 42, 29, 31],
    }

    df_raw = pd.DataFrame(raw_data)

    print("\n" + "=" * 60)
    print("RAW INPUT DATAFRAME")
    print("=" * 60)
    print(df_raw)
    print("=" * 60 + "\n")

    # Instantiate and run cleaner
    cleaner = TransactionDataCleaner()
    df_cleaned = cleaner.fit_transform(df_raw)

    print("\n" + "=" * 60)
    print("CLEANED OUTPUT DATAFRAME")
    print("=" * 60)
    print(df_cleaned[["customer_id", "full_name", "region", "age", "purchase_amount", "purchase_amount_capped"]])
    print("=" * 60)

'''
Key Architectural Highlights to Emphasize in Class
Pandas .pipe() Chaining: Demonstrates how to chain DataFrame transformations linearly without mutating intermediate variables.

Defensive Programming: Uses .copy() explicitly to avoid SettingWithCopyWarning.

Enterprise Logging: Employs Python's native logging module rather than plain print() statements for audit trails.

Reusability: Encapsulated within a TransactionDataCleaner class so it can easily be imported into FastAPI/Flask web servers or Airflow pipeline DAGs.
'''