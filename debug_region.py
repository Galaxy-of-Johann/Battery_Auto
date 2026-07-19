import pyautogui
import pytesseract
import re
from PIL import Image
import os

# Set Tesseract path – verify this is correct!
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Your current voltage A region
VOLTAGE_A_REGION = (368, 74, 156, 37)

# 1. Capture the region
screenshot = pyautogui.screenshot(region=VOLTAGE_A_REGION)

# 2. Save the image to disk so you can see it
screenshot.save("voltage_region.png")
print("✅ Saved region image as 'voltage_region.png'. Open it to see what's inside.")

# 3. Try OCR with default config
text = pytesseract.image_to_string(screenshot, config='--psm 6')
print(f"OCR read: '{text}'")

# 4. Try with different config (maybe numbers only)
text2 = pytesseract.image_to_string(screenshot, config='--psm 8 -c tessedit_char_whitelist=0123456789.')
print(f"OCR with whitelist: '{text2}'")

# 5. Check for numbers
match = re.search(r'(\d+\.\d+)', text)
if match:
    print(f"✅ Found voltage: {match.group(1)}")
else:
    print("❌ No voltage found.")
    print("👉 The region might not contain the voltage number.")
    print("👉 Open 'voltage_region.png' and see what is inside.")
    print("👉 If it's empty or shows the wrong area, you need to re-measure the region.")