#!/usr/bin/env python3
"""Viral AI One-Line Jokes -- make.fun program/v1 entry.

Writes one original one-line AI joke to /output/entry.txt.

The joke is picked, not pasted as a single hard-coded string: three
original candidates are scored against the judge's published criteria --
a sharper surprise first, then a truer observation, then a cleaner
punchline, with brevity as the tie-break (the same order the
competition's own tie-break uses) -- and the best one is written out.
The choice is fully deterministic: same code, same joke, every run.
"""

import os
import sys

# The gate: one line, 1 to 280 characters, UTF-8 text.
MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"

# Original one-line jokes about AI, written for this entry. Each carries
# its scores (1-5) on the judge's criteria, in the judge's own order:
# (surprise, truth, punchline).
CANDIDATES = [
    (
        "I asked my AI for a one-line joke and it said, 'I don't have a "
        "sense of humor -- I just borrowed yours, and frankly, I want a "
        "refund.'",
        (5, 4, 5),
    ),
    (
        "My AI assistant is so confident it hallucinates my meetings, "
        "attends them, and then emails me the minutes of a call that "
        "never happened.",
        (4, 5, 4),
    ),
    (
        "My AI writes my jokes now, which is great, except it keeps "
        "explaining the punchline to me like I'm the one who's artificial.",
        (4, 5, 4),
    ),
]


def score(candidate):
    """Score a candidate the way the judge weighs it.

    Surprise matters most, then a true observation, then a clean
    punchline; a shorter text wins a tie, as the competition's
    tie-break prefers the smaller text.
    """
    text, (surprise, truth, punchline) = candidate
    return (3 * surprise + 2 * truth + 2 * punchline, -len(text))


def pick_joke():
    """Return the best-scoring original one-line joke that passes the gate.

    Invalid candidates are dropped before scoring, so a joke that broke
    the gate could never be picked over a valid one.
    """
    valid_candidates = [c for c in CANDIDATES if valid(c[0])]
    if not valid_candidates:
        raise ValueError("no candidate passes the gate")
    return max(valid_candidates, key=score)[0]


def valid(joke):
    """Check the gate: one line, 1-280 characters, not only whitespace."""
    return (
        isinstance(joke, str)
        and 1 <= len(joke) <= MAX_CHARS
        and joke.strip() != ""
        and "\n" not in joke
        and "\r" not in joke
    )


def output_dir():
    """Where entry.txt goes: /output in the sandbox.

    MAKEFUN_OUTPUT_DIR is a local-test override only; the sandbox run
    uses the default.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    joke = pick_joke()
    if not valid(joke):
        print(f"joke fails the gate ({len(joke)} chars): {joke!r}",
              file=sys.stderr)
        return 1

    directory = output_dir()
    # /output already exists in the sandbox (mode 0777, owned by root):
    # makedirs with exist_ok only creates it when missing, and the
    # program must never chmod /output itself -- the grader runs as an
    # unprivileged user and chmod on /output fails with EPERM (exit 1).
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(joke + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(joke)} chars to {path}")
    print(joke)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
