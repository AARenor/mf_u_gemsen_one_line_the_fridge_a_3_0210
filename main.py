"""Write one short make.fun entry line to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = (
    "The dog follows me to the fridge at midnight, sits, and stares at the "
    "door until I understand I've trained a witness."
)


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    if "OUTPUT_DIR" in os.environ:
        return Path(os.environ["OUTPUT_DIR"])
    return Path("/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
