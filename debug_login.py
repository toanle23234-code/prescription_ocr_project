import pyodbc
from werkzeug.security import check_password_hash

conn_str = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=DESKTOP-PE2SEMV\\SQLEXPRESS;DATABASE=Toanle;Trusted_Connection=yes"
conn = pyodbc.connect(conn_str)
cur = conn.cursor()
cur.execute("SELECT id, fullname, password_hash, role, avatar_url FROM users WHERE lower(email) = ?", ("toanle23234@gmail.com",))
user = cur.fetchone()
conn.close()

if user:
    print("Found user:", user[0], user[1])
    h = str(user[2])
    print("hash_prefix:", h[:50])
    print("hash_type:", type(user[2]))
    test_passwords = ["test", "12345678", "toanle", "Toanle123", "password", "admin"]
    for pwd in test_passwords:
        r = check_password_hash(h, pwd)
        print(f"  pwd='{pwd}' => {r}")
else:
    print("NOT FOUND in SQL Server")
