"""One brutally honest restart popup, written to /output/entry.txt.

Pure standard library, deterministic, no network access.
The line below is the whole entry: a restart notice arriving at the
worst possible moment, when forty tabs and one unsaved document matter.
"""

import os
import sys

# The entry: one plain-text line, at most 199 characters.
POPUP_LINE = (
    "Restart Required: your 40 unsaved tabs and the 2:47 a.m. draft of "
    "Final_Final_v7.docx are about to die so this update can change "
    "absolutely nothing you will notice. [Restart now] [Remind me never]"
)

DEFAULT_OUTPUT = "/output/entry.txt"
LIMIT = 199


def is_valid_entry(text):
    """Check the entry is one non-blank line of 1-199 characters."""
    stripped = text.strip()
    if not stripped:
        return False
    if len(text) != len(stripped):
        return False
    if len(text) < 1 or len(text) > LIMIT:
        return False
    for char in text:
        if char in ("\n", "\r"):
            return False
    return True


def save_line(text, destination):
    """Persist text as UTF-8, making the parent directory first."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as out:
        out.write(text)


def run():
    target = os.environ.get("ENTRY_OUTPUT_PATH") or DEFAULT_OUTPUT
    if not is_valid_entry(POPUP_LINE):
        sys.exit("invalid entry line: must be 1-199 chars, one line")
    save_line(POPUP_LINE, target)
    print("Wrote %d chars to %s" % (len(POPUP_LINE), target))


if __name__ == "__main__":
    run()
