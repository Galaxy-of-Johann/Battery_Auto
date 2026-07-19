import pyautogui
import time
import cv2
import numpy as np

print("🔍 Measure the START/STOP button text region")
print("Make sure Charger Master is open and visible.")
print("Point to the area that shows 'START' or 'STOP' on the button.")
input("Press ENTER when ready...")

def get_region(name):
    print(f"\n--- Measure {name} ---")
    input("1. Move mouse to TOP-LEFT of the button text, press ENTER...")
    x1, y1 = pyautogui.position()
    input("2. Move mouse to BOTTOM-RIGHT of the SAME button text, press ENTER...")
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
    cv2.imshow("Preview - Is this correct? (Press any key)", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return region

button_text_region = get_region("Button Text (START/STOP)")

print("\n🎯 Copy this line into your main script:")
print(f"BUTTON_TEXT_REGION = {button_text_region}")
input("Press ENTER to close...")