"""The baseline: what is this application question about? Four regular expressions, checked in order.

Change `topic()` any way you like, as long as score.py still runs. Answer options can
identify a status question when its text does not match a topic.
"""
import re

_I = re.IGNORECASE
_WORK = r"(?:work|employment|visa|immigration)"

# Order matters. Many sponsorship questions also say "authorization",
# and the honest answer is often the opposite one.
_TOPICS = [
    ("sponsorship", re.compile(
        rf"\b{_WORK}\b.{{0,80}}\bsponsor|\bsponsor.{{0,120}}\b(?:{_WORK}|authori[sz]ation|permit)\b|\brequire\b.{{0,60}}\bsponsorship\b"
        r"|\b(?:require|need)\b.{0,60}\b(?:work permit|(?:work|employment) (?:visa|authori[sz]ation))\b", _I | re.S)),
    ("work_authorization", re.compile(
        r"\bauthori[sz]ed to work\b|\bwork authori[sz](?:ed|ation)\b|\b(?:legally )?(?:eligible|permitted|entitled|allowed) to work\b"
        r"|\bright to work\b|\blegal(?:ly)? (?:right|able) to work\b|\bwork permit\b", _I)),
    ("citizenship_or_export_control", re.compile(
        r"\bcitizen(?:ship)?\b|\bpermanent resident\b|\bnationality\b|\bexport[- ]controls?\b|\bU\.?S\.? person\b", _I)),
    ("ai_policy", re.compile(
        r"(?:\bAI\b|\b[Aa]rtificial [Ii]ntelligence\b).{0,60}\b(?:[Pp]olicy|[Aa]ttestation|[Gg]uidelines|[Cc]onsent)\b"
        r"|\b(?:[Pp]olicy|[Cc]onsent|[Aa]cknowledge|[Uu]nderstand that|[Cc]onfirm)\b.{0,160}(?:\bAI\b|\b[Aa]rtificial [Ii]ntelligence\b)", re.S)),
]


_STATUS_OPTION = re.compile(r"\b(?:citizen(?:ship)?|permanent residen(?:t|cy)|passport holders?)\b", _I)


def topic(text: str, options: list[str]) -> str:
    """Classify the question text first, then check options for status choices."""
    for name, rx in _TOPICS:
        if rx.search(text):
            return name
    if sum(bool(_STATUS_OPTION.search(option)) for option in options) >= 2:
        return "citizenship_or_export_control"
    return "none"
