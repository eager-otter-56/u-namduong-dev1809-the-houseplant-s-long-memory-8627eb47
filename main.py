#!/usr/bin/env python3
"""The Houseplant's Long Memory — one-line note entry.

Writes the selected line to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output, then the current directory).
Standard library only. The line won a 12-candidate tournament
(Groq Borda cross-rank, independent final in both orders).
"""

import os
from pathlib import Path

ENTRY = (
    "I still cherish that Tuesday in May when your mug overflowed into my pot; "
    "do not fret for me, my remaining leaf is merely learning the papery snap "
    "of autumn dust."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path.cwd()
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    # Re-read and verify exactly what the gate will see.
    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY + "\n"
    assert 1 <= len(written.strip()) <= 200


if __name__ == "__main__":
    main()
