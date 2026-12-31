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
        r"|\b(?:require|need)\b[^?!.\r\n]{0,60}\bto (?:commence|start|open) an immigration case\b[^?!.\r\n]{0,40}\bto employ you\b"
        r"|\b(?:require|need)\b.{0,60}\b(?:work permit|(?:work|employment) (?:visa|authori[sz]ation)|(?:visa(?:\s*/\s*permit)?|permit) to work)\b"
        r"|\bparrainage\b.{0,100}\b(?:autorisation de travail|travailler)\b", _I | re.S)),
    ("work_authorization", re.compile(
        r"\b(?:autorisation de travail|autorisée?s? à travailler)\b|"
        r"\bauthori[sz]ed to (?:(?:lawfully|legally) )?work\b|\bwork authori[sz](?:ed|ation)\b|\b(?:legally )?(?:eligible|permitted|entitled|allowed) to work\b"
        r"|\bright to work\b|\blegal(?:ly)? (?:right|able) to work\b|\bwork permit\b"
        r"|\b(?:visa(?:\s*/\s*permit)?|permit) to work\b"
        # Optional Practical Training. "OPT" only in capitals, so "opt-in" stays out.
        r"|\boptional practical training\b|(?-i:\bOPT\b)", _I)),
    ("citizenship_or_export_control", re.compile(
        r"\bcitizen(?:ship)?\b|\bpermanent resident\b|\bnationality\b|\bexport[- ]controls?\b|\bU\.?S\.? person\b", _I)),
    ("ai_policy", re.compile(
        r"(?:\bAI\b|\b[Aa]rtificial [Ii]ntelligence\b).{0,60}\b(?:[Pp]olicy|[Aa]ttestation|[Gg]uidelines|[Cc]onsent)\b"
        r"|\b(?:[Pp]olicy|[Cc]onsent|[Aa]cknowledge|[Uu]nderstand that|[Cc]onfirm)\b.{0,160}(?:\bAI\b|\b[Aa]rtificial [Ii]ntelligence\b)"
        r"|(?i:\binterview recording\b.{0,40}\bAI note[- ]?taker\b.{0,40}\bnotice\b)"
        r"|(?i:\b(?:interview|hiring)\b.{0,240}\bacceptable use of (?:AI|artificial intelligence)\b)", re.S)),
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
