from pathlib import Path

MUSIC_DIR = Path.home() / "Music" / "Downloaded Music"

YDL_OPTIONS = {
    "format": "bestaudio/best",
    "ignoreerrors": True,
    "noplaylist": False,

    # fully silent yt-dlp
    "quiet": True,
    "no_warnings": True,

    "outtmpl": str(MUSIC_DIR / "%(title)s.%(ext)s"),

    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }],
}