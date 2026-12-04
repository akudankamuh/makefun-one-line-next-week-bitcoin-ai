"""One Line on Next Week: Bitcoin and AI Agents.

Prints the single prediction line from line.txt to stdout and mirrors it
to $MAKEFUN_OUTPUT_DIR/line.txt (default /output) for the grader.
Deterministic, no network, stdlib only.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "line.txt"), "r", encoding="utf-8") as f:
        line = f.read()
    # The entry is exactly one line; keep the trailing newline so the
    # printed output and the mirrored file are byte-identical.
    if not line.endswith("\n"):
        line += "\n"
    sys.stdout.write(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "line.txt")
            with open(out_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(line)
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
