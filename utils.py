from pathlib import Path
from typing import Iterable, List, Tuple


def ensure_directory(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def sanitize_name(value: str) -> str:
    invalid_chars = "\\/:*?\"<>|"
    cleaned = "".join(ch if ch not in invalid_chars else "_" for ch in value)
    return cleaned.strip() or "presentation"


def chunked(items: Iterable, size: int) -> List[List[object]]:
    result: List[List[object]] = []
    batch: List[object] = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            result.append(batch)
            batch = []
    if batch:
        result.append(batch)
    return result


def normalize_coordinates(width: int, height: int, coordinates: List[Tuple[float, float, float, float]]) -> List[Tuple[int, int, int, int]]:
    normalized = []
    for x, y, w, h in coordinates:
        normalized.append((int(x * width), int(y * height), int(w * width), int(h * height)))
    return normalized
