import os
import re
import tkinter as tk
from tkinter import filedialog

def remove_trailing_numbers(file_path):
    # 디렉토리와 파일명 분리
    folder, filename = os.path.split(file_path)
    name, ext = os.path.splitext(filename)

    # 파일명 끝의 숫자 제거
    new_name = re.sub(r"\d+$", "", name)

    # 새 파일 경로
    new_file_path = os.path.join(folder, new_name + ext)

    # 이름 변경
    if new_file_path != file_path:  # 이름이 실제로 바뀌는 경우만 실행
        os.rename(file_path, new_file_path)
        print(f"{filename} → {new_name + ext} 으로 변경 완료")
    else:
        print(f"{filename} : 변경할 숫자가 없음")

def select_files_and_rename():
    # 여러 파일 선택 대화창 열기
    file_paths = filedialog.askopenfilenames(
        title="파일 선택",
        filetypes=[("모든 파일", "*.*")]
    )
    for file_path in file_paths:
        remove_trailing_numbers(file_path)

# Tkinter 윈도우 생성
root = tk.Tk()
root.withdraw()  # 기본 Tk 윈도우 숨기기

# 실행
select_files_and_rename()
