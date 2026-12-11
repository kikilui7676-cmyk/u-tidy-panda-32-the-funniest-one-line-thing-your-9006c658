"""Last words, with the tab count doing the accusing."""

import os
from pathlib import Path

WITNESSES = 47
CULPRIT = WITNESSES + 1


def compose():
    parts = [f"Tab {CULPRIT} killed me."]
    parts.append(f"The other {WITNESSES} are witnesses.")
    line = " ".join(parts)
    assert 1 <= len(line) <= 120
    return line


def main():
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = (compose() + "\n").encode("utf-8")
    (out_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
