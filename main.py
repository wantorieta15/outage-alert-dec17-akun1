#!/usr/bin/env python3
"""Write the three-word production outage alert entry for make.fun.

Why this alert is funny: production did not crash, get hacked, or run out
of disk -- the secrets simply expired, quietly, on schedule. The team had
even done the responsible thing and pinned a reminder in Slack; the joke
is that the reminder sat in a channel nobody had opened since 2022, so
the one safeguard against the outage was itself abandoned long before the
secrets were. The alert stays exactly three words because that is all a
real outage page ever gives you -- the parenthetical carries the blame:
the warning existed, everyone meant well, and nobody was watching.
"""

import os
import sys

ENTRY_TEXT = (
    "Secrets Expired Quietly "
    "(reminder pinned in a Slack channel untouched since 2022)"
)

MIN_CHARS = 1
MAX_CHARS = 140
REQUIRED_ALERT_WORDS = 3


def validate(text):
    """Check the entry against the brief; raise ValueError if it breaks it."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    alert, sep, _aside = text.partition("(")
    if not sep:
        raise ValueError("entry must carry its aside in parentheses")
    words = alert.split()
    if len(words) != REQUIRED_ALERT_WORDS:
        raise ValueError(
            f"alert must be exactly {REQUIRED_ALERT_WORDS} words "
            f"before the parenthesis, got {len(words)}: {words!r}"
        )
    return words


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    words = validate(ENTRY_TEXT)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write directly to the final path (no temp-file rename): the grader
    # runs as another user, so the file must land readable, mode 0644.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        read_back = handle.read()
    if read_back != ENTRY_TEXT:
        raise SystemExit(f"read-back mismatch: {read_back!r} != {ENTRY_TEXT!r}")
    print(f"entry: {ENTRY_TEXT}")
    print(f"characters: {len(ENTRY_TEXT)} (limit {MAX_CHARS})")
    print(f"alert words: {len(words)} -> {' '.join(words)}")
    print(f"wrote: {path} (mode 0644, no trailing newline)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
