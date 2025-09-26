import pyautogui
import time

# (339, 582) から (339, 360) へドラッグを繰り返す関数
def drag_repeat(num_times, interval=0.5):
    for _ in range(num_times):
        pyautogui.moveTo(339, 582)  # 初期位置に移動
        time.sleep(0.2)  # 移動後に少し待つ（オプション）
        pyautogui.dragTo(339, 360, duration=0.2)  # ドラッグして移動
        pyautogui.click(339, 360)  # ドラッグした場所でクリック
        time.sleep(interval)  # 次のドラッグまで待機

# 3回繰り返す例
drag_repeat(5)
