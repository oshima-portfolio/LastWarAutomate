import pyautogui
import time
import sys
import os
from datetime import datetime

if getattr(sys, 'frozen', False):
    #EXEファイル用パス
    current_dir = os.path.dirname(sys.argv[0])
else:
    #開発用パス
    current_dir = os.path.dirname(os.path.abspath(__file__))

def safe_click(x, y):
    #クリック座標が画面内にあるかをチェックしてクリックする。
    screen_width, screen_height = pyautogui.size()
    if 0 <= x <= screen_width and 0 <= y <= screen_height:
        pyautogui.click(x, y)
        print(f"クリック: ({x}, {y})")
    else:
        print(f"クリック座標が画面範囲外: ({x}, {y})")

def locate_image(image_path, confidence=0.8, region=None):
    #画面上で指定した画像を探す。
    try:
        return pyautogui.locateCenterOnScreen(image_path, confidence=confidence, region=region)
    except Exception as e:
        print(f"画像が見つかりません: {image_path}")
        return None

def wait_for_image(image_path, confidence=0.8, retry_interval=1, click_on_found=True, offset_x=0, offset_y=0, region=None):
    #画像が画面上に現れるまで待機し、見つかったらクリックするか次の処理に進む。
    #offset_x, offset_y を指定すると、画像の中心からの相対位置をクリックする。
    print(f"{image_path} を探しています...")
    while True:
        position = locate_image(image_path, confidence, region)
        if position:
            print(f"画像 {image_path} を発見！")
            if click_on_found:
                click_x = position[0] + offset_x
                click_y = position[1] + offset_y
                safe_click(click_x, click_y)
            break
        else:
            print(f"{image_path} が見つかりません。{retry_interval}秒後に再試行...")
            time.sleep(retry_interval)

