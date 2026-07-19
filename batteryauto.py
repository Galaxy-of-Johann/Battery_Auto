import pyautogui
import time
import subprocess
import pytesseract
from PIL import Image
import re

# ------------------------------------------------------------
# 0.  (Optional) Disable fail‑safe – uncomment if you want
#     WARNING: This removes the ability to abort by moving mouse to corner.
# ------------------------------------------------------------
# pyautogui.FAILSAFE = False

# ------------------------------------------------------------
# 1.  Path to Tesseract OCR
# ------------------------------------------------------------
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# ------------------------------------------------------------
# 2.  Button coordinates
# ------------------------------------------------------------
BTN = {
    'settings':  (466, 222),
    'cell_up':   (710, 336),
    'cell_down': (707, 352),
    'cur_up':    (1310, 623),
    'cur_down':  (659, 628),
    'ok':        (1208, 887),
    'popup_ok':  (1180, 890),
    'start':     (455, 338),
    'port_a':    (449, 86),
    'port_b':    (619, 89),
    'close':     (1816, 27)
}

# ------------------------------------------------------------
# 3.  OCR Regions
# ------------------------------------------------------------
VOLTAGE_A_REGION = (577, 889, 216, 51)
VOLTAGE_B_REGION = (583, 881, 222, 60)
LEFT_BOX_REGION = (388, 147, 145, 147)
RIGHT_BOX_REGION = (1647, 142, 148, 172)
CHARGING_INDICATOR_REGION = (642, 804, 295, 51)
STATUS_REGION = (624, 809, 377, 63)
BUTTON_TEXT_REGION = (396, 315, 133, 49)
POPUP_MESSAGE_REGION = (624, 809, 377, 63)

BATTERY_TYPE_DROPDOWN = (643, 429, 146, 41)
LION_OPTION = (762, 239, 80, 54)

PORT_BTN = {'Port A': 'port_a', 'Port B': 'port_b'}

# ------------------------------------------------------------
# 4.  Helper Functions
# ------------------------------------------------------------

def click_btn(name, delay=0.5):
    x, y = BTN[name]
    print(f"   🔘 Clicking '{name}' at ({x}, {y})")
    pyautogui.click(x, y)
    time.sleep(delay)

def click_coords(x, y, delay=0.3):
    print(f"   🔘 Clicking at ({x}, {y})")
    pyautogui.click(x, y)
    time.sleep(delay)

def click_repeat(btn_name, repeat_count, delay=0.2):
    for i in range(repeat_count):
        print(f"   🔘 Clicking '{btn_name}' ({i+1}/{repeat_count})")
        click_btn(btn_name, delay)

def read_text_from_region(region):
    screenshot = pyautogui.screenshot(region=region)
    text = pytesseract.image_to_string(screenshot, config='--psm 6')
    return text.strip()

def get_voltage(region, region_name=""):
    text = read_text_from_region(region)
    match = re.search(r'(\d+\.\d+)', text)
    if match:
        return float(match.group(1))
    return 0.0

def get_status():
    return read_text_from_region(STATUS_REGION)

def get_button_text():
    return read_text_from_region(BUTTON_TEXT_REGION)

# ------------------------------------------------------------
# 5.  Popup handler
# ------------------------------------------------------------

def handle_popup_if_present():
    text = read_text_from_region(POPUP_MESSAGE_REGION)
    print(f"   📖 Popup detection text: '{text}'")
    if "setting page" in text.lower() or "must be quit" in text.lower():
        print("   ⚠️  Popup detected: 'Setting page must be quit'.")
        if BTN['popup_ok'] != (0, 0):
            print("   🔘 Clicking popup OK button...")
            click_btn('popup_ok')
            time.sleep(1)
            print("   ✅ Popup dismissed.")
        else:
            print("   ❌ Popup OK button coordinates not set! Pressing Enter...")
            pyautogui.press('enter')
            time.sleep(1)
        return True
    return False

# ------------------------------------------------------------
# 6.  STOP detection
# ------------------------------------------------------------

