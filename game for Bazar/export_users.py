import sqlite3
import csv

try:
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users')
    rows = cursor.fetchall()
    
    with open('foydalanuvchilar_ruyxati.csv', 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Ism', 'Familiya', 'Telefon'])
        writer.writerows(rows)
    print("Muvaffaqiyatli!")
except Exception as e:
    print(f"Xato: {e}")
