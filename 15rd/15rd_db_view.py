import sqlite3
conn = sqlite3.connect("school.db")
cur = conn.cursor()
cur.execute("SELECT id, name, score FROM student")
rows = cur.fetchall()  # 결과 전체를 리스트로
 
for row in rows:
    print(row)
 
conn.close()
