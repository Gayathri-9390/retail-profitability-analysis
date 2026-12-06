
import sqlite3
from pathlib import Path

# Connect to existing database
conn = sqlite3.connect("superstore.db")
cursor = conn.cursor()

# Read original SQL file
sql_file = Path("sql/analysis.sql")
sql_script = sql_file.read_text(encoding="utf-8")

# Execute each original SQL query
queries = [
    q.strip()
    for q in sql_script.split(";")
    if q.strip() and "SELECT" in q.upper()
]

for i, query in enumerate(queries, start=1):
    print("\n" + "=" * 60)
    print(f"QUERY {i} RESULTS")
    print("=" * 60)

    cursor.execute(query)

    columns = [col[0] for col in cursor.description]
    print(" | ".join(columns))

    for row in cursor.fetchall():
        print(" | ".join(str(value) for value in row))

conn.close()

print("\nAll SQL queries executed successfully!")
