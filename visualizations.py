import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("cleaned_customer_churn.csv")

print("Dataset Information:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())
# Box Plot - Monthly Charges

plt.figure(figsize=(8, 5))

sns.boxplot(x=df['MonthlyCharges'])

plt.title("Monthly Charges Distribution - Box Plot")
plt.xlabel("Monthly Charges")

plt.tight_layout()
plt.savefig("monthly_charges_boxplot.png")
plt.show()
# Violin Plot - Monthly Charges vs Churn

plt.figure(figsize=(8, 5))

sns.violinplot(
    x='Churn',
    y='MonthlyCharges',
    data=df
)

plt.title("Monthly Charges vs Churn - Violin Plot")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")

plt.tight_layout()
plt.savefig("monthly_charges_violinplot.png")
plt.show()
# Pair Plot - Customer Data

sns.pairplot(
    df[['tenure', 'MonthlyCharges', 'TotalCharges', 'Churn']],
    hue='Churn'
)

plt.savefig("customer_pairplot.png")
plt.show()