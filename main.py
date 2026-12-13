"""AI Coworker One-Liner Sprint — make.fun entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt. Angle: the coworker's perfect memory, with the
twist that it also remembers meetings that never happened
(hallucination as a workplace trait). 88 characters, well inside
the 1-120 character gate.
"""

import os

ENTRY = (
    # One line: setup (never forgets) + punchline (imaginary meetings).
    "My AI coworker never forgets a meeting \u2014 it even remembers "
    "the ones that never happened."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
