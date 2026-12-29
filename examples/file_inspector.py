"""Companion utility for files_type.md: inspect extensions, MIME types, and double-extension risks."""

import mimetypes
from pathlib import Path
import sys

CATEGORY_MAP: dict[str, set[str]] = {
    "Text / Document": {".txt", ".doc", ".docx", ".pdf", ".rtf", ".md"},
    "Image": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "Video": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Archive": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Executable": {".exe", ".msi", ".bat", ".sh", ".apk", ".vbs", ".scr"},
    "Source Code": {".py", ".c", ".cpp", ".java", ".js", ".html", ".css", ".php", ".sql"},
    "Spreadsheet": {".xls", ".xlsx", ".csv"},
    "Presentation": {".ppt", ".pptx", ".odp"},
    "Database": {".db", ".sqlite", ".mdb", ".accdb"},
    "Config": {".ini", ".cfg", ".conf", ".json", ".xml", ".yaml", ".yml"},
}

RISKY_EXTENSIONS = {".exe", ".bat", ".js", ".vbs", ".apk", ".scr", ".docm", ".msi"}


def inspect_file_type(filename: str) -> dict[str, object]:
    """Classify a filename by extension, MIME type, and double-extension security risk."""
    path = Path(filename)
    suffixes = [s.lower() for s in path.suffixes]
    ext = suffixes[-1] if suffixes else ""

    category = "Unknown"
    for cat, exts in CATEGORY_MAP.items():
        if ext in exts:
            category = cat
            break

    mime_type, _ = mimetypes.guess_type(path.name)
    is_risky = ext in RISKY_EXTENSIONS
    has_suspicious_double_ext = len(suffixes) >= 2 and ext in RISKY_EXTENSIONS

    return {
        "filename": path.name,
        "extension": ext or "(none)",
        "category": category,
        "mime_type": mime_type or "application/octet-stream",
        "is_risky": is_risky,
        "suspicious_double_extension": has_suspicious_double_ext,
    }


def main() -> None:
    targets = sys.argv[1:] or ["MyPhoto.jpg", "Result.pdf", "photo.jpg.exe", "script.py"]
    for target in targets:
        info = inspect_file_type(target)
        warning = " [WARNING: suspicious double extension!]" if info["suspicious_double_extension"] else ""
        print(
            f"{info['filename']:<18} | ext={info['extension']:<6} | "
            f"cat={info['category']:<15} | mime={info['mime_type']}{warning}"
        )


if __name__ == "__main__":
    main()
