"""
Script test truc tiep: lay hash tu DB va kiem tra password.
Nhap password khi duoc hoi.
"""
import pyodbc
import sys
from werkzeug.security import check_password_hash, generate_password_hash

conn_str = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=DESKTOP-PE2SEMV\\SQLEXPRESS;DATABASE=Toanle;Trusted_Connection=yes"
conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

cursor.execute("SELECT id, email, password_hash FROM users ORDER BY id")
users = cursor.fetchall()
conn.close()

print("=== Danh sach users ===")
for u in users:
    print(f"  [{u[0]}] {u[1]}")

print()
try:
    uid = int(input("Nhap ID user can kiem tra (VD: 15): ").strip())
except Exception:
    uid = 15

target = None
for u in users:
    if u[0] == uid:
        target = u
        break

if not target:
    print(f"Khong tim thay user ID={uid}")
    sys.exit(1)

print(f"\nUser: {target[1]}")
h = str(target[2])
print(f"Hash (162 ky tu): {h[:30]}...{h[-10:]}")

print()
pwd = input("Nhap mat khau can kiem tra: ")

result = check_password_hash(h, pwd)
print()
if result:
    print(">>> KET QUA: DUNG - mat khau khop voi hash trong DB!")
else:
    print(">>> KET QUA: SAI - mat khau KHONG khop voi hash trong DB.")
    print()
    # Thu them neu co dau cach
    pwd_stripped = pwd.strip()
    if pwd_stripped != pwd:
        r2 = check_password_hash(h, pwd_stripped)
        print(f"  Thu sau khi strip(): {r2}")
    else:
        print("  (Password khong co khoang trang thua)")

print()
print("--- Thong tin debug ---")
print(f"  Werkzeug hash method: {h.split(':')[0]}")
print(f"  Hash length: {len(h)}")
