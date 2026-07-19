import pyautogui
import time
import cv2
import numpy as np

print("=" * 60)
print("🔍 MEASURE THE STATUS REGION")
print("=" * 60)
print("The STATUS_REGION is the area that shows the charging status.")
print("It should contain text like 'Done', 'Cell Error!', 'Charging', etc.")
print("\n👉 Make sure the Charger Master window is OPEN and VISIBLE.")
print("👉 If you have already started charging, the status will show 'Done' or similar.")
print("👉 If not started, you can still measure the box – the text will be empty but the box is fixed.")
input("\nPress ENTER when you are ready to measure...")

def get_region_with_preview(name):
    print(f"\n--- MEASURING: {name} ---")
    input("1. Move mouse to TOP-LEFT CORNER of the status box, then press ENTER...")
    x1, y1 = pyautogui.position()
    print(f"   ✅ Top-Left = ({x1}, {y1})")

    input("2. Move mouse to BOTTOM-RIGHT CORNER of the SAME status box, then press ENTER...")
    x2, y2 = pyautogui.position()
    print(f"   ✅ Bottom-Right = ({x2}, {y2})")

    width = x2 - x1
    height = y2 - y1
    region = (x1, y1, width, height)

    # Show preview with green rectangle
    screenshot = pyautogui.screenshot()
    img = np.array(screenshot)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
    cv2.putText(img, f"Region: {width}x{height}", (x1, y1-10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    cv2.imshow("Preview - Is this the status area? (Press any key to continue)", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print(f"✅ Final Region: {region}")
    print("-" * 50)
    return region

# Measure the status region
status_region = get_region_with_preview("STATUS_REGION")

print("\n" + "=" * 60)
print("🎯 COPY THIS LINE AND PASTE IT INTO YOUR MAIN SCRIPT:")
print("=" * 60)
print(f"STATUS_REGION = {status_region}")
print("=" * 60)
input("\nPress ENTER to close.")