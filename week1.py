import pandas as pd
# Load Dataset
df = pd.read_excel("Dataset for Data Analytics (2).xlsx")

print("=" * 60)
print("WEEK 1 DATA CLEANING PROJECT")
print("=" * 60)

# Dataset Overview
print("\nDATASET OVERVIEW")
print("-" * 60)
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Missing Values Before Cleaning
print("\nMISSING VALUES BEFORE CLEANING")
print("-" * 60)
print(df.isnull().sum())

# Duplicate Records Before Cleaning
print("\nDUPLICATE RECORDS BEFORE CLEANING")
print("-" * 60)
print("Duplicate Rows:", df.duplicated().sum())

# Handle Missing Values
if "CouponCode" in df.columns:
    df["CouponCode"] = df["CouponCode"].fillna("Not Available")

# Remove Duplicates
df = df.drop_duplicates()

# Missing Values After Cleaning
print("\nMISSING VALUES AFTER CLEANING")
print("-" * 60)
print(df.isnull().sum())

# Duplicate Records After Cleaning
print("\nDUPLICATE RECORDS AFTER CLEANING")
print("-" * 60)
print("Duplicate Rows:", df.duplicated().sum())

# Save Cleaned Dataset
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY")
print("=" * 60)