import pyautogui
import time

print("=" * 50)
print("REGION FINDER FOR OCR")
print("=" * 50)
print("We need to find 4 boxes on your Charger Master screen:")
print("1. Port A Voltage (e.g., 3.72V)")
print("2. Port B Voltage")
print("3. Cell Count (e.g., 4)")
print("4. Charge Current (e.g., 3.0A)")
print("\nYou will do this 4 times.")
input("Press ENTER when you are ready to start...")

def get_region(name):
    print(f"\n--- NOW FINDING: {name} ---")
    input("1. Move your mouse to the TOP-LEFT CORNER of the number, then press ENTER...")
    x1, y1 = pyautogui.position()
    print(f"   Top-Left set to: ({x1}, {y1})")

    input("2. Now move your mouse to the BOTTOM-RIGHT CORNER of the SAME number, then press ENTER...")
    x2, y2 = pyautogui.position()
    print(f"   Bottom-Right set to: ({x2}, {y2})")

    width = x2 - x1
    height = y2 - y1
    region = (x1, y1, width, height)
    print(f"✅ Your Region is: {region}")
    print("-" * 40)
    return region

# Run it 4 times
v_a = get_region("Port A Voltage")
v_b = get_region("Port B Voltage")
cell = get_region("Cell Count (the number 4)")
curr = get_region("Charge Current (the number 3.0)")

print("\n" + "=" * 50)
print("🎯 COPY THESE 4 LINES AND PASTE THEM INTO YOUR MAIN SCRIPT:")
print("=" * 50)
print(f"VOLTAGE_A_REGION = {v_a}")
print(f"VOLTAGE_B_REGION = {v_b}")
print(f"CELL_COUNT_REGION = {cell}")
print(f"CURRENT_REGION = {curr}")
print("=" * 50)
input("Press ENTER to close.")