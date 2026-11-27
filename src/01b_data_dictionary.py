from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    ROOT / "data/processed/cleaned_churn.csv"
)

descriptions = {
    "customerID": "Unique customer identifier",
    "gender": "Customer gender",
    "SeniorCitizen": "Senior citizen status",
    "Partner": "Has a partner",
    "Dependents": "Has dependents",
    "tenure": "Months with the company",
    "PhoneService": "Phone service subscription",
    "MultipleLines": "Multiple telephone lines",
    "InternetService": "Internet service type",
    "OnlineSecurity": "Online security subscription",
    "OnlineBackup": "Online backup subscription",
    "DeviceProtection": "Device protection subscription",
    "TechSupport": "Technical support subscription",
    "StreamingTV": "TV streaming subscription",
    "StreamingMovies": "Movie streaming subscription",
    "Contract": "Customer contract type",
    "PaperlessBilling": "Paperless billing status",
    "PaymentMethod": "Customer payment method",
    "MonthlyCharges": "Monthly subscription charges",
    "TotalCharges": "Total accumulated charges",
    "Churn": "Customer churn: 1 = Yes, 0 = No"
}

dictionary = pd.DataFrame({
    "Variable": df.columns,
    "Description": [
        descriptions.get(col, "") for col in df.columns
    ],
    "Data_Type": df.dtypes.astype(str).values,
    "Unique_Values": df.nunique().values,
    "Missing_Values": df.isna().sum().values,
    "Role": [
        "Target" if col == "Churn"
        else "Identifier" if col == "customerID"
        else "Candidate Predictor"
        for col in df.columns
    ]
})

dictionary.to_csv(
    ROOT / "results/data_dictionary.csv",
    index=False
)

print("\n===== DATA DICTIONARY =====")
print(dictionary.to_string(index=False))

print("\nData dictionary generated successfully.")
print("Total variables:", len(dictionary))
print("Total missing values:", df.isna().sum().sum())
