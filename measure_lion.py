import pyautogui
import time
import cv2
import numpy as np

print("🔍 Measure the 'Li-ion' option in the Battery Type dropdown")
print("Make sure the Settings window is OPEN and the dropdown is expanded.")
print("Hover over the text 'Li-ion' (or 'LiIon') in the list.")
input("Press ENTER when ready...")

def get_region(name):
    print(f"\n--- Measure {name} ---")
    input("1. Move mouse to TOP-LEFT of the text, press ENTER...")
    x1, y1 = pyautogui.position()
    input("2. Move mouse to BOTTOM-RIGHT of the text, press ENTER...")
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

lion = get_region("Li-ion OPTION")

print("\n🎯 COPY THIS LINE INTO YOUR MAIN SCRIPT:")
print(f"LION_OPTION = {lion}")
input("Press ENTER to close...")