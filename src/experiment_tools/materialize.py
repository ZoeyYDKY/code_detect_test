from __future__ import annotations

import shutil
from pathlib import Path

from .catalog import get_task


def materialize_task(task_id: str, destination: Path, overwrite: bool = False) -> Path:
    task = get_task(task_id)
    if not task.path.exists():
        raise FileNotFoundError(f"Task template is missing: {task.path}")

    destination = Path(destination)
    if destination.exists():
        if not overwrite:
            raise FileExistsError(f"Destination already exists: {destination}")
        shutil.rmtree(destination)

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(task.path, destination)
    return destination
