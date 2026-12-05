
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

