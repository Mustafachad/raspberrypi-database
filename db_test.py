import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    host="localhost",
    database="mydb",
    user="mus",
    password=os.getenv("DB_PASSWORD")
)
cur = conn.cursor()
# Insert a new row
name = input("Enter a name to insert: ")
cur.execute("INSERT INTO test (name) VALUES (%s)", (name,))
conn.commit()
# Read all rows
cur.execute("SELECT * FROM test")
rows = cur.fetchall()
print("\nAll rows in database:")
for row in rows:
    print(row)
cur.close()
conn.close()