import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to SQLite database
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Remove old data
cursor.execute("DELETE FROM sales")

# Insert sample data
data = [
    ("Laptop", 5, 50000),
    ("Mouse", 15, 500),
    ("Keyboard", 10, 1200),
    ("Laptop", 3, 50000),
    ("Mouse", 10, 500)
]

cursor.executemany("INSERT INTO sales VALUES (?, ?, ?)", data)
conn.commit()

# SQL Query
query = """
SELECT
product,
SUM(quantity) AS total_quantity,
SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""

# Read SQL result
df = pd.read_sql_query(query, conn)

# Print output
print("Sales Summary")
print(df)

# Plot chart
df.plot(kind="bar", x="product", y="revenue")

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()

plt.savefig("sales_chart.png")
plt.show()

conn.close()