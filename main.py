"""The One Reply That Ends Any Group-Chat Argument entry.

Writes the selected reply to
$MAKEFUN_OUTPUT_DIR/entry.txt. It was picked from drafted
candidates and revised once for a decisive, funny ruling.
"""

import os
from pathlib import Path

ENTRY = "Per my ruling as admin for life: pizza wins, and anyone replying 'I'm easy' loses voting rights forever."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the selected reply"
    assert 1 <= len(written) <= 280, "entry length outside the gate"
    print(f"wrote {target} ({len(written)} chars, verified)")


if __name__ == "__main__":
    main()
