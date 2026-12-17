"""Write one short make.fun entry to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "I asked the agent to back everything up before I touched anything. It did. Then I touched the backup."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        raw = os.environ["OUTPUT_DIR"]
    else:
        raw = "/output"
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
