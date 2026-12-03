"""The Alarm Clock's Funniest Excuse — the alarm clock defends itself.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic: the same line every run.
The entry itself is a single fixed string, so the output never varies
between runs and always stays within the 100-character limit.
"""

import os

ENTRY = "I rang at 7. You snoozed me nine times and blamed the messenger. I quit \u2014 hire a rooster."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
