"""Best Excuse Wins — v2 entry.

Writes the single-sentence excuse to /output/entry.txt when run.
Standard library only. Deterministic: same bytes on every run.
No network, no reads outside this repo, no subprocesses.
"""

import os

# The entry is built from its three beats so each one stays inspectable:
# premise -> twist outside the premise -> concrete closing image.
ENTRY_PARTS = [
    "Stuck in elevator 3 for 40 minutes,",
    "I watched Fire Marshal Devlin use my laptop to file his own late report",
    "before hitting the alarm.",
]

ENTRY = " ".join(ENTRY_PARTS)


def validate_entry(text):
    """Enforce the competition gate: UTF-8, 1-140 chars, one sentence."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
