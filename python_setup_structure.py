import os
import json

project_name = "flutter_automation"

folders = [
    "core",
    "scripts",
    "config",
    "logs"
]

files = {
    "README.md": "# Flutter Automation with Python\nAutomate Flutter app launching and interactions.",
    "config/settings.json": json.dumps({
        "emulator_name": "Pixel_5_API_34",
        "flutter_apk_path": "/path/to/your/flutter_app.apk",
        "package_name": "com.example.myapp",
        "main_activity": ".MainActivity",
        "adb_path": "/Users/yourname/Library/Android/sdk/platform-tools/adb",
        "emulator_path": "/Users/yourname/Library/Android/sdk/emulator/emulator"
    }, indent=4),
}

def create_project_structure():
    os.makedirs(project_name, exist_ok=True)
    for folder in folders:
        os.makedirs(os.path.join(project_name, folder), exist_ok=True)
        print(f"✅ Created folder: {folder}")
    for file_path, content in files.items():
        full_path = os.path.join(project_name, file_path)
        with open(full_path, "w") as f:
            f.write(content)
        print(f"📝 Created file: {file_path}")
    print("\n🎉 Project structure created successfully!")

if __name__ == "__main__":
    create_project_structure()
