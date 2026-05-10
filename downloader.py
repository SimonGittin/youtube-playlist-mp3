import os
import yt_dlp

from config import MUSIC_DIR, YDL_OPTIONS
from utils import ensure_folder, format_size


class SilentLogger:
    def debug(self, msg):
        pass

    def warning(self, msg):
        pass

    def error(self, msg):
        pass


def completed_hook(data):
    if data.get("status") != "finished":
        return

    filename = os.path.basename(
        data.get("filename", "Unknown")
    )

    try:
        size = os.path.getsize(data["filename"])
        size_text = format_size(size)

    except Exception:
        size_text = "Unknown size"

    print(f"{filename} | {size_text} | Downloaded")


def open_music_folder():
    os.startfile(MUSIC_DIR)


def download_playlist(url):
    ensure_folder(MUSIC_DIR)

    options = YDL_OPTIONS.copy()

    options.update({
        "quiet": True,
        "no_warnings": True,
        "logger": SilentLogger(),
        "progress_hooks": [completed_hook],
    })

    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])

    print("\nAll downloads completed.")
    open_music_folder()