import pyautogui
import time

print("🔍 Measure the popup OK button")
print("1. Make the 'Setting page must be quit' popup appear")
print("2. Move your mouse to the CENTER of the OK button on the popup")
print("3. Wait 3 seconds...")
time.sleep(3)
print(f"Popup OK button coordinates: {pyautogui.position()}")
input("Press ENTER to close...")