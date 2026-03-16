---
description: Build standalone .exe with PyInstaller
---

# Build Workflow

Builds a single standalone `.exe` file that can be distributed to users.

## Prerequisites

- Virtual environment activated (see `/setup` workflow)
- PyInstaller installed (`pip install pyinstaller`)

## Steps

// turbo
1. Ensure PyInstaller is installed:
```powershell
pip install pyinstaller
```

2. Build the .exe:
```powershell
pyinstaller --onefile --windowed --name "MXF Sound Extractor" --icon assets/icon.ico src/main.py
```

**Flags explained:**
- `--onefile`: Single .exe output
- `--windowed`: No console window shown to user
- `--name`: Display name of the executable
- `--icon`: Application icon (optional, remove flag if no icon)

// turbo
3. Check the output:
```powershell
ls dist/
```

4. The `.exe` will be in `dist/MXF Sound Extractor.exe`

## Testing the Build

1. Copy the `.exe` to Desktop
2. **Drag & drop test**: Drag an `.mxf` file onto the `.exe`
3. **Double-click test**: Double-click the `.exe` → file picker should open
4. Verify the output `.mp3` is created next to the original `.mxf`

## Troubleshooting

- If antivirus blocks the .exe → Add exception or sign the executable
- If tkinter import fails → Ensure Python was installed with tkinter support
- If .exe is very large → This is normal for `--onefile` mode (~15-30 MB)

## Distribution

The single `.exe` file is all that needs to be shared with users.
No installation, no dependencies, no configuration required.

---

## Bundled FFmpeg Build (for restricted environments)

If the target machine blocks FFmpeg downloads (e.g. corporate firewall/policy),
use the bundled build which includes FFmpeg inside the `.exe`:

// turbo
1. Run the bundled build script:
```powershell
python build_bundled.py
```

2. The output will be `dist/MXF Sound Extractor (Bundled).exe` (~150+ MB due to included FFmpeg).

**Note:** This version is larger but works without any internet access on the user's machine.
