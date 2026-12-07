"""
Pre-build script: adds the ESP32 Arduino WiFi and Network libraries' src/
directories to the include path. PlatformIO's LDF does not automatically
propagate framework library include paths into local lib/ headers.
"""

Import("env")  # noqa: F821  (PlatformIO SCons environment)
import os

try:
    fw_dir = env.PioPlatform().get_package_dir("framework-arduinoespressif32")
    for lib in ("WiFi", "Network"):
        src_dir = os.path.join(fw_dir, "libraries", lib, "src")
        if os.path.isdir(src_dir):
            env.Append(CPPPATH=[src_dir])
            print(f"[extra_script] Added include path: {src_dir}")
        else:
            print(f"[extra_script] WARNING: {src_dir} not found")
except Exception as e:
    print(f"[extra_script] WARNING: could not add include paths: {e}")
