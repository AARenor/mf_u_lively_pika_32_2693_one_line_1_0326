"""Write one sick-day excuse line to the bounty output file."""

import os
import sys
from pathlib import Path

TEXT = "I’m sick today. My kid put glue in my coffee and says it was an accident, but he used the good glue."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
