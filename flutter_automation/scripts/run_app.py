import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core import emulator_manager, adb_controller, utils

if __name__ == "__main__":
    utils.log("🚀 Starting Flutter automation script...")

    # Step 1: Launch emulator
    emulator_manager.launch_emulator()

    # Step 2: Install app
    adb_controller.install_app()

    # Step 3: Launch Flutter app
    adb_controller.launch_app()

    utils.wait(5)

    # Step 4: Interact (tap and swipe)
    adb_controller.tap(300, 500)
    utils.wait(2)
    adb_controller.swipe(300, 1000, 300, 300, 400)

    utils.log("🎉 Automation finished successfully!")
