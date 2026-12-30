import csv
import sys


def main():
    counts = {}
    reader = csv.reader(sys.stdin, strict=True)
    try:
        header = next(reader, None)
        if header != ["actuator", "status"]:
            raise ValueError("Expected header actuator,status")
        for row in reader:
            if len(row) != 2 or not row[0].strip() or row[1] not in {"OK", "FAULT"}:
                raise ValueError(f"Invalid record at line {reader.line_num}")
            label, status = row
            if status == "FAULT":
                counts[label] = counts.get(label, 0) + 1
    except (csv.Error, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if not counts:
        print("No faults")
    else:
        for label in sorted(counts):
            print(f"{label}: {counts[label]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
