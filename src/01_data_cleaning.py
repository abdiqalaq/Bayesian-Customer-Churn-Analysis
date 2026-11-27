
from pathlib import Path

import pandas as pd

# Project directories
ROOT = Path(__file__).resolve().parents[1]

RAW_DATA = ROOT / "data/raw/Telco-Customer-Churn.csv"
CLEAN_DATA = ROOT / "data/processed/cleaned_churn.csv"
RESULTS = ROOT / "results"

CLEAN_DATA.parent.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(RAW_DATA)

original_rows = len(df)
original_columns = len(df.columns)

print("\n===== DATA CLEANING =====")
print("Original shape:", df.shape)

# Remove unnecessary whitespace
for column in df.select_dtypes(include=["object", "string"]).columns:
    df[column] = df[column].str.strip()

# Check duplicate rows
duplicate_rows = int(df.duplicated().sum())
df = df.drop_duplicates().copy()

# Check duplicate customer IDs
duplicate_ids = int(df["customerID"].duplicated().sum())

if duplicate_ids > 0:
    raise ValueError("Duplicate customer IDs require investigation.")

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

missing_total_charges = int(df["TotalCharges"].isna().sum())

print("\nMissing TotalCharges:", missing_total_charges)

# Inspect affected customers
print(
    df.loc[
        df["TotalCharges"].isna(),
        ["customerID", "tenure", "TotalCharges"]
    ]
)

# Replace missing TotalCharges with zero
# Only for customers with zero tenure
zero_tenure_mask = (
    df["TotalCharges"].isna()
    & (df["tenure"] == 0)
)

filled_total_charges = int(zero_tenure_mask.sum())

df.loc[zero_tenure_mask, "TotalCharges"] = 0

# Investigate unexpected missing values
if df["TotalCharges"].isna().any():
    raise ValueError(
        "Unexpected missing TotalCharges values remain."
    )

# Encode target variable
df["Churn"] = df["Churn"].map({
    "Yes": 1,
    "No": 0
})

if not df["Churn"].isin([0, 1]).all():
    raise ValueError("Unexpected Churn categories.")

df["Churn"] = df["Churn"].astype(int)

# Validate contract categories
expected_contracts = {
    "Month-to-month",
    "One year",
    "Two year"
}

if set(df["Contract"].unique()) != expected_contracts:
    raise ValueError("Unexpected contract categories.")

# Final missing value check
remaining_missing = int(df.isna().sum().sum())

if remaining_missing > 0:
    raise ValueError("Missing values remain in the dataset.")

# Save cleaned dataset
df.to_csv(CLEAN_DATA, index=False)

# Create data cleaning audit
audit = pd.DataFrame({
    "Metric": [
        "Original rows",
        "Original columns",
        "Duplicate rows removed",
        "Duplicate customer IDs",
        "Missing TotalCharges detected",
        "TotalCharges values filled",
        "Remaining missing values",
        "Final rows",
        "Final columns"
    ],
    "Value": [
        original_rows,
        original_columns,
        duplicate_rows,
        duplicate_ids,
        missing_total_charges,
        filled_total_charges,
        remaining_missing,
        len(df),
        len(df.columns)
    ]
})

audit.to_csv(
    RESULTS / "data_cleaning_audit.csv",
    index=False
)

print("\n===== DATA CLEANING AUDIT =====")
print(audit.to_string(index=False))

print("\n===== FINAL DATA TYPES =====")
print(df.dtypes)

print("\n===== CHURN DISTRIBUTION =====")
print(df["Churn"].value_counts())

print(f"\nOverall churn rate: {df['Churn'].mean():.2%}")

print("\nData cleaning completed successfully.")
print("Cleaned dataset:", CLEAN_DATA)
print("Audit report:", RESULTS / "data_cleaning_audit.csv")
