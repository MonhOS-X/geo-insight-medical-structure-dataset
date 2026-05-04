import csv
from collections import Counter, defaultdict
from pathlib import Path


DATA_PATH = Path("data") / "v1.1.0" / "content_variants.csv"
EXAM_PATH = Path("data") / "v1.1.0" / "qa_exam.csv"
REQUIRED_STRUCTURES = {"faq", "list", "paragraph"}


def main():
    rows = []
    with DATA_PATH.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            rows.append(row)

    print(f"rows: {len(rows)}")
    print("structure counts:")
    print(Counter(row["structure_type"] for row in rows))

    by_sample = defaultdict(set)
    for row in rows:
        by_sample[row["sample_id"]].add(row["structure_type"])

    complete = sum(
        1 for structures in by_sample.values() if REQUIRED_STRUCTURES <= structures
    )
    print(f"samples: {len(by_sample)}")
    print(f"complete structure coverage: {complete / len(by_sample):.3f}")

    if EXAM_PATH.exists():
        with EXAM_PATH.open("r", encoding="utf-8", newline="") as handle:
            exam_rows = sum(1 for _ in csv.DictReader(handle))
        print(f"exam rows: {exam_rows}")


if __name__ == "__main__":
    main()
