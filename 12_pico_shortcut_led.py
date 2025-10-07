import time
import board
import digitalio
import pwmio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_jp import KeyboardLayoutJP

# ===============================
# キーボードデバイスのセットアップ
# ===============================
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutJP(kbd)

# ===============================
# スイッチ入力の設定
# ===============================
sw1 = digitalio.DigitalInOut(board.GP21)
sw1.direction = digitalio.Direction.INPUT
sw1.pull = digitalio.Pull.UP

sw2 = digitalio.DigitalInOut(board.GP20)
sw2.direction = digitalio.Direction.INPUT
sw2.pull = digitalio.Pull.UP

sw3 = digitalio.DigitalInOut(board.GP19)
sw3.direction = digitalio.Direction.INPUT
sw3.pull = digitalio.Pull.UP

sw4 = digitalio.DigitalInOut(board.GP18)
sw4.direction = digitalio.Direction.INPUT
sw4.pull = digitalio.Pull.UP

# ===============================
# ブザー設定
# ===============================
buzzer = pwmio.PWMOut(board.GP16, frequency=2300)

# ===============================
# LED設定（RGBピン）
# ===============================
PORT_R = pwmio.PWMOut(board.GP0, frequency=1000)
PORT_G = pwmio.PWMOut(board.GP1, frequency=1000)
PORT_B = pwmio.PWMOut(board.GP2, frequency=1000)

def set_color(r, g, b):
    """RGB値(0〜100)をPWMデューティ比(0〜65535)に変換して出力"""
    PORT_R.duty_cycle = int(65535 * (r / 100))
    PORT_G.duty_cycle = int(65535 * (g / 100))
    PORT_B.duty_cycle = int(65535 * (b / 100))

def clear_led():
    set_color(0, 0, 0)

# ===============================
# LEDグラデーション関数群
# ===============================
def fade_rg():
    """赤→緑"""
    for i in range(0, 101, 4):
        set_color(100 - i, i, 0)
        time.sleep(0.02)
    clear_led()

def fade_gb():
    """緑→青"""
    for i in range(0, 101, 4):
        set_color(0, 100 - i, i)
        time.sleep(0.02)
    clear_led()

def fade_br():
    """青→赤"""
    for i in range(0, 101, 4):
        set_color(i, 0, 100 - i)
        time.sleep(0.02)
    clear_led()

def fade_rgb_cycle():
    """赤→緑→青→赤（フルサイクル1回）"""
    fade_rg()
    fade_gb()
    fade_br()

# ===============================
# 起動時のLED＆ブザー演出
# ===============================
set_color(100, 0, 0)
buzzer.duty_cycle = 3000
time.sleep(0.1)
buzzer.duty_cycle = 0
set_color(0, 100, 0)
time.sleep(0.1)
set_color(0, 0, 100)
time.sleep(0.1)
clear_led()

# ===============================
# ショートカットキー定義
# ===============================
SW1_SHORTCUT = (Keycode.LEFT_CONTROL, Keycode.COMMAND, Keycode.LEFT_SHIFT, Keycode.FOUR)  # スクショ範囲
SW2_SHORTCUT = (Keycode.COMMAND, Keycode.LEFT_SHIFT, Keycode.R)  # リロード
SW3_SHORTCUT = (Keycode.COMMAND, Keycode.LEFT_CONTROL, Keycode.F)  # 最大化
SW4_SHORTCUT = (Keycode.F12,)  # 検証画面

# ===============================
# スイッチ状態保持
# ===============================
old_sw1 = True
old_sw2 = True
old_sw3 = True
old_sw4 = True

# ===============================
# メインループ
# ===============================
while True:
    sound_buzzer = False

    if not sw1.value and old_sw1:
        kbd.send(*SW1_SHORTCUT)
        fade_rg()  # 赤→緑
        sound_buzzer = True

    if not sw2.value and old_sw2:
        kbd.send(*SW2_SHORTCUT)
        fade_gb()  # 緑→青
        sound_buzzer = True

    if not sw3.value and old_sw3:
        kbd.send(*SW3_SHORTCUT)
        fade_br()  # 青→赤
        sound_buzzer = True

    if not sw4.value and old_sw4:
        kbd.send(*SW4_SHORTCUT)
        fade_rgb_cycle()  # 赤→緑→青→赤
        sound_buzzer = True

    # ブザー制御
    if sound_buzzer:
        buzzer.duty_cycle = 2000
        time.sleep(0.1)
        buzzer.duty_cycle = 0

    # 状態更新
    old_sw1 = sw1.value
    old_sw2 = sw2.value
    old_sw3 = sw3.value
    old_sw4 = sw4.value

    time.sleep(0.01)
