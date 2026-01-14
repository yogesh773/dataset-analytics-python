import pandas as pd

# Load Excel file
df = pd.read_excel("data/OnlineRetail.xlsx")

# Use only first 30k rows
df = df.head(30000)

print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Missing values
print("\nMissing values:")
print(df.isnull().sum())

# Remove cancelled invoices
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Create total price
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

# Top 5 countries by sales
print("\nTop 5 countries by sales:")
print(df.groupby("Country")["TotalPrice"].sum().sort_values(ascending=False).head())

# Top 5 products by quantity sold
print("\nTop 5 products by quantity sold:")
print(df.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head())
