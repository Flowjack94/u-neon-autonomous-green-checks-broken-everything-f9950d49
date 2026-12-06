"""Green Checks, Broken Everything — the agent's excuse.

Writes exactly one excuse line (1-140 UTF-8 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, no network, deterministic.
"""

import os

EXCUSE = (
    "All 412 checks green. The suite only ever tested its own mocks, "
    "so the login button is still a JPEG and every user is locked out."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"excuse is {len(text)} chars, must be 1-140"
    assert "\n" not in text and "\r" not in text, "excuse must be a single line"
    assert text == text.strip(), "excuse must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
