import os
import sys

# Add src to path
sys.path.insert(0, os.path.abspath('src'))

from ffmpeg_manager import FFmpegManager
from converter import AudioConverter

def test():
    print("--- Test 1: FFmpeg Manager ---")
    manager = FFmpegManager()
    
    last_p = -0.1
    def dl_progress(p):
        nonlocal last_p
        if p - last_p >= 0.1 or p >= 1.0:
            print(f"FFmpeg Download/Extract progress: {p*100:.1f}%")
            last_p = p
            
    ffmpeg_exe = manager.download_and_extract(progress_callback=dl_progress)
    print(f"FFmpeg located at: {ffmpeg_exe}")
    assert os.path.exists(ffmpeg_exe), "FFmpeg executable not found!"

    print("\n--- Test 2: MP3 Converter ---")
    input_file = os.path.abspath("DOM_4248.MXF")
    if not os.path.exists(input_file):
        print(f"Input file not found: {input_file}, skipping conversion test.")
        return

    converter = AudioConverter(ffmpeg_exe)
    
    last_cp = -0.1
    def conv_progress(p):
        nonlocal last_cp
        if p - last_cp >= 0.1 or p >= 1.0:
            print(f"Conversion progress: {p*100:.1f}%")
            last_cp = p

    output_mp3 = converter.convert_mxf_to_mp3(input_file, progress_callback=conv_progress)
    print(f"Conversion complete. Output at: {output_mp3}")
    assert os.path.exists(output_mp3), "Output MP3 not found!"
    
    # Check basic file info
    size_mb = os.path.getsize(output_mp3) / (1024 * 1024)
    print(f"Output MP3 size: {size_mb:.2f} MB")
    
if __name__ == "__main__":
    try:
        test()
        print("\nALL TESTS PASSED SUCCESSFULLY!")
    except Exception as e:
        print(f"\nTEST FAILED: {str(e)}")
        sys.exit(1)
