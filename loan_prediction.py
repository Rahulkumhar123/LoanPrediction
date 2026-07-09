# ==========================================
# Loan Default Prediction Project
# Author: Rahul Kumhar
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Load Dataset
# -------------------------------
df = pd.read_csv(r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\Loan_Default.csv")     # Change path if needed

print("=" * 60)
print("LOAN DEFAULT PREDICTION PROJECT")
print("=" * 60)

# -------------------------------
# First Five Rows
# -------------------------------
print("\nFirst Five Rows")
print(df.head())

# -------------------------------
# Shape
# -------------------------------
print("\nDataset Shape")
print(df.shape)

# -------------------------------
# Column Names
# -------------------------------
# Remove extra spaces from column names
df.columns = df.columns.str.strip()

print(df.columns.tolist())
# -------------------------------
# Dataset Information
# -------------------------------
print("\nDataset Information")
df.info()

# -------------------------------
# Missing Values
# -------------------------------
print("\nMissing Values")
print(df.isnull().sum())

# -------------------------------
# Duplicate Rows
# -------------------------------
print("\nDuplicate Rows")
print(df.duplicated().sum())

# -------------------------------
# Statistical Summary
# -------------------------------
print("\nStatistical Summary")
print(df.describe())

# -------------------------------
# Data Types
# -------------------------------
print("\nData Types")
print(df.dtypes)

# -------------------------------
# Unique Values
# -------------------------------
print("\nUnique Values in Each Column")
print(df.nunique())

# -------------------------------
# Target Variable
# -------------------------------
print("\nStatus Value Counts")

if "Status" in df.columns:
    print(df["Status"].value_counts())
else:
    print("Status column not found")

    # ===================================================
    # Exploratory Data Analysis (EDA)
    # ===================================================

    # -------------------------------
    # Loan Amount Distribution
    # -------------------------------
# ===================================================
# Exploratory Data Analysis (EDA)
# ===================================================

# Loan Amount Distribution
plt.figure(figsize=(8,5))
df["loan_amount"].dropna().astype(float).hist(bins=30)
plt.title("Loan Amount Distribution")
plt.xlabel("Loan Amount")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\loan_amount_distribution.png", dpi=300)
plt.show()
plt.close()

# Credit Score Distribution
plt.figure(figsize=(8,5))
df["Credit_Score"].dropna().astype(float).hist(bins=30)
plt.title("Credit Score Distribution")
plt.xlabel("Credit Score")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\credit_score_distribution.png", dpi=300)
plt.show()
plt.close()

# Income Distribution
plt.figure(figsize=(8,5))
df["income"].dropna().astype(float).hist(bins=30)
plt.title("Income Distribution")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\income_distribution.png", dpi=300)
plt.show()
plt.close()

# Property Value Distribution
plt.figure(figsize=(8,5))
df["property_value"].dropna().astype(float).hist(bins=30)
plt.title("Property Value Distribution")
plt.xlabel("Property Value")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\property_value_distribution.png", dpi=300)
plt.show()
plt.close()

print("\nEDA Completed Successfully")

# Save cleaned dataset
df.to_csv(
    r"C:\Users\nitia\OneDrive\Desktop\Projects\Analytics\BNY\dataset\cleaned_loan_data.csv",
    index=False
)

print("Clean dataset saved successfully.")
print("\nEDA Completed Successfully")

    # -------------------------------
    # Save Clean Copy
    # -------------------------------
df.to_csv("cleaned_loan_data.csv", index=False)

print("\nClean dataset saved as cleaned_loan_data.csv")

print("\nProject Step-1 Completed Successfully")
print(df["income"].head(20))
print(df["income"].dtype)