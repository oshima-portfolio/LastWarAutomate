import pyautogui
import tkinter as tk
from tkinter import messagebox
import time
import threading
from datetime import datetime, timedelta
# 自動化処理をインポート
from automation import game_automation
import os
import sys

class TextRedirector:
    def __init__(self, widget):
        self.widget = widget

    def write(self, message):
        self.widget.insert(tk.END, message)
        self.widget.see(tk.END)

    # Python 3で必要
    def flush(self):
        pass

# 現在の時刻を取得する関数
def get_current_time():
    return time.strftime("%H:%M", time.localtime())

# 現在の日付を取得する関数
def get_current_date():
    return time.strftime("%Y-%m-%d", time.localtime())

# 時間を設定して実行する関数
def start_automation():
    try:
        # 設定後に入力欄とボタンを無効化
        entry_start_date.config(state='disabled')
        entry_start_time.config(state='disabled')
        entry_end_date.config(state='disabled')
        entry_end_time.config(state='disabled')
        button_start.config(state='disabled')
        checkbox_vice_president.config(state='disabled')
        checkbox_priority.config(state='disabled')
        checkbox_sleep.config(state='disabled')

        # 入力フィールドとボタンが無効化された後、ウィンドウを無効化してユーザーの操作を止める
        root.grab_set()

        # 入力された日付と時間を取得（開始）
        input_start_date = entry_start_date.get()
        input_start_time = entry_start_time.get()

        # 終了日付と終了時間は格納のみ
        input_end_date = entry_end_date.get()
        input_end_time = entry_end_time.get()

        # 開始日付と時間を結合して datetime オブジェクトを作成
        start_datetime_str = f"{input_start_date} {input_start_time}"
        start_datetime = datetime.strptime(start_datetime_str, "%Y-%m-%d %H:%M")

        # 終了日付と時間を結合して datetime オブジェクトを作成
        end_datetime_str = f"{input_end_date} {input_end_time}"
        end_datetime = datetime.strptime(end_datetime_str, "%Y-%m-%d %H:%M")

        # 現在の時刻を取得
        current_datetime = datetime.now()
        print('現在時間:', current_datetime)
        print('設定開始時間:', start_datetime)
        print('設定終了時間:', end_datetime)

        if start_datetime > end_datetime:
            messagebox.showerror("エラー", "開始時間より終了時間の方が過去になっています。再起動をお願いします。")
            sys.exit()

        if vice_president_var.get() == 1:
            # 副大統領を応募の場合開始時間までの待機時間はマイナス2分
            print("副大統領を応募処理が入っている為、設定の2分前に副大統領を応募します。")
            start_datetime = start_datetime + timedelta(minutes=-2)
        else:
            start_datetime = start_datetime

        #待機時間を計算
        wait_time = int((start_datetime - current_datetime).total_seconds())

        if wait_time <= 0:
            # 目標開始時刻が即時実行の場合
            print(f"{input_start_date} {input_start_time} が過ぎています。即時実行します！")
            game_automation(end_datetime, vice_president_var.get(), priority_var.get())
        else:
            # タイマーをセットして処理を遅延
            print(f"{start_datetime} まで {wait_time} 秒待機します...")
            time.sleep(wait_time)
            # 時間が来たらゲーム自動化処理を開始
            game_automation(end_datetime, vice_president_var.get(), priority_var.get())


        # 処理が完了したらウィンドウを閉じる
        root.after(1000, root.quit)  # 1秒後にウィンドウを閉じる

        # スリープチェックが入っていたらスリープ
        if sleep_var.get():
            pyautogui.click(660, 15)
            time.sleep(3)
            print("スリープモードに移行します...")
            if os.name == "nt":  # Windows
                os.system("rundll32.exe powrprof.dll,SetSuspendState Sleep")
            else:  # Linux, macOS
                os.system("systemctl suspend")

    except ValueError:
        messagebox.showerror("エラー", "日付または時間の形式が正しくありません。再起動をお願いします。")

# ウィンドウが閉じられた際の処理を強制終了にする
def on_closing():
    print("強制終了します...")
    root.quit()
    sys.exit()

