import sqlite3

conn = sqlite3.connect("database/invoice_fraud.db")

cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

tables = cursor.fetchall()

print("=" * 50)
print("DATABASE TABLES")
print("=" * 50)

for table in tables:
    print(table[0])

conn.close()
import sqlite3

conn = sqlite3.connect("database/invoice_fraud.db")

cursor = conn.cursor()

print("=" * 60)
print("TOP 10 INVOICES")
print("=" * 60)

cursor.execute("""
SELECT Invoice_ID,
       Invoice_Amount,
       Tax,
       Discount
FROM invoices
LIMIT 10
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()