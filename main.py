import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
conn = sqlite3.connect("sales_data.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS sales (
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")
conn.execute("DELETE FROM sales")

data = [
    ('Pen', 10, 5),
    ('Book', 5, 50),
    ('Pen', 8, 5),
    ('Pencil', 20, 2),
    ('Book', 3, 50)
]

conn.executemany("INSERT INTO sales VALUES (?, ?, ?)", data)
conn.commit()
query = """
SELECT product,
       SUM(quantity) AS total_qty,
       SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""
df = pd.read_sql_query(query, conn)
print("Sales Summary:")
print(df)
df.plot(kind='bar', x='product', y='revenue')
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("sales_chart.png")
plt.show()
conn.close()