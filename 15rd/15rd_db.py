
import sqlite3

# 데이터베이스 연결
conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    score INTEGER,
    address TEXT
)
""")

conn.commit()  # 변경 내용을 파일에 확정 저장
conn.close()   