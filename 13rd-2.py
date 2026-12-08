
## 변수 선언 부분 ##
inFp, outFp = None, None  # 입력 파일과 출력 파일 객체 초기화
inStr, outStr = "", ""    # 입력 문자열과 변환 문자열 초기화
i = 0                     # 문자 위치를 나타내는 인덱스
secu = 0                  # 암호화 및 해석에 사용할 이동 값

## 메인 코드 부분 ##
secuYN = input("1. 암호화 2. 암호 해석 중 선택 : ")  # 작업 선택
inFname = input("입력 파일명을 입력하세요 : ")  # 원본 파일명 입력
outFname = input("출력 파일명을 입력하세요 : ")  # 결과 파일명 입력

if secuYN == "1":  # 암호화 선택
    secu = 100  # 문자 코드에 100 더하기
elif secuYN == "2":  # 암호 해석 선택
    secu = -100  # 문자 코드에서 100 빼기

inFp = open(inFname, 'r', encoding='utf-8')  # 원본 파일 열기
outFp = open(outFname, 'w', encoding='utf-8')  # 결과 파일 열기

while True:  # 파일을 한 줄씩 반복해서 읽기
    inStr = inFp.readline()  # 한 줄 읽기

    if not inStr:  # 파일 끝에 도달하면
        break  # 반복문 종료

    outStr = ""  # 변환 문자열 초기화

    for i in range(0, len(inStr)):  # 한 줄의 글자 수만큼 반복
        ch = inStr[i]  # 한 글자 가져오기
        chNum = ord(ch)  # 문자를 숫자로 변환
        chNum = chNum + secu  # 숫자에 이동 값 적용
        ch2 = chr(chNum)  # 숫자를 문자로 변환
        outStr = outStr + ch2  # 변환한 문자 이어 붙이기

    outFp.write(outStr)  # 변환한 문자열 파일에 저장

outFp.close()  # 출력 파일 닫기
inFp.close()  # 입력 파일 닫기

print('%s --> %s 변환 완료' % (inFname, outFname))  # 완료 메시지
