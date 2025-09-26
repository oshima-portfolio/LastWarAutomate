import tkinter as tk
from tkinter import messagebox
import time
import threading
from datetime import datetime, timedelta
from automation import game_automation  # 自動化処理をインポート

# 現在の時刻を取得する関数
def get_current_time():
    return time.strftime("%H:%M", time.localtime())

# 現在の日付を取得する関数
def get_current_date():
    return time.strftime("%Y-%m-%d", time.localtime())

# 時間を設定して実行する関数
def start_automation():
    try:
        # 入力された日付と時間を取得
        input_date = entry_date.get()
        input_time = entry_time.get()
        
        # 日付と時間を結合して datetime オブジェクトを作成
        target_datetime_str = f"{input_date} {input_time}"
        target_datetime = datetime.strptime(target_datetime_str, "%Y-%m-%d %H:%M")

        # 現在の時刻を取得
        current_datetime = datetime.now()
        print('現在時間:',current_datetime)
        print('設定時間:',target_datetime)
        target_datetime = target_datetime + timedelta(minutes=-2)
        print('再設定時間:',target_datetime)


        # 目標時刻が過ぎている場合、翌日に設定
        '''if target_datetime < current_datetime:
            target_datetime = target_datetime + timedelta(days=1)
            print('再設定時間:',target_datetime)'''

        # 目標の時刻までの待機時間を計算
        wait_time = (target_datetime - current_datetime).total_seconds()

        if wait_time <= 0:
            # 目標時刻が即時実行の場合
            print(f"{input_date} {input_time} が過ぎています。即時実行します！")
            game_automation()
        else:
            # タイマーをセットして処理を遅延
            print(f"{input_date} {input_time} まで {wait_time} 秒待機します...")
            time.sleep(wait_time)
            # 時間が来たらゲーム自動化処理を開始
            game_automation()

    except ValueError:
        messagebox.showerror("エラー", "日付または時間の形式が正しくありません。例: 2025-04-05 14:30")

# GUIを作成
root = tk.Tk()
root.title("ゲーム自動化タイマー")
root.geometry("400x350")  # ウィンドウサイズを指定
root.config(bg="#f0f0f0")  # 背景色を変更

# 現在の日付と時刻を表示するラベル
current_date = get_current_date()  # 現在の日付を取得
current_time = get_current_time()  # 現在の時刻を取得
label_current_date_time = tk.Label(root, text=f"実行基準時間: {current_date}  {current_time}", font=("Arial", 12), bg="#f0f0f0")
label_current_date_time.pack(pady=20)

# 日付設定のラベル
label_date = tk.Label(root, text="自動化を実行する日付（YYYY-MM-DD）", font=("Arial", 12), bg="#f0f0f0")
label_date.pack(pady=10)

# 日付を入力するためのエントリーボックス
entry_date = tk.Entry(root, width=15, font=("Arial", 14))
entry_date.insert(0, current_date)  # 現在の日付を初期値として設定
entry_date.pack(pady=10)

# 時間設定のラベル
label_time = tk.Label(root, text="自動化を実行する時間（HH:MM）", font=("Arial", 12), bg="#f0f0f0")
label_time.pack(pady=10)

# 時間を入力するためのエントリーボックス
entry_time = tk.Entry(root, width=10, font=("Arial", 14))
entry_time.insert(0, current_time)  # 現在の時刻を初期値として設定
entry_time.pack(pady=10)

# 実行ボタン
button_start = tk.Button(root, text="自動化開始", command=lambda: threading.Thread(target=start_automation).start(),
                         font=("Arial", 12), bg="#4CAF50", fg="white", width=20, height=2, bd=0, relief="flat")
button_start.pack(pady=20)

# ウィンドウのメインループを開始
root.mainloop()
