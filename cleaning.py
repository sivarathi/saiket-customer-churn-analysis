
import pandas as pd

# Load dataset
df = pd.read_csv("Telco_Customer_Churn_Dataset.csv")

# Remove extra spaces
df["TotalCharges"] = df["TotalCharges"].str.strip()

# Convert into numeric values
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# Check missing values
print("Missing Values After Conversion:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Display rows with missing TotalCharges
missing_rows = df[df["TotalCharges"].isnull()]

print("\nRows with Missing TotalCharges:")
print(missing_rows[["customerID", "tenure", "MonthlyCharges", "TotalCharges"]])
# Fill missing TotalCharges with 0
df["TotalCharges"] = df["TotalCharges"].fillna(0)

# Verify missing values
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Display cleaned data
print("\nCleaned Dataset:")
print(df.head())
# Save cleaned dataset
df.to_csv("cleaned_customer_churn.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Convert categorical columns into numerical values
df_encoded = pd.get_dummies(df, columns=[
    "gender",
    "Partner",
    "Dependents",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "Churn"
], dtype=int)

# Display encoded data
print("\nEncoded Dataset:")
print(df_encoded.head())

# Save encoded dataset
df_encoded.to_csv("encoded_customer_churn.csv", index=False)

print("\nEncoded dataset saved successfully!")

