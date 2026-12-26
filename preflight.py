"""Check a delimited file without printing its data."""
import argparse
import csv
import json


def inspect(stream, delimiter=",", limit=20):
    reader = csv.reader(stream, delimiter=delimiter, strict=True)
    report = dict(rows=0, columns=0, issues=0, examples=[])

    def flag(message):
        report["issues"] += 1
        if len(report["examples"]) < limit:
            report["examples"].append(f"Line {reader.line_num}: {message}")

    header = next(reader, [])
    if not header:
        raise ValueError("Missing header")
    report["columns"] = len(header)
    seen = {}
    for i, name in enumerate(header, 1):
        key = name.strip().casefold()
        if not key:
            flag(f"empty header in column {i}")
        elif key in seen:
            flag(f"column {i} repeats header of column {seen[key]}")
        else:
            seen[key] = i

    for row in reader:
        report["rows"] += 1
        if len(row) != len(header):
            flag(f"expected {len(header)} fields, found {len(row)}")
        for i, value in enumerate(row, 1):
            if not value.strip():
                flag(f"blank value in column {i}")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--delimiter", choices=[",", ";", "|", "tab"], default=",")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    delimiter = "\t" if args.delimiter == "tab" else args.delimiter
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as stream:
            report = inspect(stream, delimiter)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report))
    else:
        print("{rows} rows | {columns} columns | {issues} issues".format(**report))
        for example in report["examples"]:
            print(example)
        remaining = report["issues"] - len(report["examples"])
        if remaining:
            print(f"{remaining} more issues omitted")
    return int(report["issues"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
