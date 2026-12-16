#!/usr/bin/env python3
"""Local editorial checks; no network, factual verification, scoring, or sending."""

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys
import unicodedata


# Guide page 26, Table 24. Approximate main-body count; targets remain warnings.
WORD_RANGES = {"A": (170, 230), "B": (200, 280), "C": (200, 280), "D": (60, 120)}
PLACEHOLDER = re.compile(
    r"\[(?:YOUR\s+INPUT|VERIFY|TODO)\b[^\]\n]*(?:\]|$)"
    r"|\[[^\]\n]+\](?!\s*\()"
    r"|\{\{[^}\n]+\}\}|<\s*(?:name|surname|familyname|institution|dates|intake)\s*>",
    re.IGNORECASE | re.MULTILINE,
)
GREETING = re.compile(r"^(?:Dear|Hello)\s+(.+?)[,:]?\s*$", re.IGNORECASE)
SIGNOFF = re.compile(
    r"^(?:Best(?: regards| wishes)?|Kind regards|Regards|Sincerely|Yours sincerely)[,!]?\s*$",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Finding:
    level: str
    code: str
    message: str


def normalize(value):
    """Normalize identity text for comparison without discarding diacritics."""
    return unicodedata.normalize("NFKC", value).casefold().strip()


def split_email(text):
    """Return subject, message and whether Subject was the first nonblank line."""
    lines = text.lstrip("\ufeff").splitlines()
    first = next((i for i, line in enumerate(lines) if line.strip()), None)
    if first is not None and lines[first].strip().lower().startswith("subject:"):
        return lines[first].split(":", 1)[1].strip(), "\n".join(lines[first + 1:]).strip(), True
    return "", "\n".join(lines).strip(), False


def body_text(message):
    """Exclude a leading greeting and conventional signature from word count."""
    lines = message.splitlines()
    if lines and GREETING.match(lines[0].strip()):
        lines = lines[1:]
    for i, line in enumerate(lines):
        if SIGNOFF.fullmatch(line.strip()):
            lines = lines[:i]
            break
    return "\n".join(lines).strip()


def lint(text, template="A", surname=None, final=False):
    """Return findings and approximate body word count; warnings are editorial."""
    if template not in WORD_RANGES:
        raise ValueError("template must be A, B, C or D")
    findings = []
    subject, message, has_subject = split_email(text)
    if not has_subject or not subject:
        findings.append(Finding("ERROR", "subject", "Add a nonempty Subject: first line."))
    elif len(subject.split()) > 12:
        findings.append(Finding("WARN", "subject-word-count", "Subject exceeds about 12 words; review clarity and brevity."))
    elif len(subject) > 100:
        findings.append(Finding("WARN", "subject-length", "Subject exceeds 100 characters; review brevity."))

    placeholders = PLACEHOLDER.findall(text)
    if placeholders:
        findings.append(Finding("ERROR" if final else "WARN", "placeholders",
                                f"Resolve {len(placeholders)} placeholder(s) before sending."))

    words = re.findall(r"\b[\w]+(?:[’'\-][\w]+)*\b", body_text(message), re.UNICODE)
    if not words:
        findings.append(Finding("ERROR", "body", "Email body is empty."))
    else:
        low, high = WORD_RANGES[template]
        if not low <= len(words) <= high:
            findings.append(Finding("WARN", "word-count",
                                    f"Approximate body count {len(words)}; guide template target {low}-{high}."))

    first_line = next((line.strip() for line in message.splitlines() if line.strip()), "")
    greeting = GREETING.match(first_line)
    if not greeting:
        findings.append(Finding("WARN", "greeting", "Review greeting and recipient title/name."))
    elif surname:
        target = normalize(surname)
        recipient = normalize(greeting.group(1))
        if not re.search(r"(?<!\w)" + re.escape(target) + r"(?!\w)", recipient):
            findings.append(Finding("ERROR", "surname", "Greeting does not match the supplied family name."))

    if re.search(r"\b(?:to whom it may concern|dear sir\s*/\s*madam)\b", message, re.I):
        findings.append(Finding("WARN", "generic-greeting", "Review generic salutation for this selected target."))
    if template != "D" and not re.search(r"\?|\b(?:would|could|may)\s+(?:you|I|we)\b", message, re.I):
        findings.append(Finding("WARN", "ask", "No obvious question found; review the intended ask."))
    if re.search(r"\battach(?:ed|ment|ments)\b", message, re.I):
        findings.append(Finding("WARN", "attachments", "Manually verify mentioned attachments exist and are included."))
    return findings, len(words)


def main(argv=None):
    """Read UTF-8 input, print findings, and return 0 clean/warnings, 1 errors, 2 input failure."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--template", choices=tuple(WORD_RANGES), default="A")
    parser.add_argument("--surname", help="Expected family name, with spaces/diacritics preserved")
    parser.add_argument("--final", action="store_true", help="Treat unresolved placeholders as errors")
    args = parser.parse_args(argv)
    if args.surname is not None and not args.surname.strip():
        parser.error("--surname must not be blank")
    try:
        text = args.draft.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"ERROR input: {exc}", file=sys.stderr)
        return 2
    findings, count = lint(text, args.template, args.surname, args.final)
    print(f"Approximate body words: {count}")
    for finding in findings:
        print(f"{finding.level} {finding.code}: {finding.message}")
    print("Manual review required: facts, route, recipient, attachments, and send authorization.")
    return 1 if any(item.level == "ERROR" for item in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
