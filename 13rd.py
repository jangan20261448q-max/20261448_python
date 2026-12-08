inFp = None
inStr = ""

inFp = open("C:/Users/Admin/Documents/txt.txt", "r", encoding="utf-8")

inStr = inFp.readline()
print(inStr, end = "")

inStr = inFp.readline()
print(inStr, end = "")

inStr = inFp.readline()
print(inStr, end = "")

inFp.close()

outFp = None
outStr = ""
outFp = open("C:/Users/Admin/Documents/txt2.txt", "w", encoding="utf-8")

while True:
    outStr = input("내용 입력 : ")

    if outStr != "":
        outFp.writelines(outStr + "\n")
    else:
        break

outFp.close()

print("--- 정상적으로 파일에 씀 ---")