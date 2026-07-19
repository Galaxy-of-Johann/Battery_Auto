import pyautogui
import time

print("🔍 Measure the Close (X) button of Charger Master")
print("Move your mouse to the CENTER of the X button in the top‑right corner.")
time.sleep(3)
print(f"Close button coordinates: {pyautogui.position()}")
input("Press ENTER to close...")