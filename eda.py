import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("cleaned_customer_churn.csv")



# Dataset information
print("\nDataset Information:")
df.info()

# Dataset shape
print("\nDataset Shape:")
print(df.shape)
# Customer Churn Analysis

total_customers = len(df)

churned_customers = (df['Churn'] == 'Yes').sum()

retained_customers = (df['Churn'] == 'No').sum()

churn_percentage = (churned_customers / total_customers) * 100

print("\nCustomer Churn Analysis")
print("-----------------------")
print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Retained Customers:", retained_customers)
print("Churn Percentage:", round(churn_percentage, 2), "%")
# Gender-wise Customer Churn Analysis

print("\nGender-wise Churn Analysis")
print("--------------------------")

gender_churn = pd.crosstab(
    df['gender'],
    df['Churn']
)

print(gender_churn)
# Senior Citizen Churn Analysis

print("\nSenior Citizen Churn Analysis")
print("------------------------------")

senior_churn = pd.crosstab(
    df['SeniorCitizen'],
    df['Churn']
)

print(senior_churn)
# Partner-wise Churn Analysis

print("\nPartner-wise Churn Analysis")
print("---------------------------")

partner_churn = pd.crosstab(
    df['Partner'],
    df['Churn']
)

print(partner_churn)
# Dependents-wise Churn Analysis

print("\nDependents-wise Churn Analysis")
print("------------------------------")

dependents_churn = pd.crosstab(
    df['Dependents'],
    df['Churn']
)

print(dependents_churn)
# Customer Tenure Analysis

print("\nCustomer Tenure Analysis")
print("------------------------")

print("Average Tenure:", round(df['tenure'].mean(), 2), "months")

print("Minimum Tenure:", df['tenure'].min(), "months")

print("Maximum Tenure:", df['tenure'].max(), "months")

print("\nChurn by Tenure:")

tenure_churn = df.groupby('Churn')['tenure'].mean()

print(tenure_churn)
# Contract-wise Churn Analysis

print("\nContract-wise Churn Analysis")
print("----------------------------")

contract_churn = pd.crosstab(
    df['Contract'],
    df['Churn']
)

print(contract_churn)
# Contract-wise Churn Percentage

contract_churn_rate = pd.crosstab(
    df['Contract'],
    df['Churn'],
    normalize='index'
) * 100

print("\nContract-wise Churn Percentage")
print("-------------------------------")
print(contract_churn_rate.round(2))
# Payment Method-wise Churn Analysis

print("\nPayment Method-wise Churn Analysis")
print("-----------------------------------")

payment_churn = pd.crosstab(
    df['PaymentMethod'],
    df['Churn']
)

print(payment_churn)
# Payment Method-wise Churn Percentage

payment_churn_rate = pd.crosstab(
    df['PaymentMethod'],
    df['Churn'],
    normalize='index'
) * 100

print("\nPayment Method-wise Churn Percentage")
print("--------------------------------------")
print(payment_churn_rate.round(2))
# Monthly Charges Analysis

print("\nMonthly Charges Analysis")
print("-------------------------")

print("Average Monthly Charges:", round(df['MonthlyCharges'].mean(), 2))
print("Minimum Monthly Charges:", df['MonthlyCharges'].min())
print("Maximum Monthly Charges:", df['MonthlyCharges'].max())

print("\nAverage Monthly Charges by Churn:")
monthly_charges_churn = df.groupby('Churn')['MonthlyCharges'].mean()
print(monthly_charges_churn.round(2))
# Total Charges Analysis

print("\nTotal Charges Analysis")
print("----------------------")

print("Average Total Charges:", round(df['TotalCharges'].mean(), 2))
print("Minimum Total Charges:", round(df['TotalCharges'].min(), 2))
print("Maximum Total Charges:", round(df['TotalCharges'].max(), 2))

print("\nAverage Total Charges by Churn:")
total_charges_churn = df.groupby('Churn')['TotalCharges'].mean()
print(total_charges_churn.round(2))
# Customer Churn Distribution Graph

plt.figure(figsize=(6, 4))

sns.countplot(data=df, x='Churn')

plt.title("Customer Churn Distribution")
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")

plt.savefig("customer_churn_distribution.png")
plt.show()
# Contract-wise Churn Distribution Graph

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='Contract', hue='Churn')

plt.title("Contract-wise Customer Churn")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.savefig("contract_wise_churn.png")
plt.show()
# Payment Method-wise Churn Graph

plt.figure(figsize=(10, 5))

sns.countplot(data=df, x='PaymentMethod', hue='Churn')

plt.title("Payment Method-wise Customer Churn")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")
plt.xticks(rotation=15)

plt.tight_layout()
plt.savefig("payment_method_churn.png")
plt.show()
# Customer Tenure vs Churn Graph

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x='Churn', y='tenure')

plt.title("Customer Tenure vs Churn")
plt.xlabel("Churn Status")
plt.ylabel("Tenure (Months)")

plt.savefig("tenure_vs_churn.png")
plt.show()
# Monthly Charges vs Churn Graph

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x='Churn', y='MonthlyCharges')

plt.title("Monthly Charges vs Customer Churn")
plt.xlabel("Churn Status")
plt.ylabel("Monthly Charges")

plt.savefig("monthly_charges_vs_churn.png")
plt.show()
# Correlation Heatmap

plt.figure(figsize=(10, 6))

numeric_df = df.select_dtypes(include='number')

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Heatmap")

plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()
# Senior Citizen-wise Churn Graph

plt.figure(figsize=(7, 5))

sns.countplot(data=df, x='SeniorCitizen', hue='Churn')

plt.title("Senior Citizen-wise Customer Churn")
plt.xlabel("Senior Citizen (0 = No, 1 = Yes)")
plt.ylabel("Number of Customers")

plt.savefig("senior_citizen_churn.png")
plt.show()