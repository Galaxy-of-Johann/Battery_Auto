import pyautogui
import time
import cv2
import numpy as np

print("🔍 Measure Port A and Port B voltage regions")
print("Make sure Charger Master is open and visible.")
input("Press ENTER when ready...")

def get_region(name):
    print(f"\n--- Measure {name} ---")
    input("1. Move mouse to TOP-LEFT of the voltage number, press ENTER...")
    x1, y1 = pyautogui.position()
    input("2. Move mouse to BOTTOM-RIGHT of the SAME voltage number, press ENTER...")
    x2, y2 = pyautogui.position()
    w, h = x2 - x1, y2 - y1
    region = (x1, y1, w, h)
    # preview
    screen = pyautogui.screenshot()
    img = np.array(screen)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    cv2.rectangle(img, (x1, y1), (x2, y2), (0,255,0), 3)
    cv2.imshow("Preview", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return region

voltage_a = get_region("Port A Voltage")
voltage_b = get_region("Port B Voltage")

print("\n🎯 Copy these lines into your main script:")
print(f"VOLTAGE_A_REGION = {voltage_a}")
print(f"VOLTAGE_B_REGION = {voltage_b}")