from pathlib import Path

from src.models import FilePlan
from src.organizer.categories import category_for


def scan_folder(folder: Path) -> list[FilePlan]:
    files = sorted(
        (path for path in folder.iterdir() if path.is_file() and not path.is_symlink()),
        key=lambda path: path.name.casefold(),
    )
    plans = []
    for path in files:
        try:
            size = path.stat().st_size
        except OSError:
            size = 0
        plans.append(FilePlan(path, category_for(path), size))
    return plans