def scroll_to_top():
    # スタート位置を固定
    start_x = 334
    start_y = 164
    # ドラッグの長さ（縦方向に動かす距離）
    drag_height = 500
    # 同じ場所から繰り返しドラッグし一番上まで移動
    while True:
        pyautogui.moveTo(start_x, start_y)
        pyautogui.mouseDown()
        pyautogui.moveTo(start_x, start_y + drag_height, duration=0.2)
        #うまく読み込んでい無さそうなので一旦大きめにマージンを取得
        time.sleep(0.5)
        white_wall_position = locate_image(image_paths["white_wall"], confidence=0.8)
        #一番上に到達した場合の余白で判定
        if white_wall_position is None:
            # クリックを放す
            pyautogui.mouseUp()
        else:
            # クリックを放す
            pyautogui.mouseUp()
            break
        # 少し待って次のドラッグへ
        time.sleep(0.1)
        
    #応募者の緑チェック全部押す
    while True:
        green_check_position = locate_image(image_paths["green_check"], confidence=0.8)
        #緑チェックが存在している場合はずっと連打(上から連打されるはず)
        if green_check_position is not None:
            wait_for_image(image_paths["green_check"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["green_check"])
            time.sleep(0.5)
        else:
            break

# 優先処理で使用するスクロール用関数
def scroll_priority():
    # スタート位置を固定
    start_x = 339
    start_y = 582
    # ドラッグの長さ（縦方向に動かす距離）
    drag_height = -222

    #優先処理実行
    while True:
        # 自連盟の人が存在している場合は優先実施、いなければ下にスクロール
        own_alliance_blue_position = locate_image(image_paths["own_alliance_blue"], confidence=0.8)
        if own_alliance_blue_position is None:
            pyautogui.moveTo(start_x, start_y)
            pyautogui.mouseDown()
            pyautogui.moveTo(start_x, start_y + drag_height, duration=0.2)
            #大きめにマージンを取得
            time.sleep(0.5)
            #一番下に到達した場合の余白で判定
            white_under_wall_position = locate_image(image_paths["white_under_wall"], confidence=0.8)
            if white_under_wall_position is None:
                # クリックを放す
                pyautogui.mouseUp()
                pyautogui.click(339, 360)
            else:
                # クリックを放す
                pyautogui.mouseUp()
                pyautogui.click(339, 360)
                own_alliance_blue_position = locate_image(image_paths["own_alliance_blue"], confidence=0.8)
                if own_alliance_blue_position is None:
                    break
                else:
                    wait_for_image(image_paths["own_alliance_blue"], confidence=0.8, retry_interval=0.5, click_on_found=True, offset_x=175, offset_y=19, region = image_regions["own_alliance_blue"])
                    break

            # 少し待って次のドラッグへ
            time.sleep(0.1)
        else:
            wait_for_image(image_paths["own_alliance_blue"], confidence=0.8, retry_interval=0.5, click_on_found=True, offset_x=175, offset_y=19, region = image_regions["own_alliance_blue"])
            break

image_paths = {
    #建造大臣
    "construction_minister": os.path.join(current_dir, 'screenshots', 'img_construction_minister.png'),
    #応募一覧
    "applicant_list": os.path.join(current_dir, 'screenshots', 'img_applicant_list.png'),
    #応募一覧で応募者が待っている状態(赤ポチがある場合)
    "applicant_list_waiting": os.path.join(current_dir, 'screenshots', 'img_applicant_list_waiting.png'),
    #バツ閉じ
    "applicant_exit": os.path.join(current_dir, 'screenshots', 'img_applicant_exit.png'),
    #大臣画面遷移矢印
    "btn_next_minister": os.path.join(current_dir, 'screenshots', 'img_btn_next_minister.png'),
    #副大統領応募
    "vice_president_application": os.path.join(current_dir, 'screenshots', 'img_vice_president_application.png'),
    #副大統領
    "vice_president": os.path.join(current_dir, 'screenshots', 'img_vice_president.png'),
    #幹部応募ボタン
    "executive_application_button": os.path.join(current_dir, 'screenshots', 'img_executive_application_button.png'),
    #ユーザーアイコン
    "user_icon": os.path.join(current_dir, 'screenshots', 'img_user_icon.png'),
    #緑チェック
    "green_check": os.path.join(current_dir, 'screenshots', 'img_green_check.png'),
    #白壁
    "white_wall": os.path.join(current_dir, 'screenshots', 'img_white_wall.png'),
    #応募者無し
    "applicant_list_empty": os.path.join(current_dir, 'screenshots', 'img_applicant_list_empty.png'),
    #任命
    "appoint": os.path.join(current_dir, 'screenshots', 'img_appoint.png'),
    #解任
    "dismiss": os.path.join(current_dir, 'screenshots', 'img_dismiss.png'),
    #青チェックボタン
    "blue_check_button": os.path.join(current_dir, 'screenshots', 'img_blue_check_button.png'),
    #自連盟
    "own_alliance": os.path.join(current_dir, 'screenshots', 'img_own_alliance.png'),
    #自連盟青
    "own_alliance_blue": os.path.join(current_dir, 'screenshots', 'img_own_alliance_blue.png'),
    #優先白壁
    "white_under_wall": os.path.join(current_dir, 'screenshots', 'img_white_under_wall.png')
}

image_regions = {
      # フルスクリーン（解像度1920x1080の例）
    "full_screen": (0, 0, 1920, 1080),
    #建造大臣
    "construction_minister": (175, 446, 276, 479),
    #応募一覧
    "applicant_list": (455, 591, 514, 657),
    #応募一覧で応募者が待っている状態(赤ポチがある場合)
    "applicant_list_waiting":  (455, 591, 514, 657),
    #バツ閉じ
    "applicant_exit": (483, 79, 527, 117),
    #大臣画面遷移矢印
    "btn_next_minister": (466, 162, 507, 203),
    #副大統領応募
    "vice_president_application": (169, 293, 281, 329),
    #副大統領
    "vice_president": (291, 82, 393, 117),
    #幹部応募ボタン
    "executive_application_button": (280, 594, 406, 654),
    #ユーザーアイコン
    "user_icon": (280, 594, 406, 654),
    #緑チェック
    "green_check": (340, 130, 512, 635),
    #白壁
    "white_wall": (171, 106, 516, 267),
    #応募者無し
    "applicant_list_empty": (271, 413, 410, 529),
    #任命
    "appoint": (162, 596, 522, 656),
    #解任
    "dismiss": (162, 596, 522, 656),
    #青チェックボタン
    "blue_check_button": (341, 352, 513, 588),
    #自連盟
    "own_alliance": (176, 160, 506, 248),
    #自連盟青
    "own_alliance_blue": (201, 354, 344, 588),
    #優先白壁
    "white_under_wall": (160, 560, 519, 629) 
}

def game_automation(end_datetime,vice_president_enabled, priority_enabled):

    print("ゲーム自動化処理開始！")
    print(f"終了時間: {end_datetime}")

    #副大統領に応募
    if vice_president_enabled == 1:
        wait_for_image(image_paths["vice_president_application"], confidence=0.8, retry_interval=0.5, click_on_found=True , region = image_regions["vice_president_application"] )
        wait_for_image(image_paths["executive_application_button"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["executive_application_button"])
        time.sleep(0.2)
        wait_for_image(image_paths["applicant_exit"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_exit"])
        while True:
            #一覧画面でユーザーアイコンが存在している場合は無限ループから抜けて次の処理へ
            user_icon_position = locate_image(image_paths["user_icon"], confidence=0.8)
            if user_icon_position is not None:
                break
            else:
                time.sleep(3)

    #初めに建造大臣の詳細に入る
    time.sleep(3)
    wait_for_image(image_paths["construction_minister"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["construction_minister"])
    time.sleep(0.5)

    while True:
        #ここで時間ストップ画面が切り替わってから再ループ
        time.sleep(0.5)
        current_datetime = datetime.now()
        print(current_datetime)

        #解任処理
        #応募者が居ない場合かつ解任ボタンと承認ボタン全てがアクティブになっている場合は解任処理
        applicant_list_empty_position = locate_image(image_paths["applicant_list_empty"], confidence=0.8)
        if applicant_list_empty_position is not None:
            appoint_position = locate_image(image_paths["appoint"], confidence=0.8)
            if appoint_position is not None:
                dismiss_position = locate_image(image_paths["dismiss"], confidence=0.8)
                if dismiss_position is not None:
                    #解任ボタンを探して押下
                    wait_for_image(image_paths["dismiss"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["dismiss"])
                    time.sleep(0.5)
                    pyautogui.click(280, 417)
                    
        #優先処理
        #現在の各大臣が自連盟以外の場合で青チェックが存在している場合
        if priority_enabled == 1:
            #優先
            blue_check_button_position = locate_image(image_paths["blue_check_button"], confidence=0.8)
            if blue_check_button_position is not None:
                #青チェック存在確認
                own_alliance_position = locate_image(image_paths["own_alliance"], confidence=0.8)
                if own_alliance_position is None:
                    #自連盟確認
                    #優先を実施出来たらそこで終了
                    scroll_priority()

        #候補者承認作業
        #終了時間より前の場合
        if current_datetime < end_datetime:
            #優先有の場合
            if priority_enabled == 1:
                # 画像が見つからなかった場合
                vice_president_position = locate_image(image_paths["vice_president"], confidence=0.8)
                if vice_president_position is None:
                    #応募者が待っていなければ処理を飛ばす
                    applicant_list_waiting_position = locate_image(image_paths["applicant_list_waiting"], confidence=0.8)
                    if applicant_list_waiting_position is None:
                        #副大統領画面ではない場合
                        wait_for_image(image_paths["applicant_list_waiting"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_list_waiting"])
                        time.sleep(0.2)
                        #緑チェックがある場合、一番上まで行って応募者を全員応募させる
                        green_check_position = locate_image(image_paths["green_check"], confidence=0.8)
                        if green_check_position is not None:
                            scroll_to_top()
                        wait_for_image(image_paths["applicant_exit"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_exit"])
                    time.sleep(0.2)
                    wait_for_image(image_paths["btn_next_minister"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["btn_next_minister"])
                else:
                    #副大統領画面ではない場合
                    time.sleep(0.2)
                    wait_for_image(image_paths["btn_next_minister"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["btn_next_minister"])
            #優先無の場合
            else:
                vice_president_position = locate_image(image_paths["vice_president"], confidence=0.8)
                if vice_president_position is None:
                    #副大統領画面ではない場合
                    wait_for_image(image_paths["applicant_list"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_list"])
                    time.sleep(0.2)
                    #緑チェックがある場合、一番上まで行って応募者を全員応募させる
                    green_check_position = locate_image(image_paths["green_check"], confidence=0.8)
                    if green_check_position is not None:
                        scroll_to_top()
                    wait_for_image(image_paths["applicant_exit"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_exit"])
                    time.sleep(0.2)
                    wait_for_image(image_paths["btn_next_minister"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["btn_next_minister"])
                else:
                    #副大統領画面の場合
                    time.sleep(0.2)
                    wait_for_image(image_paths["btn_next_minister"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["btn_next_minister"])
        #終了時間より後の場合
        else:
            #優先有の場合
            if priority_enabled == 1:
                #応募者が待っていなければ処理を飛ばす
                applicant_list_waiting_position = locate_image(image_paths["applicant_list_waiting"], confidence=0.8)
                if applicant_list_waiting_position is None:
                    # 時間が過ぎても、処理を回し続ける
                    wait_for_image(image_paths["applicant_list_waiting"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_list_waiting"])
                    time.sleep(0.2)
                    #緑チェックがある場合、一番上まで行って応募者を全員応募させる
                    green_check_position = locate_image(image_paths["green_check"], confidence=0.8)
                    if green_check_position is not None:
                        scroll_to_top()
                    wait_for_image(image_paths["applicant_exit"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_exit"])
                time.sleep(0.2)
                wait_for_image(image_paths["btn_next_minister"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["btn_next_minister"])
                # 副大統領画面に自分のアイコンが存在しなかったら処理を終了
                vice_president_position = locate_image(image_paths["vice_president"], confidence=0.8)
                if vice_president_position is not None:
                    user_icon_position = locate_image(image_paths["user_icon"], confidence=0.8)
                    if user_icon_position is None:
                        wait_for_image(image_paths["applicant_exit"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["wait_for_image"])
                        break
            #優先無の場合
            else:
                # 時間が過ぎても、処理を回し続ける
                wait_for_image(image_paths["applicant_list"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_list"])
                time.sleep(0.2)
                #緑チェックがある場合、一番上まで行って応募者を全員応募させる
                green_check_position = locate_image(image_paths["green_check"], confidence=0.8)
                if green_check_position is not None:
                    scroll_to_top()
                wait_for_image(image_paths["applicant_exit"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_exit"])
                time.sleep(0.2)
                wait_for_image(image_paths["btn_next_minister"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["btn_next_minister"])
                # 副大統領画面に自分のアイコンが存在しなかったら処理を終了
                vice_president_position = locate_image(image_paths["vice_president"], confidence=0.8)
                if vice_president_position is not None:
                    user_icon_position = locate_image(image_paths["user_icon"], confidence=0.8)
                    if user_icon_position is None:
                        print("終了処理")
                        wait_for_image(image_paths["applicant_exit"], confidence=0.8, retry_interval=0.5, click_on_found=True, region = image_regions["applicant_exit"])
                        break                
    print("ゲーム自動化処理終了！")

