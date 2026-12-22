"""Entry for the make.fun one-line excuse bounty.

The wardrobe has spoken: the jeans complained, the shirt agreed, and
only the pajamas reported for duty — so they got the job for the day.

Writes that excuse, exactly as one line plus a trailing newline, to
``entry.txt`` in the output directory (``/output`` by default, or
``$MAKEFUN_OUTPUT_DIR`` when set for local testing). Standard library
only, so it runs as ``python3 -P -s main.py`` anywhere.
"""

import os
from pathlib import Path

LINE = (
    "I wore pajamas all day because my jeans filed a formal complaint, "
    "my shirt seconded it, and the pajamas were the only ones who "
    "showed up to work."
)


def main() -> None:
    # Treat an empty/whitespace override the same as unset, and pin the
    # newline so the file is byte-identical on every platform.
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(override) if override else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        LINE + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
