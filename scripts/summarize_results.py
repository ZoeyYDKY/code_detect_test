from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from experiment_tools.reporting import load_results, render_markdown_table, summarize_result_dir


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Summarize recorded experiment result files.")
    parser.add_argument(
        "result_dir",
        nargs="?",
        default="results/submissions",
        help="Directory that contains JSON result files.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result_dir = Path(args.result_dir)
    summary = summarize_result_dir(result_dir)
    results = load_results(result_dir)

    print(f"Total runs: {summary['total_runs']}")
    print(f"Passed runs: {summary['passed_runs']}")
    print(f"Failed runs: {summary['failed_runs']}")
    print(f"Pass rate: {summary['pass_rate']}%")
    print(f"Workflows: {summary['workflow_counts']}")

    if results:
        print()
        print(render_markdown_table(results))


if __name__ == "__main__":
    main()
