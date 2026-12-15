"""Write today's one-line excuse for running late to entry.txt."""

import os
from pathlib import Path

EXCUSE = "I rehearsed 'sorry I'm late' this morning until my reflection left without me."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
