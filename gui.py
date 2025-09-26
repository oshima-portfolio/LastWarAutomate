import pyautogui
import tkinter as tk
from tkinter import messagebox
import time
import threading
from datetime import datetime, timedelta
import os
import sys
from automation import game_automation

# クラス: コンソール出力リダイレクタ
class TextRedirector:
    def __init__(self, widget):
        self.widget = widget

    def write(self, message):
        self.widget.insert(tk.END, message)
        self.widget.see(tk.END)

    def flush(self):
        pass  # Python 3で必要

# 現在の日付と時刻を取得する関数
def get_current_date_time():
    current_date = time.strftime("%Y-%m-%d", time.localtime())
    current_time = time.strftime("%H:%M", time.localtime())
    return current_date, current_time

# 時間を設定して実行する関数
def start_automation():
    try:
        # 設定後に入力欄とボタンを無効化
        disable_inputs()

        # 入力された日付と時間を取得（開始）
        input_start_date = entry_start_date.get()
        input_start_time = entry_start_time.get()

        # 終了日付と終了時間は格納のみ
        input_end_date = entry_end_date.get()
        input_end_time = entry_end_time.get()

        # 開始日付と時間を結合して datetime オブジェクトを作成
        start_datetime = create_datetime(input_start_date, input_start_time)
        end_datetime = create_datetime(input_end_date, input_end_time)

        # 現在の時刻を取得
        current_datetime = datetime.now()

        # 時間が過ぎている場合の処理
        if start_datetime > end_datetime:
            raise ValueError("開始時間より終了時間の方が過去になっています。再起動をお願いします。")

        # 副大統領の場合、開始時間を2分早める
        if vice_president_var.get() == 1:
            start_datetime -= timedelta(minutes=2)

        # 待機時間を計算
        wait_time = int((start_datetime - current_datetime).total_seconds())

        if wait_time <= 0:
            game_automation(end_datetime, vice_president_var.get(), priority_var.get())
        else:
            print(f"{start_datetime} まで {wait_time} 秒待機します...")
            time.sleep(wait_time)
            game_automation(end_datetime, vice_president_var.get(), priority_var.get())

        # スリープチェックが入っていたらスリープ
        handle_sleep()

        root.after(1000, root.quit)

    except ValueError as e:
        messagebox.showerror("エラー", str(e))
    except Exception as e:
        messagebox.showerror("エラー", f"予期しないエラー: {str(e)}")

# 入力欄とボタンを無効化する関数
def disable_inputs():
    entry_start_date.config(state='disabled')
    entry_start_time.config(state='disabled')
    entry_end_date.config(state='disabled')
    entry_end_time.config(state='disabled')
    button_start.config(state='disabled')
    checkbox_vice_president.config(state='disabled')
    checkbox_priority.config(state='disabled')
    checkbox_sleep.config(state='disabled')
    root.grab_set()  # ユーザーの操作を止める

# 日時文字列から datetime オブジェクトを作成
def create_datetime(date_str, time_str):
    datetime_str = f"{date_str} {time_str}"
    return datetime.strptime(datetime_str, "%Y-%m-%d %H:%M")

# スリープモードに移行する処理
def handle_sleep():
    if sleep_var.get():
        pyautogui.click(660, 15)
        time.sleep(3)
        if os.name == "nt":
            os.system("rundll32.exe powrprof.dll,SetSuspendState Sleep")
        else:
            os.system("systemctl suspend")

# ウィンドウが閉じられた際の処理
def on_closing():
    print("強制終了します...")
    root.quit()
    sys.exit()

# 時間を定期的に更新する関数
def update_time_label():
    current_date, current_time = get_current_date_time()
    label_current_date_time.config(text=f"現在時間: {current_date}  {current_time}")
    root.after(10000, update_time_label)

# 各入力フィールドにラベルとエントリーを配置
def create_labeled_entry(row, label_text, entry_var, default_value, entry_width=20):
    label = tk.Label(frame, text=label_text, font=("Arial", 12), bg="#f0f0f0", fg="#333333")
    label.grid(row=row, column=0, pady=5, sticky="w")
    
    entry = tk.Entry(frame, width=entry_width, font=("Arial", 14), bd=2, relief="solid", fg="#333333")
    entry.insert(0, default_value)
    entry.grid(row=row, column=1, pady=5)
    
    return entry

# チェックボックスの作成
def create_checkbox(row, label_text, variable):
    label = tk.Label(frame, text=label_text, font=("Arial", 12), bg="#f0f0f0", fg="#333333")
    label.grid(row=row, column=0, pady=5, sticky="w")
    
    checkbox = tk.Checkbutton(frame, font=("Arial", 12), bg="#f0f0f0", variable=variable)
    checkbox.grid(row=row, column=1, pady=5)
    
    return checkbox

# GUIを作成
root = tk.Tk()
root.title("LastWar副大統領自動化ツール")
root.geometry("400x650")
root.config(bg="#f0f0f0")
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.geometry(f"400x450+{screen_width - 400}+{0}")
root.protocol("WM_DELETE_WINDOW", on_closing)

# フレーム作成
frame = tk.Frame(root, bg="#f0f0f0", bd=5, relief="groove")
frame.pack(padx=20, pady=20)

# 現在の時刻を表示するラベル
label_current_date_time = tk.Label(frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#333333")
label_current_date_time.grid(row=0, column=0, columnspan=2, pady=10)

# 各入力フィールド
current_date, current_time = get_current_date_time()
entry_start_date = create_labeled_entry(1, "開始日付（YYYY-MM-DD）", None, current_date)
entry_start_time = create_labeled_entry(2, "開始時間（HH:MM）", None, current_time, entry_width=10)
entry_end_date = create_labeled_entry(3, "終了日付（YYYY-MM-DD）", None, current_date)
entry_end_time = create_labeled_entry(4, "終了時間（HH:MM）", None, current_time, entry_width=10)

# チェックボックス
vice_president_var = tk.IntVar()
checkbox_vice_president = create_checkbox(5, "副大統領応募", vice_president_var)
priority_var = tk.IntVar()
checkbox_priority = create_checkbox(6, "優先モード", priority_var)
sleep_var = tk.IntVar()
checkbox_sleep = create_checkbox(8, "終了後スリープ", sleep_var)

# ログ出力用フレーム
log_frame = tk.Frame(root, bd=2, relief="groove", bg="#f0f0f0")
log_frame.pack(padx=10, pady=10, fill="both", expand=True)

# ログ出力欄
log_text = tk.Text(log_frame, height=10, width=48, font=("Courier", 10), bg="black", fg="green")
log_text.pack(fill="both", expand=True)

# 出力リダイレクト
sys.stdout = TextRedirector(log_text)

# 自動化開始ボタン
button_start = tk.Button(frame, text="自動化開始", font=("Arial", 14, "bold"), bg="#4CAF50", fg="white", relief="raised", bd=5, command=lambda: threading.Thread(target=start_automation).start())
button_start.grid(row=9, column=0, columnspan=2, pady=20, padx=10)

# 現在時間を表示
update_time_label()

# Tkinterのイベントループ開始
root.mainloop()
