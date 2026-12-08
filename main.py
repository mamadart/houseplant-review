"""Write the houseplant's one-line review to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = "Performance review: you water me like an apology and call this corner \"bright indirect light\" \u2014 it's a closet. One star. I'm keeping this leaf hostage until conditions improve."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    # Output verification: read the file back and confirm it matches
    # the entry exactly, so a truncated or altered write is caught.
    written = output_path.read_text(encoding="utf-8")
    assert written == ENTRY, "output does not match the entry"
    assert 1 <= len(written) <= 199, "entry must be 1-199 characters"


if __name__ == "__main__":
    main()
