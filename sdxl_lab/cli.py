"""offline cli: ledger check and ec2 computed-cost lookup."""

import json
import sys
from pathlib import Path

from sdxl_lab.pricing import COMPUTED_EC2_EXAMPLES, ec2_cost_usd


def check_runs(runs_dir):
    errors = []
    root = Path(runs_dir)
    if not root.exists():
        return [f"runs dir missing: {root}"]
    for path in sorted(root.rglob("*.json")):
        if path.name == "manifest.json":
            continue
        try:
            json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            errors.append(f"{path}: bad json: {exc}")
    for path in sorted(root.rglob("*.jsonl")):
        for lineno, line in enumerate(path.read_text().splitlines(), 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{path}:{lineno}: bad json: {exc}")
                continue
            for key in ("ts", "lane", "model", "cost_usd"):
                if key not in row:
                    errors.append(f"{path}:{lineno}: missing key {key}")
    return errors


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) == 2 and argv[0] == "check":
        errors = check_runs(argv[1])
        for error in errors:
            print(f"runlog: {error}")
        if errors:
            return 1
        print(f"runlog: ok ({argv[1]})")
        return 0
    if len(argv) == 1 and argv[0] == "ec2-examples":
        total_h = 0.0
        total_usd = 0.0
        for key, hours in COMPUTED_EC2_EXAMPLES:
            cost = ec2_cost_usd(key, hours)
            total_h += hours
            total_usd += cost
            print(f"{key}\t{hours}h\t{cost} usd (computed)")
        print(f"total\t{total_h:.2f}h\t{round(total_usd, 2)} usd (computed, not billed)")
        return 0
    print("usage: sdxl-lab check <runs-dir> | ec2-examples")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
