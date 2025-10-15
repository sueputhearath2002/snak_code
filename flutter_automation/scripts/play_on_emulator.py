import subprocess
import time
import json
import os
import random

# Load settings
with open(os.path.join("config", "settings.json")) as f:
    cfg = json.load(f)

adb_path = cfg["adb_path"]
package_name = cfg["package_name"]
main_activity = cfg["main_activity"]

# Example button coordinates on your app screen
# Adjust these coordinates to match actual buttons in your app
BUTTONS = [
    (300, 500),
    (500, 800),
    (700, 400),
    (200, 900)
]

SWIPE_ACTIONS = [
    (300, 1000, 300, 300),  # swipe up
    (300, 300, 300, 1000),  # swipe down
    (100, 500, 700, 500),   # swipe right
    (700, 500, 100, 500)    # swipe left
]

TEXT_INPUTS = ["Hello", "Test123", "Flutter", "Automation"]

def get_running_emulators():
    result = subprocess.run([adb_path, "devices"], capture_output=True, text=True)
    lines = result.stdout.strip().splitlines()[1:]
    emulators = [line.split()[0] for line in lines if line.strip() and "device" in line]
    return emulators

def wait_for_boot(device_id):
    print(f"⏳ Waiting for {device_id} to fully boot...")
    while True:
        result = subprocess.run(
            [adb_path, "-s", device_id, "shell", "getprop", "sys.boot_completed"],
            capture_output=True, text=True
        )
        if result.stdout.strip() == "1":
            break
        time.sleep(2)
    print(f"✅ {device_id} fully booted!")

def launch_app(device_id):
    subprocess.run([adb_path, "-s", device_id, "shell",
                    "am", "start", "-n", f"{package_name}/{main_activity}"])
    print(f"✅ App launched on {device_id}")

def play_around(device_id, actions=20):
    """Simulate multiple random interactions"""
    print(f"Starting play around on {device_id}...")
    for _ in range(actions):
        action_type = random.choice(["tap", "swipe", "text"])
        
        if action_type == "tap":
            x, y = random.choice(BUTTONS)
            subprocess.run([adb_path, "-s", device_id, "shell", "input", "tap", str(x), str(y)])
            print(f"Tap at ({x},{y})")
        
        elif action_type == "swipe":
            x1, y1, x2, y2 = random.choice(SWIPE_ACTIONS)
            duration = random.randint(200, 600)
            subprocess.run([adb_path, "-s", device_id, "shell", "input", "swipe", str(x1), str(y1), str(x2), str(y2), str(duration)])
            print(f" Swipe from ({x1},{y1}) to ({x2},{y2})")
        
        elif action_type == "text":
            text = random.choice(TEXT_INPUTS)
            subprocess.run([adb_path, "-s", device_id, "shell", "input", "text", text])
            print(f"⌨️ Input text '{text}'")
        
        time.sleep(random.uniform(0.5, 2))  # random delay between actions
    
    print(f" Finished play around on {device_id}")

# Main
emulators = get_running_emulators()
if not emulators:
    print("❌ No running emulators detected. Start them first.")
    exit(1)

for device_id in emulators:
    wait_for_boot(device_id)
    launch_app(device_id)
    play_around(device_id, actions=30)  # number of random actions
