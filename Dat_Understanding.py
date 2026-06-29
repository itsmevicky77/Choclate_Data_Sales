# ==========================================
# STEP 2 : DATA UNDERSTANDING
# Chocolate Sales Analysis
# ==========================================

# Import Libraries
import pandas as pd
import numpy as np

# Display Settings
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 150)

print("=" * 60)
print("CHOCOLATE SALES DATA UNDERSTANDING")
print("=" * 60)

# Load Dataset
df = pd.read_csv("Chocolate_Sales.csv")

# -------------------------------
# 1. Display First 5 Rows
# -------------------------------
print("\n1. First 5 Records")
print(df.head())

# -------------------------------
# 2. Dataset Shape
# -------------------------------
print("\n2. Dataset Shape")
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

# -------------------------------
# 3. Dataset Information
# -------------------------------
print("\n3. Dataset Information")
print(df.info())

# -------------------------------
# 4. Column Names
# -------------------------------
print("\n4. Column Names")
print(df.columns.tolist())

# -------------------------------
# 5. Data Types
# -------------------------------
print("\n5. Data Types")
print(df.dtypes)

# -------------------------------
# 6. Missing Values
# -------------------------------
print("\n6. Missing Values")
print(df.isnull().sum())

# Missing Value Percentage
print("\nMissing Value Percentage")
print((df.isnull().sum() / len(df)) * 100)

# -------------------------------
# 7. Duplicate Records
# -------------------------------
print("\n7. Duplicate Records")
print(df.duplicated().sum())

# -------------------------------
# 8. Descriptive Statistics
# -------------------------------
print("\n8. Numerical Statistics")
print(df.describe())

print("\n9. Categorical Statistics")
print(df.describe(include="object"))

# -------------------------------
# 10. Unique Values
# -------------------------------
print("\n10. Unique Values")
print(df.nunique())

# -------------------------------
# 11. Random Sample
# -------------------------------
print("\n11. Random Sample")
print(df.sample(5))

# -------------------------------
# 12. Memory Usage
# -------------------------------
memory = df.memory_usage(deep=True).sum() / (1024 ** 2)

print("\n12. Memory Usage")
print(f"{memory:.2f} MB")

print("\n" + "=" * 60)
print("STEP 2 COMPLETED SUCCESSFULLY")
print("=" * 60)