from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from experiment_tools.rounds import bootstrap_round


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a prefilled result directory for an experiment round.")
    parser.add_argument("round_id", help="Round identifier, for example round1.")
    parser.add_argument(
        "--output-root",
        default="results",
        help="Directory that will contain the generated round folder.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    created = bootstrap_round(args.round_id, Path(args.output_root))
    print(created)


if __name__ == "__main__":
    main()
