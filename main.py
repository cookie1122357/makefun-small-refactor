"""make.fun entry: Small Refactor, 214 Files, One Line.

Writes one deadpan commit-message joke to /output/entry.txt.
"""

import os

ENTRY = "Small refactor: touched 214 files. Everything still works. I checked one of them, twice."

LIMIT = 140


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
