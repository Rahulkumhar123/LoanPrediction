import pandas as pd

# Load selected dataset
df = pd.read_csv(r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\selected_loan_data.csv")

# Check missing values
print("Missing Values Before Cleaning:")
print(df.isnull().sum())

# Separate numeric and categorical columns
numeric_columns = df.select_dtypes(include=['int64', 'float64']).columns
categorical_columns = df.select_dtypes(include=['object']).columns

# Fill numeric missing values with median
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

    # Fill categorical missing values with mode
    for col in categorical_columns:
        df[col] = df[col].fillna(df[col].mode()[0])

        print("\nMissing Values After Cleaning:")
        print(df.isnull().sum())

        # Save cleaned dataset
        df.to_csv(
            r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\cleaned_loan_data.csv",
            index=False
        )

        print("\nCleaned dataset saved successfully!")