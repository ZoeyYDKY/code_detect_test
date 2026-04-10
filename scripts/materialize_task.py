from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from experiment_tools.materialize import materialize_task


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Copy a task template into a run directory.")
    parser.add_argument("task_id", help="Task identifier, for example t1-1 or t2-3.")
    parser.add_argument(
        "--workflow",
        default="sandbox",
        help="Workflow label used to group run folders.",
    )
    parser.add_argument(
        "--output-root",
        default="runs",
        help="Parent directory that will receive the copied task.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite the destination directory if it already exists.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    destination = Path(args.output_root) / args.workflow / args.task_id
    created = materialize_task(args.task_id, destination, overwrite=args.force)
    print(created)


if __name__ == "__main__":
    main()
