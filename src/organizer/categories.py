from pathlib import Path


EXTENSION_GROUPS = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".svg", ".heic", ".tif", ".tiff"},
    "Documents": {".pdf", ".doc", ".docx", ".odt", ".txt", ".rtf", ".xls", ".xlsx", ".csv", ".ppt", ".pptx"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".webm", ".wmv", ".m4v"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a", ".aac", ".ogg", ".wma"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "Installers": {".exe", ".msi", ".msix", ".appx"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".yml", ".yaml", ".cs", ".cpp", ".h", ".java"},
}


def category_for(path: Path) -> str:
    suffix = path.suffix.casefold()
    for category, extensions in EXTENSION_GROUPS.items():
        if suffix in extensions:
            return category
    return "Other"
