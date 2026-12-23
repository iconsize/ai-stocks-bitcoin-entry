"""A one-line, one-year market call.

Picking a side is the whole assignment, so the reasoning has to fit
inside a single sentence and still land the joke.
"""

import os
from pathlib import Path

TEXT = (
    "Bitcoin, because in one year AI stocks will still be explaining "
    "why the future needs one more quarter."
)


def main() -> None:
    # An empty OUTPUT_DIR should fall back, not write to the cwd.
    out_dir = Path(os.getenv("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Trailing newline keeps POSIX tools happy with the file.
    (out_dir / "entry.txt").write_text(f"{TEXT}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
