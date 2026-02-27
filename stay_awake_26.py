import pyautogui
import time
from datetime import datetime

#-------------------- CONFIGURATION (Change these) --------------------------------------------------
# Variables you can change:
SHIFT_END_HOUR = 6 # Time your shift ends (military time (0-23))
INTERVAL_SECONDS = 240 # Interval time in seconds (4 minutes)
AWAKE_KEY = 'f15' # F15 is invisible but keeps Windows awake
#---------------------------------------------------------------------------------------------------------

print("="*100)
print("\n")
print(f"STAY-AWAKE ACTIVE | Ending at {SHIFT_END_HOUR:02}:00")
print("Press [Ctrl+C] to safely exit.")
print("\n")
print("="*100)

try:
    while True:
        # 1. Get the current hour
        now = datetime.now()
        current_hour = now.hour

        # 2. Check if it's 6:00 AM (Hour 6)
        # If current_hour is 6:00 AM, stop the script
        if current_hour == SHIFT_END_HOUR:
            print(f"It is now {now.strftime('%H:%M')}. Shift Ended. Stopping script...")
            break

        # 3. Perform the stay awake action
        # Small relative moves to keep the session active
        # F15 is a real key Windows recognizes, but isn't on physical keyboards
        pyautogui.press(AWAKE_KEY) 
        #print(f"[{datetime.now().strftime('%H:%M:%S')}] Keyboard pinged.")
        time.sleep(INTERVAL_SECONDS)

except KeyboardInterrupt:
    print("\n\n[QUIT] Script stopped manually. Have a good rest!")