def click_stop_if_present(port_name):
    port_btn = PORT_BTN[port_name]
    click_btn(port_btn)
    time.sleep(0.5)
    button_text = get_button_text()
    print(f"   Button text: '{button_text}'")
    if "stop" in button_text.lower():
        print(f"   🔴 {port_name}: STOP detected. Clicking STOP...")
        click_btn('start')
        time.sleep(1)
        for _ in range(5):
            button_text = get_button_text()
            if "start" in button_text.lower():
                print(f"   ✅ Button changed to START. Clicking START...")
                click_btn('start')
                time.sleep(0.5)
                return
            time.sleep(1)
        print("   ⚠️  Button did not change to START within timeout.")
    else:
        print(f"   ✅ Button already shows START – proceeding.")

# ------------------------------------------------------------
# 7.  Select Li-ion
# ------------------------------------------------------------

def select_lion_battery_type():
    print("   🔽 Selecting Battery Type: Li-ion...")
    x1, y1, w1, h1 = BATTERY_TYPE_DROPDOWN
    click_coords(x1 + w1//2, y1 + h1//2)
    time.sleep(0.5)
    x2, y2, w2, h2 = LION_OPTION
    click_coords(x2 + w2//2, y2 + h2//2)
    time.sleep(0.5)
    print("   ✅ Li-ion selected.")

# ------------------------------------------------------------
# 8.  Verification
# ------------------------------------------------------------

def verify_left_box():
    text = read_text_from_region(LEFT_BOX_REGION)
    print(f"   Left box text: '{text}'")
    ok = True
    if "4S" not in text.upper():
        print("   ⚠️  Cell count (4S) not found")
        ok = False
    if "3.0" not in text:
        print("   ⚠️  Current (3.0A) not found")
        ok = False
    if "BAL" not in text.upper():
        print("   ⚠️  Mode (BAL.CHG) not found")
        ok = False
    if ok:
        print("   ✅ Left box verification PASSED")
    else:
        print("   ⚠️  Left box verification has warnings")
    return ok

def verify_right_box():
    text = read_text_from_region(RIGHT_BOX_REGION)
    print(f"   Right box text: '{text}'")
    numbers = re.findall(r'(\d+\.\d+)', text)
    count = len(numbers)
    print(f"   Found {count} voltage values.")
    if count >= 4:
        print("   ✅ Right box verification PASSED")
        return True
    else:
        print(f"   ⚠️  Expected 4 cell voltages, found {count}")
        return False

def wait_for_charging(timeout=10):
    start = time.time()
    while time.time() - start < timeout:
        text = read_text_from_region(CHARGING_INDICATOR_REGION)
        if "CHG" in text.upper() or "CHARGING" in text.upper():
            print("   ✅ Charging indicator detected.")
            return True
        time.sleep(0.5)
    print("   ⚠️  Charging indicator not detected (continuing).")
    return False

# ------------------------------------------------------------
# 9.  Setup Function
# ------------------------------------------------------------

def setup_current_port(port_name):
    print(f"🔧 Setting up {port_name}...")
    port_btn = PORT_BTN[port_name]

    # ---- Popup check ----
    handle_popup_if_present()

    # ---- STOP detection ----
    click_stop_if_present(port_name)

    # ---- Open settings ----
    click_btn(port_btn)
    time.sleep(0.5)
    click_btn('settings')
    time.sleep(1)

    # ---- Select Li-ion ----
    select_lion_battery_type()

    # ---- Fixed clicks ----
    print("   Clicking Cell Count UP 2 times...")
    click_repeat('cell_up', 2)
    print("   Clicking Charge Current PLUS 20 times...")
    click_repeat('cur_up', 20)

    # ---- Click OK ----
    print("   ▶️  Clicking OK button...")
    click_btn('ok', delay=1.5)
    print("   ✅ OK clicked. Waiting for settings window to close...")
    time.sleep(2)

    # ---- Verify main screen ----
    print(f"   🔍 Verifying {port_name} main screen...")
    verify_left_box()
    verify_right_box()

    # ---- Start with retry on Cell Error ----
    max_attempts = 3
    for attempt in range(max_attempts):
        click_btn(port_btn)
        time.sleep(0.5)
        print(f"   Clicking Start (attempt {attempt+1}/{max_attempts})...")
        click_btn('start')
        time.sleep(2)

        status = get_status()
        print(f"   Status after Start: '{status}'")

        if "cell error" in status.lower():
            print(f"   ⚠️  Cell Error! detected. Attempting to reset...")
            if attempt < max_attempts - 1:
                print("   🔄 Clicking STOP to abort, then START again...")
                click_btn('start')   # This clicks STOP
                time.sleep(1)
            else:
                print("   ⚠️  Still Cell Error after max attempts. Continuing anyway.")
                break
        elif "chg" in status.lower() or "charging" in status.lower():
            print("   ✅ Charging started successfully.")
            break
        else:
            print("   ℹ️  Status did not show 'Cell Error' – assuming charging started.")
            break

    print(f"   ⏳ Waiting for {port_name} charging screen...")
    wait_for_charging(timeout=10)
    return True

# ------------------------------------------------------------
# 10. Monitor – with immediate restart on "balance cond"
# ------------------------------------------------------------

def monitor_and_stop(active_ports):
    """Monitor ports. Restart triggers:
       - Immediate: 'full', 'done', 'complete', 'finished',
                    'connection bre', 'balance connection error',
                    'balance cond'   <--- NEW
       - After 3 consecutive: 'cell error'
    """
    if not active_ports:
        print("No ports were started, skipping monitoring.")
        return False

    print("\n🔄 Monitoring started. Will check status every ~10 seconds.")
    restart_needed = False
    error_counts = {port: 0 for port in active_ports}

    while active_ports:
        for port in active_ports[:]:
            print(f"\n🔍 Checking {port}...")
            click_btn(PORT_BTN[port])
            time.sleep(0.5)

            status = get_status()
            print(f"   Status: '{status}'")
            status_lower = status.lower()

            # ---- Immediate triggers (restart at once) ----
            if ("done" in status_lower or "full" in status_lower or 
                "complete" in status_lower or "finished" in status_lower or
                "connection bre" in status_lower or 
                "balance connection error" in status_lower or
                "balance cond" in status_lower or      # <-- NEW
                "connection error" in status_lower):
                
                print(f"   🔄 {port} triggered immediate restart.")
                # Stop charging if still running
                click_btn('start')   # Click STOP
                time.sleep(1)
                active_ports.remove(port)
                print(f"   🛑 {port} stopped.")
                restart_needed = True
                error_counts[port] = 0

            # ---- Cell Error (consecutive count) ----
            elif "cell error" in status_lower:
                error_counts[port] += 1
                print(f"   ⚠️  Cell Error detected on {port} (count: {error_counts[port]})")
                if error_counts[port] >= 3:
                    print(f"   ❌ {port} has Cell Error 3 times in a row! Triggering restart.")
                    click_btn('start')   # Click STOP
                    time.sleep(1)
                    active_ports.remove(port)
                    print(f"   🛑 {port} removed from active list due to repeated errors.")
                    restart_needed = True
                else:
                    print(f"   ⏳ {port} still running (Cell Error).")
            else:
                # Other status – reset error count
                error_counts[port] = 0
                print(f"   ⏳ {port} still running.")

        if active_ports:
            print("\n⏳ Waiting 10 seconds before next status check...")
            time.sleep(10)

    print("\n✅ All ports done or removed.")
    return restart_needed

# ------------------------------------------------------------
# 11. Close Charger Master using the Close (X) button
# ------------------------------------------------------------

def click_close_button():
    """Click the window's close button (X) to close the app."""
    if BTN['close'] == (0, 0):
        print("⚠️  Close button coordinates not set! Using Alt+F4 instead.")
        pyautogui.hotkey('alt', 'f4')
        time.sleep(1)
    else:
        print("🔴 Clicking Close button (X)...")
        click_btn('close')
        time.sleep(1)
    # If a confirmation dialog appears, press Enter to confirm.
    pyautogui.press('enter')
    time.sleep(1)

# ------------------------------------------------------------
# 12. Main – CONTINUOUS LOOP
# ------------------------------------------------------------

def main():
    cycle_count = 0

    while True:
        cycle_count += 1
        print("\n" + "="*60)
        print(f"🔄 STARTING CYCLE #{cycle_count}")
        print("="*60)

        # ---- Launch Charger Master ----
        print("🚀 Launching Charger Master...")
        subprocess.Popen(r'"C:\ProgramData\Microsoft\Windows\Start Menu\Charger Master.lnk"', shell=True)
        print("⏳ Waiting 8 seconds for GUI to load...")
        time.sleep(8)

        started_ports = []
        max_wait = 300
        start_time = time.time()
        check_interval = 3
        max_zero_checks = 5

        zero_counts = {'Port A': 0, 'Port B': 0}

        # ---- Battery detection loop ----
        while (time.time() - start_time) < max_wait:
            # ---- Check Port A ----
            if "Port A" not in started_ports:
                v_a = get_voltage(VOLTAGE_A_REGION, "Port A")
                if v_a > 0.0:
                    print(f"✅ Port A: Battery detected ({v_a:.2f}V). Starting setup...")
                    click_btn('port_a')
                    time.sleep(0.5)
                    setup_current_port("Port A")
                    started_ports.append("Port A")
                    zero_counts['Port A'] = 0
                    print("✅ Port A started. Waiting 3 seconds...")
                    time.sleep(3)
                else:
                    print(f"⏳ Port A: voltage = {v_a:.2f}V – no battery yet.")
                    zero_counts['Port A'] += 1
                    if zero_counts['Port A'] >= max_zero_checks:
                        print("   ⚠️  Forcing Port A setup (fallback).")
                        click_btn('port_a')
                        time.sleep(0.5)
                        setup_current_port("Port A")
                        started_ports.append("Port A")
                        zero_counts['Port A'] = 0
                        print("✅ Port A forced-started.")
                        time.sleep(3)

            # ---- Check Port B ----
            if "Port B" not in started_ports:
                v_b = get_voltage(VOLTAGE_B_REGION, "Port B")
                if v_b > 0.0:
                    print(f"✅ Port B: Battery detected ({v_b:.2f}V). Starting setup...")
                    click_btn('port_b')
                    time.sleep(0.5)
                    setup_current_port("Port B")
                    started_ports.append("Port B")
                    zero_counts['Port B'] = 0
                    print("✅ Port B started.")
                else:
                    print(f"⏳ Port B: voltage = {v_b:.2f}V – no battery yet.")
                    zero_counts['Port B'] += 1
                    if zero_counts['Port B'] >= max_zero_checks:
                        print("   ⚠️  Forcing Port B setup (fallback).")
                        click_btn('port_b')
                        time.sleep(0.5)
                        setup_current_port("Port B")
                        started_ports.append("Port B")
                        zero_counts['Port B'] = 0
                        print("✅ Port B forced-started.")

            if len(started_ports) == 2:
                break

            print(f"\n⏳ Waiting {check_interval} seconds before next check cycle...")
            time.sleep(check_interval)

        # ---- Monitor started ports ----
        restart_needed = False
        if started_ports:
            print("\n⏳ Waiting 5 seconds before starting monitoring...")
            time.sleep(5)
            restart_needed = monitor_and_stop(started_ports)
        else:
            print("\n⚠️  No ports were started (no batteries found).")

        # ---- Close Charger Master ----
        click_close_button()

        # ---- Wait 10 seconds before restart ----
        print("⏳ Waiting 10 seconds before restarting...")
        time.sleep(10)

        # ---- Cycle restarts ----
        print("\n" + "="*60)
        if restart_needed:
            print("🔄 RESTARTING DUE TO FULL BATTERY OR ERROR...")
        else:
            print("🔄 RESTARTING CYCLE...")
        print("="*60)

if __name__ == "__main__":
    main()