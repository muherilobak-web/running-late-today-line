"""Write today's one-line excuse for running late to entry.txt."""

import os
from pathlib import Path

EXCUSE = "I rehearsed 'sorry I'm late' this morning until my reflection left without me."


def main() -> None:
    # Robustness revision: write atomically so a reader never sees a
    # partially written entry, and ignore a blank/whitespace env value.
    import tempfile

    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    output_dir = Path(configured).expanduser() if configured else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            tmp_file.write(EXCUSE)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, entry_path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
