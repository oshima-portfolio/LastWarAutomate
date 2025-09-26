import pyautogui
import tkinter as tk
from tkinter import messagebox
import time
import threading
from datetime import datetime, timedelta
import os
import sys
from automation import game_automation


class TextRedirector:
    # コンソール出力リダイレクタ
    def __init__(self, widget):
        self.widget = widget

    def write(self, message):
        self.widget.insert(tk.END, message)
        self.widget.see(tk.END)

    def flush(self):
        pass


def get_current_date_time():
    # 現在の日付と時刻を取得する関数
    return time.strftime("%Y-%m-%d", time.localtime()), time.strftime("%H:%M", time.localtime())


def start_automation():
    # 指定された開始日時に従って自動化を開始
    try:
        disable_inputs()  # 入力欄とボタンを無効化
        start_datetime, end_datetime = get_start_end_datetimes()  # 開始日時と終了日時を取得
        current_datetime = datetime.now()  # 現在の日時を取得

        if start_datetime > end_datetime:
            raise ValueError("開始時間より終了時間の方が過去になっています。再起動をお願いします。")

        if vice_president_var.get() == 1:  # 副大統領応募の場合、開始時間を2分早める
            start_datetime -= timedelta(minutes=2)

        wait_time = max(int((start_datetime - current_datetime).total_seconds()), 0)  # 待機時間を計算

        if wait_time > 0:
            print(f"{start_datetime} まで {wait_time} 秒待機します...")
            time.sleep(wait_time)

        game_automation(end_datetime, vice_president_var.get(), priority_var.get())  # 自動化処理開始
        handle_sleep()  # スリープ処理
        root.after(1000, root.quit)  # アプリケーション終了

    except ValueError as e:
        messagebox.showerror("エラー", str(e))  # エラーメッセージ表示
    except Exception as e:
        messagebox.showerror("エラー", f"予期しないエラー: {str(e)}")  # 予期しないエラー表示


def get_start_end_datetimes():
    # 開始日時と終了日時を取得する関数
    start_datetime = create_datetime(entry_start_date.get(), entry_start_time.get())  # 開始日時作成
    end_datetime = create_datetime(entry_end_date.get(), entry_end_time.get())  # 終了日時作成
    return start_datetime, end_datetime


def disable_inputs():
    # 入力欄とボタンを無効化
    for widget in [entry_start_date, entry_start_time, entry_end_date, entry_end_time,
                   button_start, checkbox_vice_president, checkbox_priority, checkbox_sleep]:
        widget.config(state='disabled')  # 各ウィジェットを無効化
    root.grab_set()  # ユーザーの操作を止める


def create_datetime(date_str, time_str):
    # 日時文字列から datetime オブジェクトを作成
    return datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")


def handle_sleep():
    # スリープモードに移行
    if sleep_var.get():  # スリープチェックボックスがオンの場合
        pyautogui.click(660, 15)  # スリープボタンをクリック
        time.sleep(3)
        # OSに応じてスリープ処理を実行
        os.system("rundll32.exe powrprof.dll,SetSuspendState Sleep" if os.name == "nt" else "systemctl suspend")


def on_closing():
    # ウィンドウが閉じられた際の処理
    print("強制終了します...")
    root.quit()  # アプリケーション終了
    sys.exit()  # プログラム終了


def update_time_label():
    # 時間を定期的に更新
    current_date, current_time = get_current_date_time()  # 現在の日付と時刻を取得
    label_current_date_time.config(text=f"現在時間: {current_date}  {current_time}")  # ラベル更新
    root.after(10000, update_time_label)  # 10秒後に再度更新


def create_labeled_entry(row, label_text, default_value, entry_width=20):
    # ラベルとエントリーを配置
    label = tk.Label(frame, text=label_text, font=("Arial", 12), bg="#f0f0f0", fg="#333333")
    label.grid(row=row, column=0, pady=5, sticky="w")  # ラベル配置
    entry = tk.Entry(frame, width=entry_width, font=("Arial", 14), bd=2, relief="solid", fg="#333333")
    entry.insert(0, default_value)  # デフォルト値を設定
    entry.grid(row=row, column=1, pady=5)  # エントリー配置
    return entry


def create_checkbox(row, label_text, variable):
    # チェックボックスの作成
    label = tk.Label(frame, text=label_text, font=("Arial", 12), bg="#f0f0f0", fg="#333333")
    label.grid(row=row, column=0, pady=5, sticky="w")  # ラベル配置
    checkbox = tk.Checkbutton(frame, font=("Arial", 12), bg="#f0f0f0", variable=variable)
    checkbox.grid(row=row, column=1, pady=5)  # チェックボックス配置
    return checkbox


# GUI初期化
root = tk.Tk()
root.title("LastWar副大統領自動化ツール")  # ウィンドウタイトル
root.geometry("400x650")  # ウィンドウサイズ設定
root.config(bg="#f0f0f0")  # 背景色設定
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.geometry(f"400x450+{screen_width - 400}+{0}")  # 画面右上にウィンドウを表示
root.protocol("WM_DELETE_WINDOW", on_closing)  # ウィンドウを閉じる際の処理

# フレーム作成
frame = tk.Frame(root, bg="#f0f0f0", bd=5, relief="groove")
frame.pack(padx=20, pady=20)

# 時刻表示ラベル
label_current_date_time = tk.Label(frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#333333")
label_current_date_time.grid(row=0, column=0, columnspan=2, pady=10)

# 入力フィールド設定
current_date, current_time = get_current_date_time()
entry_start_date = create_labeled_entry(1, "開始日付（YYYY-MM-DD）", current_date)
entry_start_time = create_labeled_entry(2, "開始時間（HH:MM）", current_time, entry_width=10)
entry_end_date = create_labeled_entry(3, "終了日付（YYYY-MM-DD）", current_date)
entry_end_time = create_labeled_entry(4, "終了時間（HH:MM）", current_time, entry_width=10)

# チェックボックス設定
vice_president_var = tk.IntVar()
checkbox_vice_president = create_checkbox(5, "副大統領応募", vice_president_var)
priority_var = tk.IntVar()
checkbox_priority = create_checkbox(6, "優先モード", priority_var)
sleep_var = tk.IntVar()
checkbox_sleep = create_checkbox(8, "終了後スリープ", sleep_var)

# ログフレーム作成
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

# 時刻更新
update_time_label()

# Tkinterイベントループ開始
root.mainloop()
