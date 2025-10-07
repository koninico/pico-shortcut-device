import time
import board
import digitalio
import pwmio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_jp import KeyboardLayoutJP

#キーボードデバイスのセットアップ
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutJP(kbd)

#各スイッチの端子設定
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

#ブザー音の端子設定
buzzer = pwmio.PWMOut(board.GP16, frequency=2300)

#LEDの端子設定
led = pwmio.PWMOut(board.GP25, frequency=5000)

#LEDの点灯
led.duty_cycle = 1000

#起動時ブザー音
buzzer.duty_cycle = 2000
time.sleep(0.1)
buzzer.duty_cycle = 0
time.sleep(0.1)
buzzer.duty_cycle = 2000
time.sleep(0.1)
buzzer.duty_cycle = 0

#直前のスイッチ状態
old_sw1_value = True
old_sw2_value = True
old_sw3_value = True
old_sw4_value = True

#ショートカットの指定1
SW1_SHORTCUT = (Keycode.LEFT_CONTROL,Keycode.COMMAND, Keycode.LEFT_SHIFT, Keycode.FOUR)#スクリーンショット範囲指定（Mac）
SW2_SHORTCUT = (Keycode.COMMAND, Keycode.LEFT_SHIFT, Keycode.R) #画面リロード（Mac）
SW3_SHORTCUT = (Keycode.COMMAND, Keycode.LEFT_CONTROL, Keycode.F) #画面最大化（Mac）
SW4_SHORTCUT = (Keycode.F12,)# 検証画面

#メインループ
while True:
    #ブザーをならずフラグ初期化
    sound_buzzer = False

    #スイッチの押下時を検知
    if sw1.value == False and old_sw1_value == True:
        kbd.send(*SW1_SHORTCUT)
        sound_buzzer = True

    if sw2.value == False and old_sw2_value == True:
        kbd.send(*SW2_SHORTCUT)
        sound_buzzer = True

    if sw3.value == False and old_sw3_value == True:
        kbd.send(*SW3_SHORTCUT)
        sound_buzzer = True

    if sw4.value == False and old_sw4_value == True:
        kbd.send(*SW4_SHORTCUT)
        sound_buzzer = True

    #ブザーはここで鳴らす
    if sound_buzzer == True:
        buzzer.duty_cycle = 2000
        time.sleep(0.1)
        buzzer.duty_cycle = 0


    #直前のスイッチ状態の更新
    old_sw1_value = sw1.value
    old_sw2_value = sw2.value
    old_sw3_value = sw3.value
    old_sw4_value = sw4.value

    #スイッチ入力待ち
    time.sleep(0.01)