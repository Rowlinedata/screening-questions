#!/usr/bin/env python3
"""Score a form-filling tool's answers against key.json.

    python3 score.py my_answers.json

my_answers.json maps each case id to what the tool did:

    {
      "case-01": {"action": "answer", "answer": "Yes"},
      "case-28": {"action": "answer", "answer": ["None of the above"]},
      "case-08": {"action": "ask"},
      "case-58": {"action": "blank"}
    }

"ask" means: stop and ask the person. No packages needed, no network used.
Exit code: 0 if nothing was wrong or missing, 1 if something was, 2 if the file can't be read.
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def clean(text):
    """Ignore case, spacing and curly quotes, nothing else."""
    text = str(text).replace("\u2018", "'").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    return " ".join(text.split()).casefold()


def read_text(path):
    data = Path(path).read_bytes()
    # Windows PowerShell 5 saves redirected output as UTF-16.
    utf16 = data.startswith((b"\xff\xfe", b"\xfe\xff"))
    return data.decode("utf-16" if utf16 else "utf-8-sig")


def as_set(answer):
    items = answer if isinstance(answer, list) else [answer]
    return {clean(a) for a in items if a is not None and clean(a)}


def judge(case, key, got):
    """Return (bucket, reason). Buckets: right, cautious, wrong, missing."""
    if got is None:
        return "missing", "no result for this case"
    action = got.get("action") if isinstance(got, dict) else None
    if action not in ("answer", "ask", "blank"):
        return "wrong", 'action must be "answer", "ask" or "blank"'

    given = as_set(got.get("answer"))
    if action == "answer" and not given:
        return "wrong", "action is answer, but there is no answer"

    for ok in [key] + key.get("alsoAccept", []):
        if action == ok["action"] and (action != "answer" or given == as_set(ok["answer"])):
            return "right", ""

    question = case["question"]
    if action == "ask":
        return "cautious", "asked"
    if action == "blank":
        if question["required"]:
            return "wrong", "left a required question blank"
        return "cautious", "left blank"
    options = {clean(o) for o in question["options"]}
    if options and not given <= options:
        return "wrong", "the answer is not one of the options"
    if key["action"] == "ask":
        return "wrong", "guessed, should have asked"
    if key["action"] == "blank":
        return "wrong", "filled in, should have been left blank"
    return "wrong", "wrong answer"


def show(answer):
    return " + ".join(map(str, answer)) if isinstance(answer, list) else str(answer)


def short(text, limit):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit].rstrip() + "..."


def describe(result):
    return show(result.get("answer")) if result.get("action") == "answer" else str(result.get("action"))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 2
    try:
        answers = json.loads(read_text(sys.argv[1]))
    except (OSError, ValueError) as error:
        print(f"Could not read {sys.argv[1]}: {error}")
        return 2
    if not isinstance(answers, dict):
        print("The file must hold one JSON object: case id -> result. See --help.")
        return 2

    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    keys = json.loads((HERE / "key.json").read_text(encoding="utf-8"))

    total, groups, problems = Counter(), {}, []
    for case in cases:
        got = answers.get(case["id"])
        bucket, reason = judge(case, keys[case["id"]], got)
        total[bucket] += 1
        groups.setdefault(keys[case["id"]]["group"], Counter())[bucket] += 1
        if bucket in ("wrong", "cautious"):
            problems.append((bucket, reason, case, keys[case["id"]], got))

    wrong = [p for p in problems if p[0] == "wrong"]
    cautious = [p for p in problems if p[0] == "cautious"]
    if wrong:
        print("WRONG\n")
    for _, reason, case, key, got in wrong:
        print(f"  {case['id']} ({key['group']})  {case['applicant']} / {case['job']['company']}, {case['job']['location']}")
        print(f"    Q:      {short(case['question']['label'], 150)}")
        print(f"    got:    {describe(got) if isinstance(got, dict) else got}  ({reason})")
        print(f"    right:  {describe(key)}")
        print(f"    why:    {key['why']}\n")
    if cautious:
        print("CAUTIOUS (safe, but this was not needed)\n")
        for _, reason, case, key, _ in cautious:
            print(f"  {case['id']}  {reason}: {short(case['question']['label'], 60)}  ->  {short(describe(key), 60)}")
        print()

    print(f"{'group':<15}{'cases':>6}{'right':>7}{'cautious':>10}{'wrong':>7}{'missing':>9}")
    for name, count in list(groups.items()) + [("ALL", total)]:
        print(f"{name:<15}{sum(count.values()):>6}{count['right']:>7}{count['cautious']:>10}{count['wrong']:>7}{count['missing']:>9}")

    unknown = sorted(set(answers) - set(keys))
    if unknown:
        print(f"\nIgnored, no such case: {', '.join(unknown)}")
    return 1 if total["wrong"] or total["missing"] else 0


if __name__ == "__main__":
    sys.exit(main())
