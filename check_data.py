"""Check that data/questions.csv is well formed. Run it after editing the file."""
import csv
import re
import sys
from pathlib import Path

COLUMNS = ["text", "topic", "options", "field_type", "language", "company", "source_url", "batch"]
TOPICS = {"sponsorship", "work_authorization", "citizenship_or_export_control", "ai_policy", "none"}


def problems(path):
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            yield f"columns must be {','.join(COLUMNS)}"
            return
        seen = {}
        for r in reader:
            n = reader.line_num
            if None in r or None in r.values():
                yield f"line {n}: wrong number of columns (is a comma missing its quotes?)"
                continue
            if not r["text"] or r["text"] != " ".join(r["text"].split()):
                yield f"line {n}: text is empty or has extra spaces"
            if r["text"] in seen:
                yield f"line {n}: same text as line {seen[r['text']]}"
            seen[r["text"]] = n
            if r["topic"] not in TOPICS:
                yield f"line {n}: unknown topic {r['topic']!r}"
            if not re.fullmatch(r"[a-z]{2}", r["language"]):
                yield f"line {n}: language must be a two-letter code"
            if not re.match(r"https?://", r["source_url"]):
                yield f"line {n}: source_url must be a link"
            if not r["batch"].isdigit():
                yield f"line {n}: batch must be a number"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    found = list(problems(Path(__file__).parent / "data/questions.csv"))
    print("\n".join(found) or "questions.csv is fine")
    sys.exit(bool(found))
