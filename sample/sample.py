import pyautogui
import cv2
import numpy as np
import time
import os  # os モジュールをインポート

def game_automation():
    # 実行ファイルのパスを取得
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 相対パスから絶対パスに変換
    target_image = os.path.join(current_dir, 'screenshots', 'start.png')

    # ここにゲーム自動化の処理を追加
    print("ゲーム自動化処理開始！")

    #建造大臣へ入る
    pyautogui.click(226, 508)
    # 1秒待機
    time.sleep(1)

    # 指定した画像が画面上にあるか探す
    position = pyautogui.locateOnScreen(target_image, confidence=0.95)

    if position:
        # 画像の中央座標を取得
        x, y = pyautogui.center(position)
    
        # マウスを移動してクリック
        pyautogui.moveTo(x, y, duration=0.0)
        pyautogui.doubleClick()
        print(f"Clicked at ({x}, {y})")
    else:
        print("Target not found on screen.")

    print("処理が完了しました！")
