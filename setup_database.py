
import pandas as pd
import sqlite3

# Load the original dataset
df = pd.read_csv("data/superstore.csv")

# Apply the original project's cleaning rule
df = df.dropna(subset=["Sales"]).copy()

# Convert numeric columns
for col in ["Sales", "Quantity", "Discount", "Profit"]:
    df[col] = pd.to_numeric(df[col], errors="raise")

# Create SQLite database and orders table
conn = sqlite3.connect("superstore.db")

df.to_sql("orders", conn, if_exists="replace", index=False)

print("Database created successfully!")
print("Table: orders")
print("Records loaded:", len(df))

conn.close()
