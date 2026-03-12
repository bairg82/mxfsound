import sys
import os

# Add the src folder to Python path if executed outside
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui import run_gui

def main():
    """
    Entry point for MXF Sound Extractor.
    If a file is dragged and dropped onto the .exe, sys.argv[1] will contain the path.
    Otherwise, we start without arguments and ask the user via a file dialog.
    """
    input_file = None
    
    if len(sys.argv) > 1:
        # sys.argv[1] is the file dropped onto the executable
        input_file = sys.argv[1]
        
    # Start the graphical user interface. 
    # Everything including FFmpeg check and conversion happens inside the GUI thread.
    run_gui(input_file=input_file)

if __name__ == "__main__":
    main()
