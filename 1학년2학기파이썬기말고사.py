import tkinter as tk                  #tkinter 모듈 불러오기
from tkinter import messagebox        #경고창 모듈 불러오기

MAX_TASKS = 10                        #최대 할일 개수
MAX_LENGTH = 20                       #최대 글자 수
tasks = []                            #할일 목록 초기화
done = []                             #완료 상태 목록 초기화

def clean_text(text):                 #공백 제거 함수 정의
    return text.strip()               #앞뒤 공백 제거

def add_task():                       #할일 추가 함수 정의
    text = clean_text(entry.get())    #입력값 가져오기
    if text == "":                    #빈 입력 확인
        messagebox.showwarning("경고", "할 일을 입력하세요.") #경고창 표시
        return                        #함수 종료
    if len(text) > MAX_LENGTH:        #글자 수 확인
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.") #글자 수 경고 안내
        return                        #함수 종료
    if len(tasks) >= MAX_TASKS:       #최대 개수 확인
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.") #개수 경고 안내
        return                        #함수 종료
    if text in tasks:                 #중복 항목 확인
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.") #중복 경고 안내
        return                        #함수 종료
    tasks.append(text)                #할일 추가
    done.append(False)                #미완료 상태 저장
    entry.delete(0, tk.END)           #입력창 비우기
    refresh_list()                    #목록 갱신

def toggle_done():                    #완료 상태 변경 함수
    selected = listbox.curselection() #선택 항목 가져오기
    if not selected:                  #선택 여부 체크
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.") #경고창 표시
        return                        #함수 종료
    index = selected[0]               #선택 번호 저장
    done[index] = not done[index]     #완료 상태 반전
    refresh_list()                    #목록 갱신

def delete_task():                    #삭제 함수 정의
    selected = listbox.curselection() #선택 항목 가져오기
    if not selected:                  #선택 여부 체크
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.") #경고창 표시
        return                        #함수 종료
    index = selected[0]               #선택 번호 저장
    del tasks[index]                  #할일 처리
    del done[index]                   #완료 상태 처리
    refresh_list()                    #목록 갱신

def clear_done():                     #완료 항목 삭제 함수
    i = len(tasks) - 1                #마지막 인덱스 설정
    while i >= 0:                     #역순 반복 조건
        if done[i]:                   #완료 여부 확인
            del tasks[i]              #완료 항목 처리
            del done[i]               #완료 상태 처리
        i -= 1                        #인덱스 감소
    refresh_list()                    #목록 갱신

def count_done():                     #완료 개수 함수
    return done.count(True)           #완료 개수 반환

def count_pending():                  #미완료 개수 함수
    return len(tasks) - count_done()  #미완료 개수 반환

def refresh_list():                   #목록 갱신 함수
    listbox.delete(0, tk.END)         #기존 목록 비우기
    done_count = count_done()         #완료 개수 계산
    for i, task in enumerate(tasks):  #목록 반복문
        mark = "[v]" if done[i] else "[ ]" #완료 표시 결정
        listbox.insert(tk.END, f"{mark} {task}") #목록에 추가
    rate = done_count / len(tasks) * 100 if tasks else 0 #달성률 계산
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 " #상태 표시
                       f"/ 미완료 {count_pending()}개 / 달성률 {rate:.0f}%")

root = tk.Tk()                        #메인 창 생성
root.title("할 일 관리 프로그램")     #창 제목 설정
root.geometry("380x440")              #창 크기 설정

title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold")) #제목 생성
title_label.pack(pady=8)              # 제목 배치

entry = tk.Entry(root, width=30, font=("맑은 고딕", 11)) #입력창 생성
entry.pack(pady=4)                    #입력창 배치
entry.bind("<Return>", lambda event: add_task()) #'Enter' 키 연결

button_frame = tk.Frame(root)         #버튼 프레임 생성
button_frame.pack(pady=4)             #버튼 프레임 배치
tk.Button(button_frame, text="추가", width=8, #추가 버튼 생성
          command=add_task).grid(row=0, column=0, padx=3) #버튼 배치
tk.Button(button_frame, text="완료 표시", width=8, #완료 버튼 생성
          command=toggle_done).grid(row=0, column=1, padx=3) #버튼 배치
tk.Button(button_frame, text="삭제", width=8, #삭제 버튼 생성
          command=delete_task).grid(row=0, column=2, padx=3) #버튼 배치
tk.Button(button_frame, text="완료 항목 지우기", width=18, #완료 삭제 버튼 생성
          command=clear_done).grid(row=1, column=0, #버튼 배치
                                   columnspan=3, pady=4)

listbox = tk.Listbox(root, width=40, height=12, #목록창 생성
                     font=("맑은 고딕", 11))
listbox.pack(pady=6)                  #목록창 배치

status = tk.Label(root, text="", font=("맑은 고딕", 10)) # 상태 라벨 생성
status.pack(pady=4)                   #상태 라벨 배치

refresh_list()                        #초기 목록 갱신
root.mainloop()                       #프로그램 실행