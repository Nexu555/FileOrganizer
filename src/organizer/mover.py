import shutil
from pathlib import Path

from src.models import FilePlan
from src.organizer.paths import available_path


def move_files(plans: list[FilePlan], base_folder: Path) -> tuple[list[tuple[Path, Path]], list[str]]:
    moved = []
    errors = []
    for plan in plans:
        source = plan.source
        if not source.exists() or not source.is_file():
            continue
        destination_folder = base_folder / plan.category
        try:
            destination_folder.mkdir(exist_ok=True)
            destination = available_path(destination_folder / source.name)
            shutil.move(str(source), str(destination))
            moved.append((source, destination))
        except OSError as error:
            errors.append(f"{source.name}: {error}")
    return moved, errors
