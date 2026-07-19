import pyautogui
import time
import cv2
import numpy as np

print("🔍 Measure Battery Type dropdown and LiPo option")
print("Make sure the Settings window is OPEN in Charger Master.")
print("\nWe'll measure TWO things:")
print("  1. The Battery Type dropdown box (where it says 'LiPo' or the current type)")
print("  2. The 'LiPo' option in the dropdown list")
input("\nPress ENTER when ready...")

def get_region(name):
    print(f"\n--- Measure {name} ---")
    input("1. Move mouse to TOP-LEFT, press ENTER...")
    x1, y1 = pyautogui.position()
    input("2. Move mouse to BOTTOM-RIGHT, press ENTER...")
    x2, y2 = pyautogui.position()
    w, h = x2 - x1, y2 - y1
    region = (x1, y1, w, h)
    
    # Preview
    screen = pyautogui.screenshot()
    img = np.array(screen)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    cv2.rectangle(img, (x1, y1), (x2, y2), (0,255,0), 3)
    cv2.putText(img, f"Region: {w}x{h}", (x1, y1-10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
    cv2.imshow("Preview (Press any key)", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return region

# Measure both
dropdown = get_region("Battery Type DROPDOWN (the box)")
lipo_option = get_region("LiPo OPTION (the text 'LiPo' in the list)")

print("\n" + "="*60)
print("🎯 COPY THESE LINES INTO YOUR MAIN SCRIPT:")
print("="*60)
print(f"BATTERY_TYPE_DROPDOWN = {dropdown}")
print(f"LIPO_OPTION = {lipo_option}")
print("="*60)
input("Press ENTER to close...")