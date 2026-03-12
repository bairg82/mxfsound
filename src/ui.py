import os
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from ffmpeg_manager import FFmpegManager
from converter import AudioConverter

class AppUI:
    def __init__(self, root, input_file=None):
        self.root = root
        self.root.title("MXF Sound Extractor")
        self.root.geometry("400x150")
        self.root.resizable(False, False)
        
        # Center window
        self.root.eval('tk::PlaceWindow . center')

        self.input_file = input_file
        
        self.status_var = tk.StringVar(value="Inicializálás...")
        self.status_label = ttk.Label(self.root, textvariable=self.status_var, wraplength=380, justify="center")
        self.status_label.pack(pady=(20, 10))

        self.progress_var = tk.DoubleVar(value=0.0)
        self.progress_bar = ttk.Progressbar(self.root, variable=self.progress_var, maximum=100.0, length=300)
        self.progress_bar.pack(pady=10)

        # Start the workflow automatically
        self.root.after(100, self.start_workflow)

    def _select_file(self) -> str:
        """Opens a file dialog to select an .mxf file if none was provided."""
        file_path = filedialog.askopenfilename(
            title="Válassz egy MXF videót",
            filetypes=[("MXF Files", "*.mxf"), ("All Files", "*.*")]
        )
        return file_path

    def start_workflow(self):
        # 1. Get input file
        if not self.input_file:
            self.input_file = self._select_file()
            
        if not self.input_file or not os.path.exists(self.input_file):
            # User cancelled or invalid file
            self.root.destroy()
            return

        if not self.input_file.lower().endswith('.mxf'):
            messagebox.showerror("Hiba", "Csak .mxf kiterjesztésű fájlok támogatottak!")
            self.root.destroy()
            return

        # 2. Start background thread to avoid freezing UI
        threading.Thread(target=self._process_file, daemon=True).start()

    def _update_progress(self, message: str, percent: float):
        """Thread-safe UI update"""
        self.root.after(0, lambda: self.status_var.set(message))
        self.root.after(0, lambda: self.progress_var.set(percent * 100))

    def _process_file(self):
        try:
            # Step 1: FFmpeg Manager
            manager = FFmpegManager()
            if not manager.is_installed():
                self._update_progress("FFmpeg letöltése...", 0.0)
                def dl_callback(p):
                    self._update_progress(f"FFmpeg letöltése és kicsomagolása... ({int(p*100)}%)", p)
                ffmpeg_exe = manager.download_and_extract(progress_callback=dl_callback)
            else:
                ffmpeg_exe = manager.ffmpeg_exe

            # Step 2: Convert
            converter = AudioConverter(ffmpeg_exe)
            
            def conv_callback(p):
                self._update_progress(f"MP3 konvertálás folyamatban... ({int(p*100)}%)", p)
                
            self._update_progress("MP3 konvertálás indítása...", 0.0)
            output_mp3 = converter.convert_mxf_to_mp3(self.input_file, progress_callback=conv_callback)

            # Done
            self.root.after(0, lambda: self._conversion_done(output_mp3))

        except Exception as e:
            self.root.after(0, lambda: self._show_error(str(e)))

    def _conversion_done(self, output_file: str):
        self._update_progress("Kész!", 1.0)
        messagebox.showinfo("Siker", f"A konvertálás sikeresen befejeződött!\n\nMementve ide:\n{output_file}")
        self.root.destroy()

    def _show_error(self, error_msg: str):
        messagebox.showerror("Hiba történt", f"Váratlan hiba lépett fel:\n\n{error_msg}")
        self.root.destroy()

def run_gui(input_file=None):
    root = tk.Tk()
    
    # Optional: set icon if exists
    icon_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'icon.ico')
    if os.path.exists(icon_path):
        try:
            root.iconbitmap(icon_path)
        except:
            pass
            
    app = AppUI(root, input_file)
    root.mainloop()
