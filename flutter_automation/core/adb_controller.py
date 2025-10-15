# import subprocess
# import json
# import os
# import time

# def load_config():
#     with open(os.path.join("config", "settings.json")) as f:
#         return json.load(f)

# def install_app():
#     cfg = load_config()
#     adb = cfg["adb_path"]
#     apk = cfg["flutter_apk_path"]

#     print("📦 Installing Flutter app...")
#     subprocess.run([adb, "install", "-r", apk])
#     print("✅ App installed!")

# def launch_app():
#     cfg = load_config()
#     adb = cfg["adb_path"]
#     package = cfg["package_name"]
#     activity = cfg["main_activity"]

#     print("▶️ Launching Flutter app...")
#     subprocess.run([adb, "shell", "am", "start", "-n", f"{package}/{activity}"])
#     print("✅ App launched!")

# def tap(x, y):
#     cfg = load_config()
#     adb = cfg["adb_path"]
#     subprocess.run([adb, "shell", "input", "tap", str(x), str(y)])

# def swipe(x1, y1, x2, y2, duration=300):
#     cfg = load_config()
#     adb = cfg["adb_path"]
#     subprocess.run([adb, "shell", "input", "swipe", str(x1), str(y1), str(x2), str(y2), str(duration)])


import subprocess
import json
import os
import time

def load_config():
    with open(os.path.join("config", "settings.json")) as f:
        return json.load(f)

def get_adb():
    return load_config()["adb_path"]

def install_app(adb_path, apk_path):
    print("📦 Installing Flutter app...")
    subprocess.run([adb_path, "install", "-r", apk_path])
    print("✅ App installed!")

def launch_app(adb_path, package_name, main_activity):
    print("▶️ Launching Flutter app...")
    subprocess.run([adb_path, "shell", "am", "start", "-n", f"{package_name}/{main_activity}"])
    print("✅ App launched!")

def tap(adb_path, x, y):
    subprocess.run([adb_path, "shell", "input", "tap", str(x), str(y)])

def swipe(adb_path, x1, y1, x2, y2, duration=300):
    subprocess.run([adb_path, "shell", "input", "swipe", str(x1), str(y1), str(x2), str(y2), str(duration)])
