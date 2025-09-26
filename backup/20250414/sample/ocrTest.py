import easyocr
import mss
import numpy as np
import cv2

# OCRリーダーを作成（日本語対応）
reader = easyocr.Reader(['ja'])

# 2つの座標を受け取って範囲を設定する関数
def get_capture_area(top_left, bottom_right):
    # top_left: (x, y) 左上座標
    # bottom_right: (x, y) 右下座標
    return {
        "top": top_left[1],
        "left": top_left[0],
        "width": bottom_right[0] - top_left[0],
        "height": bottom_right[1] - top_left[1]
    }

def capture_and_ocr(top_left, bottom_right):
    capture_area = get_capture_area(top_left, bottom_right)

    with mss.mss() as sct:
        # 画面キャプチャ
        screenshot = sct.grab(capture_area)

        # NumPy配列に変換
        img = np.array(screenshot)

        # 解像度を半分に縮小
        img_resized = cv2.resize(img, (img.shape[1] // 2, img.shape[0] // 2))

        # グレースケールに変換（OCRの精度を上げるため）
        gray_resized = cv2.cvtColor(img_resized, cv2.COLOR_BGRA2GRAY)

        # OCRで日本語テキストを読み取る
        result = reader.readtext(gray_resized)

        # 認識したテキストを表示
        text = ""
        for detection in result:
            text += detection[1] + "\n"  # [1]はテキスト部分

        return text.strip()

# 左上座標と右下座標を指定
top_left = (291, 85)  # 左上座標 (X, Y)
bottom_right = (386, 113)  # 右下座標 (X, Y)

# テキストを取得
result = capture_and_ocr(top_left, bottom_right)
print("OCR結果:")
print(result)
