
# ISM2411 Lab 14 - Clean a Messy Sales CSV
# Ananya Potdar

# Self-Assessment Questions

# 1. Filling missing values feels the most ambiguous to me
# because replacing missing values with an average may not
# accurately represent the original data. I would want to
# know why the values were missing before making a decision.

# 2. My comments explain why I made each cleaning decision
# so that someone unfamiliar with the dataset can understand
# my reasoning.

# 3. I did not expect the dataset to contain quantities as
# high as 9999. This shows how incorrect entries can affect
# the average and make business performance misleading.

import pandas as pd

# Exercise 1
df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Data quality issues:
# Unit Price contains currency symbols and is stored as text.
# Order Date contains inconsistent date formats.
# Essential identifiers contain missing values.

# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

# Exercise 3
print("Shape before cleaning:", df.shape)

# Missing identifiers are dropped because these orders
# cannot be properly identified or assigned to a date.
df = df.dropna(subset=["order_id", "order_date"])

# Missing numeric values are filled with the mean to
# preserve records that still contain useful information.
for col in df.select_dtypes(include="number").columns:
    if col not in ["order_id", "customer_id"]:
        df[col] = df[col].fillna(df[col].mean())

print("Shape after cleaning:", df.shape)
print(df.isnull().sum())

# Exercise 4
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("Invalid dates:", df["order_date"].isnull().sum())

df["unit_price"] = (
    df["unit_price"].astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Fill missing prices with the mean after converting
# prices to a numeric type.
df["unit_price"] = df["unit_price"].fillna(
    df["unit_price"].mean()
)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)

# Exercise 5
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# Exercise 6
print(df.describe())

# Negative revenue may represent returned products.
# These values should remain because returns affect
# the actual revenue earned by the business.

# A quantity of 9999 is unusually high and represents
# a placeholder rather than an actual customer order.
# These rows are removed to avoid misleading results.

df = df[df["quantity_sold"] != 9999]

# Exercise 7
df.to_csv("data/clean_sales.csv", index=False)

cleaned = pd.read_csv("data/clean_sales.csv")
cleaned.info()

cleaned = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

cleaned.info()

print("Final shape:", cleaned.shape)
