import os
import subprocess
import re
from typing import Callable, Optional

class AudioConverter:
    """Handles the execution of FFmpeg to convert MXF to MP3."""
    
    def __init__(self, ffmpeg_path: str):
        if not os.path.exists(ffmpeg_path):
            raise FileNotFoundError(f"FFmpeg not found at {ffmpeg_path}")
        self.ffmpeg_path = ffmpeg_path

    def _get_duration(self, input_file: str) -> float:
        """Runs ffprobe to get the total duration of the media file in seconds."""
        # Note: ffprobe should be in the same folder if we extracted it, but we only extracted ffmpeg.exe.
        # Alternatively, we can run ffmpeg with no output and parse the duration from stderr.
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        
        cmd = [self.ffmpeg_path, "-i", input_file]
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            startupinfo=startupinfo,
            text=True
        )
        _, stderr = process.communicate()
        
        # Look for "Duration: 00:00:15.54"
        match = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", stderr)
        if match:
            hours, minutes, seconds = match.groups()
            total_seconds = int(hours) * 3600 + int(minutes) * 60 + float(seconds)
            return total_seconds
        return 0.0

    def convert_mxf_to_mp3(self, input_file: str, progress_callback: Optional[Callable[[float], None]] = None) -> str:
        """
        Converts the input .mxf to .mp3 in the same directory.
        Outputs mono, 44.1kHz, 128kbps CBR MP3 optimized for Speech-to-Text.
        Calls the progress_callback with a float between 0.0 and 1.0.
        Returns the output file path.
        """
        if not os.path.isfile(input_file):
            raise FileNotFoundError(f"Input file does not exist: {input_file}")

        input_dir = os.path.dirname(input_file)
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = os.path.join(input_dir, f"{base_name}.mp3")

        # Get total duration for progress calculation
        total_duration = self._get_duration(input_file)

        # ffmpeg -y -i input.mxf -vn -acodec libmp3lame -ac 1 -ar 44100 -ab 128k output.mp3
        cmd = [
            self.ffmpeg_path,
            "-y",  # Overwrite output
            "-i", input_file,
            "-vn",  # No video
            "-acodec", "libmp3lame",
            "-ac", "1",  # Mono
            "-ar", "44100",  # Sample rate
            "-ab", "128k",  # Bitrate
            output_file
        ]

        # Hide console window on Windows
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            startupinfo=startupinfo,
            text=True,
            bufsize=1, # Line buffered
            universal_newlines=True
        )

        if progress_callback and total_duration > 0:
            # Parse stderr output line by line for progress
            # Look for "time=00:00:05.12"
            time_pattern = re.compile(r"time=(\d+):(\d+):(\d+\.\d+)")
            
            for line in process.stderr:
                match = time_pattern.search(line)
                if match:
                    hours, minutes, seconds = match.groups()
                    current_time = int(hours) * 3600 + int(minutes) * 60 + float(seconds)
                    progress = min(1.0, current_time / total_duration)
                    progress_callback(progress)

        process.wait()

        if process.returncode != 0:
            raise RuntimeError(f"FFmpeg conversion failed. Expected output at {output_file}")
            
        if progress_callback:
            progress_callback(1.0)

        return output_file
