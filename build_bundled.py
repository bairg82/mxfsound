"""
Build script for creating MXF Sound Extractor with bundled FFmpeg.

This creates a standalone .exe that does NOT require internet access
on the user's machine — FFmpeg is included inside the executable.

Usage:
    python build_bundled.py
"""

import os
import sys
import subprocess

# Add src to path so we can use FFmpegManager
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from ffmpeg_manager import FFmpegManager


def main() -> None:
    print("=== MXF Sound Extractor — Bundled Build ===\n")

    # Step 1: Ensure FFmpeg is downloaded locally
    print("[1/2] Ensuring FFmpeg is available locally...")
    manager = FFmpegManager()

    def progress(p: float) -> None:
        bar_len = 30
        filled = int(bar_len * p)
        bar = "█" * filled + "░" * (bar_len - filled)
        print(f"\r      [{bar}] {p*100:.0f}%", end="", flush=True)

    ffmpeg_exe = manager.download_and_extract(progress_callback=progress)
    print(f"\n      FFmpeg ready at: {ffmpeg_exe}\n")

    if not os.path.exists(ffmpeg_exe):
        print("ERROR: FFmpeg executable not found. Cannot build bundled version.")
        sys.exit(1)

    # Step 2: Run PyInstaller with --add-binary to bundle ffmpeg.exe
    print("[2/2] Building bundled .exe with PyInstaller...")

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name", "MXF Sound Extractor (Bundled)",
        f"--add-binary={ffmpeg_exe};.",
        "src/main.py",
    ]

    # Add icon if it exists
    icon_path = os.path.join("assets", "icon.ico")
    if os.path.exists(icon_path):
        cmd.insert(-1, f"--icon={icon_path}")

    print(f"      Command: {' '.join(cmd)}\n")
    result = subprocess.run(cmd)

    if result.returncode != 0:
        print("\nERROR: PyInstaller build failed.")
        sys.exit(1)

    output_exe = os.path.join("dist", "MXF Sound Extractor (Bundled).exe")
    if os.path.exists(output_exe):
        size_mb = os.path.getsize(output_exe) / (1024 * 1024)
        print(f"\n✅ Build successful!")
        print(f"   Output: {output_exe}")
        print(f"   Size:   {size_mb:.1f} MB")
    else:
        print(f"\nWARNING: Expected output not found at {output_exe}")


if __name__ == "__main__":
    main()
