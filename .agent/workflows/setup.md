---
description: Dev environment setup for MXF Sound Extractor
---

# Development Environment Setup

## Prerequisites

- Python 3.12+ installed and available on PATH
- pip (comes with Python)
- Internet connection (for FFmpeg download on first run)

## Steps

1. Navigate to project root:
```powershell
cd c:\Users\bairg\mxfsound
```

2. Create a virtual environment:
```powershell
python -m venv .venv
```

// turbo
3. Activate the virtual environment:
```powershell
.\.venv\Scripts\Activate.ps1
```

// turbo
4. Install dependencies:
```powershell
pip install -r requirements.txt
```

5. Verify installation:
```powershell
python -c "import tkinter; print('tkinter OK')"
```

## Notes

- tkinter is included with standard Python installation on Windows
- FFmpeg is NOT needed during development — it will be auto-downloaded at runtime
- The `.venv` directory is gitignored
