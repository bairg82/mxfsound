# MXF Sound Extractor — Project Instructions

## Overview

**MXF Sound Extractor** (`mxfsound`) — Egy egyszerű Windows asztali alkalmazás, amely `.mxf` videofájlokból kinyeri a hangsávot és `.mp3` formátumban menti el.

**Célközönség:** Technikai tudás nélküli ("nagypapa") felhasználók Windows-on. Semmilyen előzetes telepítés vagy konfiguráció NEM szükséges.

## Core Principles

1. **Zero-config**: Az alkalmazás első indításkor automatikusan letölti az FFmpeg-et, ha szükséges. A felhasználónak SEMMIT nem kell telepítenie.
2. **One-click simplicity**: Drag & drop VAGY dupla kattintás → fájlválasztó → kész.
3. **Single .exe**: PyInstaller-rel egyetlen futtatható fájl, nem kell "kicsomagolni" semmit.
4. **Speech-to-text optimized MP3**: Az MP3 kimenet mono, speech-to-text feldolgozáshoz optimalizált.

## Tech Stack

| Component       | Technology                    |
|-----------------|-------------------------------|
| Language        | Python 3.12+                  |
| GUI             | tkinter (built-in)            |
| Audio engine    | FFmpeg (auto-downloaded)      |
| Packaging       | PyInstaller (single .exe)     |
| MP3 settings    | Mono, 44.1kHz, 128kbps CBR   |

## Project Structure

```
mxfsound/
├── AGENTS.md                 # <-- This file (project instructions)
├── .agent/
│   └── workflows/            # Agent workflow files
│       ├── setup.md          # Dev environment setup
│       └── build.md          # Build .exe workflow
├── src/
│   ├── main.py               # Entry point (drag & drop + file dialog)
│   ├── ffmpeg_manager.py     # FFmpeg download & management
│   ├── converter.py          # MXF → MP3 conversion logic
│   └── ui.py                 # tkinter GUI (progress, messages)
├── assets/
│   └── icon.ico              # App icon (optional)
├── requirements.txt          # Python dependencies
├── build.spec                # PyInstaller spec file
└── README.md                 # User-facing documentation
```

## Key Behaviors

### Drag & Drop Flow
1. User drags `.mxf` file onto `.exe` icon
2. App receives file path as command-line argument
3. FFmpeg check → auto-download if missing
4. Conversion starts → progress bar shown
5. MP3 saved next to original MXF file (same folder, same name, `.mp3` extension)
6. Success message → app closes

### Double-Click Flow (no file dragged)
1. User double-clicks `.exe`
2. File picker dialog opens (filtered to `.mxf`)
3. Same flow as above from step 3

### FFmpeg Management
- On first run, FFmpeg is auto-downloaded to `%LOCALAPPDATA%\mxfsound\ffmpeg\`
- Pre-built static Windows binary from https://github.com/BtbN/FFmpeg-Builds/releases
- Only downloaded once, cached for future use
- Must show download progress to user

### MP3 Output Settings
- **Codec**: libmp3lame
- **Channels**: Mono (1 channel) — optimal for speech-to-text
- **Sample rate**: 44100 Hz
- **Bitrate**: 128 kbps CBR
- **Output location**: Same directory as input file
- **Filename**: `{original_name}.mp3`

## Test Files

A projekt gyökérkönyvtárában két teszt `.mxf` fájl található:

| Fájl | Méret | Cél |
|------|-------|-----|
| `DOM_4248.MXF` | ~870 MB (kis) | Gyors tesztelés, fejlesztés közbeni próbálgatás |
| `284_5376.MXF` | ~5.4 GB (nagy) | Nagyméretű fájl stressz-teszt, teljesítmény ellenőrzés |

> **Megjegyzés**: Ezek a fájlok `.gitignore`-ban vannak, NEM kerülnek verziókezelésbe a méretük miatt.

## Coding Standards

- **Language**: Python 3.12+, type hints everywhere
- **Encoding**: UTF-8 for all files
- **Comments**: English code comments, Hungarian user-facing strings
- **Error handling**: All errors shown in GUI message boxes (Hungarian), never raw tracebacks
- **Logging**: To `%LOCALAPPDATA%\mxfsound\logs\` for debugging

## Git Commit Standards
- **Commit üzenetek**: A commit üzenet megírásakor MINDIG meg kell nézni a legutóbbi commit és az aktuális állapot különbségét (`git diff`), és _kizárólag_ az alapján kell megírni az üzenetet.
- Az üzenetből tisztán látszódnia kell, hogy valójában mi változott.

## Important Notes

- **NEVER** assume FFmpeg is installed system-wide
- **NEVER** show terminal/console windows to the user
- **ALWAYS** test on Windows (this is a Windows-only application)
- **ALWAYS** show progress feedback during conversion and FFmpeg download
- The output `.mp3` MUST be usable by speech-to-text tools (Whisper, Google STT, etc.)
