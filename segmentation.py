import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("cleaned_customer_churn.csv")

# Display dataset details
print("Dataset Information")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())
# Tenure Segmentation

df['Tenure_Group'] = pd.cut(
    df['tenure'],
    bins=[-1, 12, 36, 72],
    labels=['New', 'Medium', 'Long-term']
)

print("\nTenure Group Count:")
print(df['Tenure_Group'].value_counts())

print("\nTenure Group vs Churn:")
print(pd.crosstab(df['Tenure_Group'], df['Churn']))
# Tenure Group Churn Rate

tenure_churn_rate = df.groupby(
    'Tenure_Group', observed=True
)['Churn'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

print("\nTenure Group Churn Rate (%):")
print(tenure_churn_rate.round(2))
# Monthly Charges Segmentation

df['Charges_Group'] = pd.qcut(
    df['MonthlyCharges'],
    q=3,
    labels=['Low', 'Medium', 'High']
)

print("\nMonthly Charges Group Count:")
print(df['Charges_Group'].value_counts())

print("\nMonthly Charges Group vs Churn:")
print(pd.crosstab(df['Charges_Group'], df['Churn']))
# Monthly Charges Group Churn Rate

charges_churn_rate = df.groupby(
    'Charges_Group', observed=True
)['Churn'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

print("\nMonthly Charges Group Churn Rate (%):")
print(charges_churn_rate.round(2))
# Contract Type Segmentation

print("\nContract Type vs Churn:")
print(pd.crosstab(df['Contract'], df['Churn']))

# Contract-wise Churn Rate

contract_churn_rate = df.groupby(
    'Contract'
)['Churn'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

print("\nContract Type Churn Rate (%):")
print(contract_churn_rate.round(2))
# Graph 1 - Tenure Group Churn Rate

plt.figure(figsize=(8, 5))

sns.barplot(
    x=tenure_churn_rate.index,
    y=tenure_churn_rate.values
)

plt.title("Tenure Group vs Churn Rate")
plt.xlabel("Tenure Group")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()
plt.savefig("tenure_churn_rate.png")
plt.show()
# Graph 2 - Monthly Charges Churn Rate

plt.figure(figsize=(8, 5))

sns.barplot(
    x=charges_churn_rate.index,
    y=charges_churn_rate.values
)

plt.title("Monthly Charges Group vs Churn Rate")
plt.xlabel("Monthly Charges Group")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()
plt.savefig("monthly_charges_churn_rate.png")
plt.show()
# Graph 3 - Contract Type Churn Rate

plt.figure(figsize=(8, 5))

sns.barplot(
    x=contract_churn_rate.index,
    y=contract_churn_rate.values
)

plt.title("Contract Type vs Churn Rate")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()
plt.savefig("contract_churn_rate.png")
plt.show()
# Save Tenure Segmentation Results
tenure_churn_rate.to_csv("tenure_churn_summary.csv")

# Save Monthly Charges Segmentation Results
charges_churn_rate.to_csv("monthly_charges_churn_summary.csv")

# Save Contract Segmentation Results
contract_churn_rate.to_csv("contract_churn_summary.csv")

print("\nAll Segmentation Results Saved Successfully!")