import pyautogui
import keyboard

def start():
    keyboard.wait('f12')
    keyboard.wait('enter')
    stop()

def stop():
    pyautogui.hotkey("alt", "f4", presses= 1111)
    pyautogui.moveTo(1140, 515)
    pyautogui.click()
    pyautogui.press('down', presses=3)
    pyautogui.press("enter", presses=2)
    start()

print("run")
stop()
