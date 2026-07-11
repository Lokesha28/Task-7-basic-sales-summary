# task-7-basic-sales-summary
Get basic sales summary for a SQL in python
## 📌 Objective
The objective of this task is to connect Python with a SQLite database, execute SQL queries to analyze sales data, and visualize the results using a simple bar chart.

## 🛠️ Tools & Technologies
- Python
- SQLite (sqlite3)
- Pandas
- Matplotlib
- VS Code
## 📊 Dataset
A small SQLite database (`sales_data.db`) was created with a single `sales` table containing:
- Product
- Quantity
- Price

## 📝 SQL Query Used
```sql
SELECT product,
SUM(quantity) AS total_quantity,
SUM(quantity * price) AS revenue
FROM sales
GROUP BY product;

## 🚀 Steps Performed
1. Connected Python to the SQLite database.
2. Created the `sales` table.
3. Inserted sample sales records.
4. Executed an SQL query using `GROUP BY`.
5. Loaded query results into a Pandas DataFrame.
6. Displayed the sales summary in the terminal.
7. Created a bar chart showing revenue by product.
8. Saved the chart as `sales_chart.png`.

## 📈 Output
- Sales summary table.
- Revenue by Product bar chart.

## 🎯 Learning Outcomes
- Connected Python with SQLite.
- Executed SQL queries inside Python.
- Used Pandas to read SQL query results.
- Visualized sales data using Matplotlib.
- Understood the use of `GROUP BY` and revenue calculation

