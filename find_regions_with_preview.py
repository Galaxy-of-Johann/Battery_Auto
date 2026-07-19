import pyautogui
import time
import cv2
import numpy as np

print("=" * 60)
print("🔍 REGION FINDER WITH VISUAL PREVIEW")
print("=" * 60)
print("We need to find 4 boxes on your Charger Master screen:")
print("1. Port A Voltage (e.g., 3.72V)  ← LEFT side")
print("2. Port B Voltage (e.g., 3.72V)  ← RIGHT side")
print("3. Cell Count (e.g., 4)          ← inside the settings window")
print("4. Charge Current (e.g., 3.0A)   ← inside the settings window")
print("\nYou will do this 4 times.")
print("After each selection, a GREEN RECTANGLE will appear on your screen.")
print("If the rectangle is NOT perfectly around the number, you can restart.")
input("\nPress ENTER when your Charger Master is OPEN and VISIBLE...")

def get_region_with_preview(name):
    print(f"\n--- NOW FINDING: {name} ---")
    input("1. Move mouse to TOP-LEFT CORNER of the number, then press ENTER...")
    x1, y1 = pyautogui.position()
    print(f"   ✅ Top-Left = ({x1}, {y1})")

    input("2. Move mouse to BOTTOM-RIGHT CORNER of the SAME number, then press ENTER...")
    x2, y2 = pyautogui.position()
    print(f"   ✅ Bottom-Right = ({x2}, {y2})")

    width = x2 - x1
    height = y2 - y1
    region = (x1, y1, width, height)
    
    # ----- SHOW A GREEN RECTANGLE ON SCREEN FOR PREVIEW -----
    # Take a screenshot
    screenshot = pyautogui.screenshot()
    img = np.array(screenshot)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    
    # Draw rectangle
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
    cv2.putText(img, f"Region: {width}x{height}", (x1, y1-10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    # Show the image in a window
    cv2.imshow("Preview - Is this the correct area? (Press any key to continue)", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    # ---------------------------------------------------------
    
    print(f"✅ Final Region: {region}")
    print("-" * 50)
    return region

# Run it 4 times
v_a = get_region_with_preview("Port A Voltage (LEFT side)")
v_b = get_region_with_preview("Port B Voltage (RIGHT side)")
cell = get_region_with_preview("Cell Count (the number 4 - inside settings window)")
curr = get_region_with_preview("Charge Current (3.0A - inside settings window)")

print("\n" + "=" * 60)
print("🎯 COPY THESE 4 LINES INTO YOUR MAIN SCRIPT:")
print("=" * 60)
print(f"VOLTAGE_A_REGION = {v_a}")
print(f"VOLTAGE_B_REGION = {v_b}")
print(f"CELL_COUNT_REGION = {cell}")
print(f"CURRENT_REGION = {curr}")
print("=" * 60)
input("\nPress ENTER to close.")