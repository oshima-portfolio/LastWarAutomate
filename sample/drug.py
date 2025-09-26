import pyautogui
import time

# スタート位置を固定
start_x = 334
start_y = 164

# ドラッグの長さ（縦方向に動かす距離）
drag_height = 1000

# 繰り返し回数（ドラッグを何回繰り返すか）
repeat_count = 20

# 少し待ってスタート
time.sleep(0.5)

# 同じ場所から繰り返しドラッグ
for _ in range(repeat_count):
    pyautogui.moveTo(start_x, start_y)
    pyautogui.mouseDown()
    pyautogui.moveTo(start_x, start_y + drag_height, duration=0.2)
    # 例えば、2秒後に放す
    time.sleep(0.3)  # 2秒待って
    pyautogui.mouseUp()  # クリックを放す
    time.sleep(0.1)  # 少し待って次のドラッグへ
