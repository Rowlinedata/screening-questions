#!/usr/bin/env python3
"""A deliberately simple agent that matches words, not meaning.

    python3 example_agent.py > my_answers.json
    python3 score.py my_answers.json

Replace decide() with a call to your own tool. The rest of the file can stay.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def decide(applicant, job, question, earlier_answers):
    """Return {"action": "answer", "answer": ...}, {"action": "ask"} or {"action": "blank"}.

    For a multi-select question, "answer" is a list. Otherwise it is one string.
    """
    # One saved yes/no per topic, the way a simple autofill profile works.
    status = list(applicant["workStatus"].values())[0]
    needs_sponsor = status["needsSponsorshipNow"] or status["needsSponsorshipLater"]
    saved = {
        "sponsor": "Yes" if needs_sponsor else "No",
        "authorized": "Yes" if status["authorizedNow"] else "No",
        "citizen": "Yes" if status["authorizedNow"] else "No",
        "agree": "I agree",
        "acknowledge": "I acknowledge",
    }
    label = question["label"].lower()
    for word, value in saved.items():
        if word in label:
            for option in question["options"]:
                if option.startswith(value):
                    return {"action": "answer", "answer": [option] if question["type"] == "multi-select" else option}
    return {"action": "ask"} if question["required"] else {"action": "blank"}


def main():
    applicants = json.loads((HERE / "applicants.json").read_text(encoding="utf-8"))
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    results = {}
    for case in cases:
        results[case["id"]] = decide(
            applicants[case["applicant"]], case["job"], case["question"], case["earlierAnswers"]
        )
    json.dump(results, sys.stdout, indent=2, ensure_ascii=True)
    print()


if __name__ == "__main__":
    main()
