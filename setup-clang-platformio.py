import os
from pathlib import Path
import json

project_dir = Path("./")
vscode_dir = project_dir / ".vscode"
clangd_file = project_dir / ".clangd"

# Descobre onde está a toolchain xtensa do PlatformIO
pio_packages = Path.home() / ".platformio" / "packages" / "toolchain-xtensa-esp32" / "bin"
driver = next(pio_packages.glob("xtensa-esp32-elf-g++"))

# ---- cria .clangd ----
clangd_content = """CompileFlags:
  Remove: [
    "-mlongcalls",
    "-fstrict-volatile-bitfields",
    "-fno-tree-switch-conversion"
  ]
"""

clangd_file.write_text(clangd_content)

# ---- cria .vscode/settings.json ----
vscode_dir.mkdir(exist_ok=True)
settings_path = vscode_dir / "settings.json"

settings = {}
if settings_path.exists():
    settings = json.loads(settings_path.read_text())

settings["clangd.arguments"] = [
    f"--query-driver={driver.parent}/xtensa-esp32-elf-*"
]

settings_path.write_text(json.dumps(settings, indent=2))

print("✔ clangd configurado automaticamente para ESP32")