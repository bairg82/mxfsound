import os
import sys
import zipfile
import urllib.request
from typing import Callable, Optional

class FFmpegManager:
    """Manages the downloading and local extraction of a standalone FFmpeg binary."""
    
    # URL to the BtbN Windows 64-bit static GPL build
    DOWNLOAD_URL = "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip"
    
    def __init__(self):
        # Store in %LOCALAPPDATA%\mxfsound\ffmpeg
        local_app_data = os.getenv('LOCALAPPDATA', os.path.expanduser('~'))
        self.app_dir = os.path.join(local_app_data, 'mxfsound')
        self.ffmpeg_dir = os.path.join(self.app_dir, 'ffmpeg')
        self.ffmpeg_exe = os.path.join(self.ffmpeg_dir, 'ffmpeg.exe')

    def _get_bundled_ffmpeg(self) -> Optional[str]:
        """Returns the path to bundled ffmpeg.exe if running from a PyInstaller bundle."""
        if hasattr(sys, '_MEIPASS'):
            bundled = os.path.join(sys._MEIPASS, 'ffmpeg.exe')
            if os.path.exists(bundled):
                return bundled
        return None

    def is_installed(self) -> bool:
        """Returns True if ffmpeg.exe is available (bundled or downloaded)."""
        return self._get_bundled_ffmpeg() is not None or os.path.exists(self.ffmpeg_exe)

    def download_and_extract(self, progress_callback: Optional[Callable[[float], None]] = None) -> str:
        """
        Downloads the FFmpeg zip, extracts the ffmpeg.exe, and cleans up.
        If FFmpeg is bundled inside the PyInstaller package, returns immediately.
        Calls the progress_callback with a float between 0.0 and 1.0.
        Returns the path to the installed ffmpeg.exe.
        """
        # Check for bundled FFmpeg first (no download needed)
        bundled = self._get_bundled_ffmpeg()
        if bundled:
            if progress_callback:
                progress_callback(1.0)
            return bundled

        if self.is_installed():
            if progress_callback:
                progress_callback(1.0)
            return self.ffmpeg_exe

        # Ensure directory exists
        os.makedirs(self.ffmpeg_dir, exist_ok=True)
        
        zip_path = os.path.join(self.ffmpeg_dir, "ffmpeg.zip")

        # Download with progress
        def _report_hook(block_num: int, block_size: int, total_size: int):
            if progress_callback and total_size > 0:
                downloaded = block_num * block_size
                progress = min(1.0, downloaded / total_size)
                # Max progress for download is 0.8 (leaving 0.2 for extraction)
                progress_callback(progress * 0.8)

        try:
            urllib.request.urlretrieve(self.DOWNLOAD_URL, zip_path, reporthook=_report_hook)
            
            # Extract
            if progress_callback:
                progress_callback(0.85)
                
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                # Find the ffmpeg.exe inside the zip structure (e.g. ffmpeg-master-latest-win64-gpl/bin/ffmpeg.exe)
                exe_info = next((info for info in zip_ref.infolist() if info.filename.endswith('ffmpeg.exe')), None)
                if not exe_info:
                    raise FileNotFoundError("ffmpeg.exe not found in the downloaded zip file.")
                
                # Extract specifically the executable to self.ffmpeg_exe
                with zip_ref.open(exe_info) as source, open(self.ffmpeg_exe, 'wb') as target:
                    target.write(source.read())
                    
            if progress_callback:
                progress_callback(1.0)

        finally:
            # Cleanup zip file
            if os.path.exists(zip_path):
                try:
                    os.remove(zip_path)
                except OSError:
                    pass

        return self.ffmpeg_exe
