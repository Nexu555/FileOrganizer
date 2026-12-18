import shutil
from pathlib import Path

from src.organizer.paths import available_path


def restore_files(moved: list[tuple[Path, Path]]) -> tuple[int, list[str]]:
    restored = 0
    errors = []
    for original, current in reversed(moved):
        if not current.exists():
            errors.append(f"Missing file: {current.name}")
            continue
        try:
            destination = available_path(original)
            shutil.move(str(current), str(destination))
            restored += 1
        except OSError as error:
            errors.append(f"{current.name}: {error}")
    return restored, errors
