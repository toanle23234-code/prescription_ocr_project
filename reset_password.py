"""
Script reset password truc tiep cho user trong SQL Server.
Chay: python reset_password.py
"""
import pyodbc
from werkzeug.security import generate_password_hash, check_password_hash

CONN_STR = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=DESKTOP-PE2SEMV\\SQLEXPRESS;DATABASE=Toanle;Trusted_Connection=yes"

conn = pyodbc.connect(CONN_STR)
cursor = conn.cursor()

cursor.execute("SELECT id, email, fullname FROM users ORDER BY id")
users = cursor.fetchall()

print("=== Danh sach users hien tai ===")
for u in users:
    print(f"  [{u[0]}] {u[2]} <{u[1]}>")

print()
email_input = input("Nhap email can reset password (Enter de dung toanle23234@gmail.com): ").strip()
if not email_input:
    email_input = "toanle23234@gmail.com"

cursor.execute("SELECT id, email, fullname FROM users WHERE LOWER(email) = ?", (email_input.lower(),))
target = cursor.fetchone()
if not target:
    print(f"Khong tim thay user: {email_input}")
    conn.close()
    exit(1)

print(f"\nUser tim thay: [{target[0]}] {target[2]} <{target[1]}>")

new_password = input("Nhap mat khau moi (Enter de dung 'ToanTest@2026'): ").strip()
if not new_password:
    new_password = "ToanTest@2026"

new_hash = generate_password_hash(new_password)
cursor.execute("UPDATE users SET password_hash = ? WHERE id = ?", (new_hash, target[0]))
conn.commit()
conn.close()

print(f"\n>>> Da reset password cho '{target[1]}' thanh: {new_password}")
print(f"    Hash moi: {new_hash[:40]}...")
print()

# Verify
conn2 = pyodbc.connect(CONN_STR)
cur2 = conn2.cursor()
cur2.execute("SELECT password_hash FROM users WHERE id = ?", (target[0],))
row = cur2.fetchone()
conn2.close()

stored = str(row[0])
ok = check_password_hash(stored, new_password)
print(f"Kiem tra lai: check_password_hash => {ok}")
if ok:
    print(">>> THANH CONG! Hay dang nhap lai voi mat khau moi.")
else:
    print(">>> LOI: Hash khong khop sau khi reset!")
