import pyodbc
from werkzeug.security import check_password_hash

conn_str = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=DESKTOP-PE2SEMV\\SQLEXPRESS;DATABASE=Toanle;Trusted_Connection=yes"
conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

# Xem column type cua bang users
cursor.execute("""
SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH 
FROM INFORMATION_SCHEMA.COLUMNS 
WHERE TABLE_NAME='users' 
ORDER BY ORDINAL_POSITION
""")
print("=== Schema bang users ===")
for row in cursor.fetchall():
    print(f"  {row[0]:25} | {row[1]:20} | max_len={row[2]}")

print()

# Lay hash day du cho tat ca users
cursor.execute("SELECT id, email, password_hash FROM users")
rows = cursor.fetchall()
print("=== Users ===")
for row in rows:
    h = str(row[2])
    print(f"  ID={row[0]} | {row[1]}")
    print(f"  hash_len={len(h)}")
    print(f"  full_hash=[{h}]")
    print()

conn.close()
