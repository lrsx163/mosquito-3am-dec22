"""Bold of Us Both.

Writes one funny line, spoken by the mosquito that found its target
at 3 a.m., to /output/entry.txt. The line names the time, the place
in the room, and where on the body it bit.
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters.
# Verified 2026-12-22 by a local temp-dir run: 87 chars / 87 bytes,
# one line, no trailing newline. The assert below re-checks the gate
# at runtime so any future wording edit cannot silently break it.
ENTRY = (
    "3:03 a.m., through the net gap by the window latch, "
    "I bit your eyelid. Bold of us both."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 100, f"entry length {len(ENTRY)} outside gate"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
