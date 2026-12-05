
# ISM2411 Capstone — Finance Analysis
# Author: Rifat Rahman
# Date: 12/9/2026

# Business Questions
# 1.xxxxxxxxxxxxxxxxxxxxx
# 2. xxxxxxxxxxxxxxxxxx
# 3. xxxxxxxxxxxxxxxxxxx

# Ai Disclosure Statement
# xxxxxxxxxxxxxxxx

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_finance.csv"
df = pd.read_csv(DATA_FILE)

print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())

# ── 2. CLEAN ──────────────────────────────────────────────────
# Document every decision with a comment explaining WHY.

# Standardize column names
# Reason: lowercase names with underscores are easier to use in Python
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Remove duplicate loans
# Reason: each loan should only appear once in the dataset
df = df.drop_duplicates(subset=["loan_id"])

# Parse application dates
# Reason: dates need to be in date format for time-based analysis
# Invalid dates become NaT (missing dates)
df["application_date"] = pd.to_datetime(
    df["application_date"], errors="coerce", format="mixed"
)

# Fix loan_amount: remove dollar signs and commas, then convert to numbers
# Reason: financial amounts must be numeric for calculations
df["loan_amount"] = (
    df["loan_amount"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["loan_amount"] = pd.to_numeric(df["loan_amount"], errors="coerce")

# Fix profit: remove dollar signs and commas, then convert to numbers
# Reason: profit must be numeric to calculate earnings and losses
df["profit"] = (
    df["profit"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["profit"] = pd.to_numeric(df["profit"], errors="coerce")

# Standardize industry names
# Reason: different spellings and capitalization can split the same industry
df["industry"] = df["industry"].str.strip().str.title()

df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

# Standardize region names
# Reason: extra spaces and inconsistent capitalization can affect grouping
df["region"] = df["region"].str.strip().str.title()

# Fill missing regions with "Unknown"
# Reason: keeping these loans prevents losing their financial information
df["region"] = df["region"].fillna("Unknown")

# Standardize loan status
# Reason: consistent labels make it easier to count loan statuses
df["loan_status"] = df["loan_status"].str.strip().str.title()

# Replace the impossible employee value with missing data
# Reason: 9999 employees is an unrealistic placeholder for this dataset
df["employees"] = df["employees"].replace(9999, float("nan"))

# Convert employees back to a numeric column
df["employees"] = pd.to_numeric(df["employees"], errors="coerce")

# Keep missing credit scores and dates as missing
# Reason: we should not invent information that is not in the dataset

# Keep negative profit values
# Reason: negative profit represents money the bank lost on a loan

print("Clean shape:", df.shape)
print("\nIndustry counts after cleaning:")
print(df["industry"].value_counts())

print("\nRegion counts after cleaning:")
print(df["region"].value_counts())

print("\nData types after cleaning:")
print(df.dtypes)

# ── 3. DERIVED COLUMNS ─────────────────────────────────────────

# Get the month from each application date
# Reason: this allows us to study loan applications by month
df["month"] = df["application_date"].dt.month

# Get the quarter from each application date
# Reason: this allows us to compare loan activity across quarters
df["quarter"] = df["application_date"].dt.quarter

# Group credit scores into ranges
# Reason: this makes it easier to compare default rates by credit score
df["credit_score_band"] = pd.cut(
    df["credit_score"],
    bins=[299, 599, 649, 699, 749, 850],
    labels=["Below 600", "600-649", "650-699", "700-749", "750-850"]
)

print("\nDerived columns:")
print(df[["month", "quarter", "credit_score_band"]].head())

print("\nCredit score groups:")
print(df["credit_score_band"].value_counts().sort_index())