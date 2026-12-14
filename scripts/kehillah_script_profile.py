"""Summarize a CK3 Script.Profiling.Export CSV without external dependencies."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--match", help="Filter by text in file, type, or variant")
    parser.add_argument("--limit", type=int, default=20, help="Rows in each ranking")
    args = parser.parse_args()

    with args.capture.open(encoding="utf-8-sig", newline="") as source:
        first_line = source.readline()
        if first_line.startswith("#"):
            print(first_line.strip())
        else:
            source.seek(0)
        reader = csv.DictReader(source)
        required = {"file", "line", "type", "variant", "call_count", "total_time", "self_time", "max_time"}
        if not required.issubset(reader.fieldnames or []):
            parser.error("expected a CSV from CK3 Script.Profiling.Export")
        rows = list(reader)

    if args.match:
        needle = args.match.casefold()
        rows = [
            row for row in rows
            if any(needle in row[field].casefold() for field in ("file", "type", "variant"))
        ]
    else:
        rows = [
            row for row in rows
            if Path(row["file"].replace("\\", "/")).name.startswith(("kehillah_", "jewish_holiday_"))
        ]

    if not rows:
        print("No matching profiler rows.")
        return

    file_self_times = defaultdict(float)
    for row in rows:
        file_self_times[row["file"]] += float(row["self_time"])

    print("\nFiles by summed self time (native CSV units)")
    for file, self_time in sorted(file_self_times.items(), key=lambda pair: pair[1], reverse=True)[:args.limit]:
        print(f"{self_time:12.6g}  {file}")

    print("\nScript sites by self time (native CSV units)")
    print(f"{'Self':>12} {'Total':>12} {'Max':>12} {'Calls':>10}  Script site")
    for row in sorted(rows, key=lambda site: float(site["self_time"]), reverse=True)[:args.limit]:
        location = f'{row["file"]}:{row["line"]}'
        print(
            f'{float(row["self_time"]):12.6g} {float(row["total_time"]):12.6g} '
            f'{float(row["max_time"]):12.6g} {int(row["call_count"]):10d}  '
            f'{location} {row["type"]} {row["variant"]}'
        )


if __name__ == "__main__":
    main()
