# import subprocess
# import time
# import json
# import os

# def load_config():
#     with open(os.path.join("config", "settings.json")) as f:
#         return json.load(f)

# def launch_emulator():
#     config = load_config()
#     emulator = config["emulator_path"]
#     avd_name = config["emulator_name"]

#     print("🚀 Launching emulator...")
#     subprocess.Popen([emulator, "-avd", avd_name])
#     time.sleep(20)
#     print("✅ Emulator started!")

# def check_device(adb_path):
#     subprocess.run([adb_path, "devices"])

import subprocess
import time
import json
import os

def load_config():
    with open(os.path.join("config", "settings.json")) as f:
        return json.load(f)

def list_avds(emulator_path):
    """Return a list of all available AVD names"""
    result = subprocess.run([emulator_path, "-list-avds"], capture_output=True, text=True)
    avds = result.stdout.strip().splitlines()
    return avds

def launch_emulator(avd_name, emulator_path):
    """Launch emulator and wait to boot"""
    print(f"🚀 Launching emulator: {avd_name}")
    subprocess.Popen([emulator_path, "-avd", avd_name])
    print("⏳ Waiting 20s for emulator to start...")
    time.sleep(20)  # adjust as needed
    print(f"✅ Emulator {avd_name} started!")

