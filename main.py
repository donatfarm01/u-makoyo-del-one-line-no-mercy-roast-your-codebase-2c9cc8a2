"""One-line roast of a messy codebase.

Writes a single original roast line to /output/entry.txt.
The line names a specific, recognizable mess: one god function doing
billing, auth and email, guarded only by a comment from "Dave".
Stdlib only. No network, no environment reads, no git reads.
Deterministic: the same bytes on every run.
"""

import os

ROAST = "Somewhere in this repo a function called doStuff handles billing, auth, and email, and the only comment is 'do not touch \u2014 Dave'."

OUTPUT_PATH = "/output/entry.txt"

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180


def check_gate(text):
    """Enforce the competition gate: UTF-8, 1-180 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d chars, got %d"
            % (GATE_MIN_CHARS, GATE_MAX_CHARS, len(text))
        )
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    line = check_gate(ROAST)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Self-check: read the file back and confirm it holds exactly the
    # gated line, so a silent write failure can never pass unnoticed.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        raise ValueError("entry.txt on disk differs from the gated line")
    print("Wrote %d chars to %s" % (len(line), OUTPUT_PATH))
    print("Verified: entry.txt matches the gated line")


if __name__ == "__main__":
    main()
