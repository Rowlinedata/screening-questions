"""Score a classifier on data/questions.csv.

    python score.py                      the rules in rules.py
    python score.py --predictions p.csv  any other tool: a CSV with the columns text,topic

Exits with 1 when rules.py gets something wrong that is not in data/known_misses.txt,
or when a line in that file is no longer a miss and should be deleted.
"""
import argparse
import csv
import sys
from pathlib import Path

HERE = Path(__file__).parent


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--predictions", help="CSV with the columns text,topic")
    args = ap.parse_args()
    rows = read(HERE / "data/questions.csv")

    if args.predictions:
        given = {r["text"]: r["topic"] for r in read(args.predictions)}
        missing = sum(r["text"] not in given for r in rows)
        if missing:
            sys.exit(f"{missing} of {len(rows)} questions have no prediction.")
        guess = [given[r["text"]] for r in rows]
    else:
        from rules import topic
        guess = [topic(r["text"], [o for o in r["options"].split(" | ") if o]) for r in rows]

    for batch in sorted({r["batch"] for r in rows}, key=int):
        part = [(r["topic"], g) for r, g in zip(rows, guess) if r["batch"] == batch]
        print(f"batch {batch}: {len(part)} questions")
        print(f"  {'topic':32}{'on topic':>10}{'caught':>8}{'false alarms':>14}")
        sums = [0, 0, 0]
        for t in sorted({t for t, _ in part} - {"none"}):
            n = [sum(a == t for a, _ in part), sum(a == t == g for a, g in part), sum(g == t != a for a, g in part)]
            sums = [x + y for x, y in zip(sums, n)]
            print(f"  {t:32}{n[0]:>10}{n[1]:>8}{n[2]:>14}")
        print(f"  {'all':32}{sums[0]:>10}{sums[1]:>8}{sums[2]:>14}\n")

    bad = [(r, g) for r, g in zip(rows, guess) if g != r["topic"]]
    print(f"{len(bad)} wrong out of {len(rows)}")
    for r, g in bad:
        print(f"- [{r['language']}] {r['company']}: {r['text'][:110]}\n    expected {r['topic']}, got {g}")

    if args.predictions:
        return
    known = set((HERE / "data/known_misses.txt").read_text(encoding="utf-8").splitlines()) - {""}
    now = {r["text"] for r, _ in bad}
    for t in sorted(now - known):
        print(f"\nNEW MISTAKE: {t}")
    for t in sorted(known - now):
        print(f"\nFIXED, delete this line from data/known_misses.txt: {t}")
    sys.exit(now != known)


if __name__ == "__main__":
    main()
