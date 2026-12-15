
import sqlite3

# 데이터베이스 연결
conn = sqlite3.connect("school.db")
cur = conn.cursor()

sql = "INSERT INTO student (name, score,adress) VALUES (?, ?)"
cur.execute(sql, ("김하늘", 85, "고양시"))

students = [
    ("이바다", 92,  "화성시"), 
    ("박구름", 78,  "수원시"),
    ("이강산", 66, "서울시"),
    ("저하늘", 58, "오산시")
]
conn.commit()
conn.close()

print("학생 데이터 추가 완료!")