from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class FilePlan:
    source: Path
    category: str
    size_bytes: int
