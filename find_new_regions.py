import pyautogui
import time
import cv2
import numpy as np

print("=" * 60)
print("🔍 MEASURE THE THREE MISSING REGIONS")
print("=" * 60)
print("You need to measure these three areas on your Charger Master screen:")
print("1. LEFT_BOX_REGION – the info box that shows something like '4S 3.0A BAL.CHG'")
print("2. RIGHT_BOX_REGION – the list of four cell voltages (e.g. 3.72 3.71 3.73 3.72)")
print("3. CHARGING_INDICATOR_REGION – the small label that appears after you click Start (like 'CHG')")
print("\nMake sure the Charger Master window is OPEN and VISIBLE.")
print("For region 3, you may need to click Start manually first so the indicator appears.")
input("\nPress ENTER when you are ready...")

def get_region_with_preview(name):
    print(f"\n--- MEASURING: {name} ---")
    input("1. Move mouse to TOP-LEFT CORNER of the area, then press ENTER...")
    x1, y1 = pyautogui.position()
    print(f"   ✅ Top-Left = ({x1}, {y1})")

    input("2. Move mouse to BOTTOM-RIGHT CORNER of the SAME area, then press ENTER...")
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
    cv2.imshow("Preview - Is this correct? (Press any key to continue)", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print(f"✅ Final Region: {region}")
    print("-" * 50)
    return region

# Measure all three
left_box = get_region_with_preview("LEFT_BOX_REGION (4S 3.0A BAL.CHG)")
right_box = get_region_with_preview("RIGHT_BOX_REGION (four cell voltages)")
# For charging indicator, you might need to manually start charging first
print("\n⚠️  For the CHARGING_INDICATOR_REGION, please start charging manually if it's not already active.")
print("   The indicator should be visible (e.g., 'CHG' or 'Charging').")
input("Press ENTER when the charging indicator is visible on screen...")
charging_indicator = get_region_with_preview("CHARGING_INDICATOR_REGION (CHG / Charging)")

print("\n" + "=" * 60)
print("🎯 COPY THESE 3 LINES AND PASTE THEM INTO YOUR MAIN SCRIPT:")
print("=" * 60)
print(f"LEFT_BOX_REGION = {left_box}")
print(f"RIGHT_BOX_REGION = {right_box}")
print(f"CHARGING_INDICATOR_REGION = {charging_indicator}")
print("=" * 60)
input("\nPress ENTER to close.")