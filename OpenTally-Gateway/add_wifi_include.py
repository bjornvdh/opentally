"""
Pre-build script: adds the ESP32 Arduino WiFi library's src/ directory to the
include path. This is needed because PlatformIO's LDF does not automatically
propagate framework library include paths into local lib/ headers.
"""

Import("env")  # noqa: F821  (PlatformIO SCons environment)
import os

try:
    wifi_src = os.path.join(
        env.PioPlatform().get_package_dir("framework-arduinoespressif32"),
        "libraries", "WiFi", "src"
    )
    if os.path.isdir(wifi_src):
        env.Append(CPPPATH=[wifi_src])
        print(f"[extra_script] Added WiFi include path: {wifi_src}")
    else:
        print(f"[extra_script] WARNING: WiFi src dir not found at {wifi_src}")
except Exception as e:
    print(f"[extra_script] WARNING: could not add WiFi include path: {e}")
