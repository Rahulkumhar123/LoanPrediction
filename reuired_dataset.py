import pandas as pd

df = pd.read_csv(r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\Loan_Default.csv")
print(df.columns.tolist())
selected_columns = [
    "ID",
    "loan_amount",
    "income",
    "Credit_Score",
    "property_value",
    "LTV",
    "rate_of_interest",
    "term",
    "loan_type",
    "loan_purpose",
    "Credit_Worthiness",
    "credit_type",
    "age",
    "Gender",
    "Region",
    "occupancy_type",
    "Status"
]
df = df[selected_columns]
print(df.head())
print(df.columns)
print(df.shape)
df.to_csv(
    r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\selected_loan_data.csv",
    index=False
)

print("Selected dataset saved successfully.")