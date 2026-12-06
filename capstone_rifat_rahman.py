
# ISM2411 Capstone — Finance Analysis
# Author: Rifat Rahman
# Date: 12/9/2026

# Business Questions
# 1. Which industries provide the strongest financial returns for the bank?
# 2. How does a borrower's credit score affect the amount of money the bank earns or loses?
# 3. Are loans with higher interest rates actually more profitable for the bank?

# Ai Disclosure Statement
# I used ChatGPT to help understand concepts neeeded for the capstone project. I also used to help solve bugs in my code, as I wasn't able to determine why my code was providing errors. 

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker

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

# Check for duplicate loan IDs
print("Duplicate Loan IDs:", df["loan_id"].duplicated().sum())

# Display duplicate loans if any exist
print(df[df["loan_id"].duplicated(keep=False)].sort_values("loan_id"))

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

# ── 4. DESCRIPTIVE SUMMARY ─────────────────────────────────────

# Show basic statistics for the numerical columns
# Reason: this helps us understand the overall loan data
print("\nDescriptive Summary:")
print(df.describe())

# Show the number of loans in each status
# Reason: this helps us understand how the loans are performing
print("\nLoan Status Counts:")
print(df["loan_status"].value_counts())

# Show the total profit for each region
# Reason: this helps us compare the bank's profit across regions
print("\nTotal Profit by Region:")
print(df.groupby("region")["profit"].sum().sort_values(ascending=False))

# Show missing values after cleaning
# Reason: this helps us check which columns still have missing information
print("\nMissing Values:")
print(df.isnull().sum())

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Question: Which industries provide the strongest financial returns for the bank?

# Calculate total profit for each industry
industry_profit = (
    df.groupby("industry")["profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nBusiness Question 1:")
print("Which industries provide the strongest financial returns for the bank?")
print(industry_profit)

# Create a bar chart
plt.figure(num=1, figsize=(10, 6))
sns.barplot(x=industry_profit.index, y=industry_profit.values)

plt.title("Total Bank Profit by Industry")
plt.xlabel("Industry")
plt.ylabel("Total Profit ($)")
plt.gca().yaxis.set_major_formatter(
    ticker.FuncFormatter(lambda x, _: f'${x/1_000_000:.1f}M')
)
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/profit_by_industry.png", dpi=150, bbox_inches="tight")
plt.show()

# Finding: Technology generated the highest total profit at $1,965,365.72, while Restaurants caused the largest loss of $4,605,903.11.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# Question: How does a borrower's credit score affect the amount of money the bank earns or loses?

# Calculate average profit for each credit score group
credit_profit = (
    df.dropna(subset=["credit_score_band"])
    .groupby("credit_score_band", observed=False)["profit"]
    .mean()
)

print("\nBusiness Question 2:")
print("How does a borrower's credit score affect the amount of money the bank earns or loses?")
print(credit_profit)

# Create a bar chart
plt.figure(num=2, figsize=(10, 6))
sns.barplot(x=credit_profit.index, y=credit_profit.values)

plt.title("Average Bank Profit by Credit Score")
plt.xlabel("Credit Score Group")
plt.ylabel("Average Profit ($)")
plt.gca().yaxis.set_major_formatter(
    ticker.FuncFormatter(lambda x, _: f'${x/1_000:.1f}K')
)
plt.tight_layout()
plt.savefig("charts/profit_by_credit_score.png", dpi=150, bbox_inches="tight")
plt.show()

# Finding: Borrowers with credit scores of 750-850 generated an average profit of $1,861.09 per loan, while borrowers below 600 caused an average loss of $5,546.27 per loan.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Question: Are loans with higher interest rates actually more profitable for the bank?

# Group loans by interest rate range
df["interest_rate_group"] = pd.cut(
    df["interest_rate"],
    bins=[0, 8, 10, 12, 14, 20],
    labels=["Below 8%", "8-10%", "10-12%", "12-14%", "Above 14%"]
)

# Calculate average profit for each interest rate group
interest_profit = (
    df.groupby("interest_rate_group", observed=False)["profit"]
    .mean()
)

print("\nBusiness Question 3:")
print("Are loans with higher interest rates actually more profitable for the bank?")
print(interest_profit)

# Create a bar chart
plt.figure(num=3, figsize=(10, 6))
sns.barplot(x=interest_profit.index, y=interest_profit.values)

plt.title("Average Bank Profit by Interest Rate")
plt.xlabel("Interest Rate Group")
plt.ylabel("Average Profit ($)")
plt.gca().yaxis.set_major_formatter(
    ticker.FuncFormatter(lambda x, _: f'${x/1_000:.1f}K')
)
plt.tight_layout()
plt.savefig("charts/profit_by_interest_rate.png", dpi=150, bbox_inches="tight")
plt.show()

# Finding: Loans below 8% interest generated an average profit of $2,178.57 per loan, while loans above 14% caused an average loss of $7,175.90 per loan.

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────

df.to_csv("data/clean_data.csv", index=False)

print("\nCleaned data saved successfully!")