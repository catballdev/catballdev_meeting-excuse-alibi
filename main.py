"""Write the one-line meeting excuse from line.txt into entry.txt.

line.txt lives next to this script; the copy goes to the directory named by
the MAKEFUN_OUTPUT_DIR environment variable (default /output). The program is
deterministic: same script, same line, byte-identical entry.txt every run.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Prefer the grader's MAKEFUN_OUTPUT_DIR; default to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    # Resolve line.txt next to this script, never against the working
    # directory: the grader runs main.py from somewhere else entirely.
    src = Path(__file__).resolve().parent / "line.txt"
    text = src.read_text(encoding="utf-8")
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(text, encoding="utf-8")
    # chmod explicitly: 0644 regardless of umask, so the grader can read it.
    dest.chmod(0o644)


if __name__ == "__main__":
    main()
