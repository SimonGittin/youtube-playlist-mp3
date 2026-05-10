from pathlib import Path

def ensure_folder(folder: Path):
    folder.mkdir(parents=True, exist_ok=True)

def format_size(size):
    if not size:
        return "Unknown size"

    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} TB"