# GUIを作成
root = tk.Tk()
root.title("LastWar副大統領自動化ツール")
# ウィンドウサイズを指定
root.geometry("400x650")  
# 背景色を変更
root.config(bg="#f0f0f0")

# ウィンドウが右側にスナップするように設定
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
# ウィンドウを右上に配置
root.geometry(f"400x450+{screen_width - 400}+{0}")

# ウィンドウが閉じられた際に強制終了
root.protocol("WM_DELETE_WINDOW", on_closing)

# フレームを使ってレイアウトを整理
# フレームにボーダーを追加
frame = tk.Frame(root, bg="#f0f0f0", bd=5, relief="groove")
frame.pack(padx=20, pady=20)

# 現在の日付と時刻を表示するラベル
# 現在の日付を取得
current_date = get_current_date()
 # 現在の時刻を取得
current_time = get_current_time()
label_current_date_time = tk.Label(frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#333333")
label_current_date_time.grid(row=0, column=0, columnspan=2, pady=10)

# 現在時間取得
def update_time_label():
    # 日付
    current_date = time.strftime("%Y-%m-%d") 
    # 時間（分まで）
    current_time = time.strftime("%H:%M")
    label_current_date_time.config(text=f"現在時間: {current_date}  {current_time}")
    # 10秒ごとに更新（1秒ごとでもOKだけど負荷を軽く）
    root.after(10000, update_time_label)

# 各入力フィールドにラベルとエントリーを配置
def create_labeled_entry(row, label_text, entry_var, default_value, entry_width=20):
    label = tk.Label(frame, text=label_text, font=("Arial", 12), bg="#f0f0f0", fg="#333333")
    label.grid(row=row, column=0, pady=5, sticky="w")
    
    entry = tk.Entry(frame, width=entry_width, font=("Arial", 14), bd=2, relief="solid", fg="#333333")
    entry.insert(0, default_value)
    entry.grid(row=row, column=1, pady=5)
    
    return entry

entry_start_date = create_labeled_entry(1, "開始日付（YYYY-MM-DD）", None, current_date)
entry_start_time = create_labeled_entry(2, "開始時間（HH:MM）", None, current_time, entry_width=10)
entry_end_date = create_labeled_entry(3, "終了日付（YYYY-MM-DD）", None, current_date)
entry_end_time = create_labeled_entry(4, "終了時間（HH:MM）", None, current_time, entry_width=10)

# チェックボックスの作成関数
def create_checkbox(row, label_text, variable):
    label = tk.Label(frame, text=label_text, font=("Arial", 12), bg="#f0f0f0", fg="#333333")
    label.grid(row=row, column=0, pady=5, sticky="w")
    
    checkbox = tk.Checkbutton(frame, font=("Arial", 12), bg="#f0f0f0", variable=variable)
    checkbox.grid(row=row, column=1, pady=5)
    
    return checkbox

vice_president_var = tk.IntVar()
checkbox_vice_president = create_checkbox(5, "副大統領応募", vice_president_var)
priority_var = tk.IntVar()
checkbox_priority = create_checkbox(6, "優先モード", priority_var)
sleep_var = tk.IntVar()
checkbox_sleep = create_checkbox(8, "終了後スリープ", sleep_var)

# ログ用の外枠（ログ自体を囲む枠）
log_frame = tk.Frame(root, bd=2, relief="groove", bg="#f0f0f0")
log_frame.pack(padx=10, pady=10, fill="both", expand=True)

# ログ出力欄の追加
log_text = tk.Text(log_frame, height=10, width=48, font=("Courier", 10), bg="black", fg="green")
log_text.pack(fill="both", expand=True)

# 出力リダイレクト
sys.stdout = TextRedirector(log_text)

# 自動化開始ボタン
button_start = tk.Button(frame, text="自動化開始", font=("Arial", 14, "bold"), bg="#4CAF50", fg="white", relief="raised", bd=5, command=lambda: threading.Thread(target=start_automation).start())
button_start.grid(row=9, column=0, columnspan=2, pady=20, padx=10)

#現在時間を表示
update_time_label()
# Tkinterのイベントループ開始
root.mainloop()
