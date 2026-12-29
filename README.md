# Task 3 – Customer Segmentation

## Project Overview
This task focuses on segmenting customers based on tenure, monthly charges, and contract type to understand customer behavior and churn patterns.

## Dataset Information
- Dataset: Telco Customer Churn Dataset
- Total Records: 7043
- Total Columns: 21

## Tools and Libraries
- Python
- Pandas
- Matplotlib
- Seaborn

## Segmentation Performed

### 1. Tenure-Based Segmentation
Customers were grouped into three categories:
- New Customers: 0–12 months
- Medium-Term Customers: 13–36 months
- Long-Term Customers: 37–72 months

### 2. Monthly Charges Segmentation
Customers were divided into three groups based on monthly charges:
- Low
- Medium
- High

### 3. Contract-Based Segmentation
Customers were analyzed based on:
- Month-to-month
- One year
- Two year

## Key Findings
- New customers showed a higher churn rate of 47.44%.
- Medium-term customers had a churn rate of 25.54%.
- Long-term customers had a lower churn rate of 11.93%.
- High monthly charge customers showed a higher churn rate than low monthly charge customers.
- Month-to-month contract customers had a higher churn rate compared to yearly contract customers.

## Visualizations Created
- Tenure-based churn rate
- Monthly charges-based churn rate
- Contract-based churn rate

## Output Files
- `segmentation.py` – Python source code.
- `cleaned_customer_churn.csv` – Cleaned dataset.
- `tenure_churn_summary.csv`
- `monthly_charges_churn_summary.csv`
- `contract_churn_summary.csv`
- PNG files – Generated visualizations.

## Conclusion
Successfully segmented customers using Python and identified customer groups with different churn patterns.

## Internship
SaiKet Systems – Data Analysis Internship