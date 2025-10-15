from core import emulator_manager, adb_controller
import time

def main():
    cfg = adb_controller.load_config()
    adb_path = cfg["adb_path"]
    apk_path = cfg["flutter_apk_path"]
    package_name = cfg["package_name"]
    main_activity = cfg["main_activity"]
    emulator_path = cfg["emulator_path"]

    # 1️⃣ List all available emulators
    avds = emulator_manager.list_avds(emulator_path)
    print(f"Available emulators: {avds}")

    # 2️⃣ Launch all emulators
    for avd in avds:
        emulator_manager.launch_emulator(avd, emulator_path)
        time.sleep(5)  # small delay between launches

    # 3️⃣ Install and launch app on first emulator (for demo)
    adb_controller.install_app(adb_path, apk_path)
    adb_controller.launch_app(adb_path, package_name, main_activity)

    # 4️⃣ Play around (tap + swipe demo)
    time.sleep(5)
    adb_controller.tap(adb_path, 300, 500)
    time.sleep(2)
    adb_controller.swipe(adb_path, 300, 1000, 300, 300, 400)
    print("🎉 Automation finished!")

if __name__ == "__main__":
    main()
