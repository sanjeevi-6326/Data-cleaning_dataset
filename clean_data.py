"""Data cleaning checklist: missing values, duplicates, wrong types, messy text."""
import pandas as pd

df = pd.read_csv("messy_customers.csv")

print("=== BEFORE ===")
print(df, "\n")
print("Data types:\n", df.dtypes, "\n")
print("Missing values per column:\n", df.isna().sum(), "\n")

# 1. Clean text first, so near-identical rows become exact duplicates
df["name"] = df["name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()

# 2. Fix types
df["order_date"] = pd.to_datetime(df["order_date"])
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")  # "N/A" -> NaN

# 3. Remove duplicates
rows_before = len(df)
df = df.drop_duplicates()
print(f"Duplicates removed: {rows_before - len(df)}")

# 4. Missing values
df = df.dropna(subset=["name"])                        # a row with no customer is unusable
df["city"] = df["city"].fillna("Unknown")
df["qty"] = df["qty"].fillna(0).astype(int)
df["amount"] = df["amount"].fillna(df["amount"].median())

print("\n=== AFTER ===")
print(df, "\n")
print("Data types:\n", df.dtypes, "\n")
print("Missing values per column:\n", df.isna().sum())

df.to_csv("cleaned_customers.csv", index=False)
