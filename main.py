"""One line: the Moon's review of Earth.

Writes the review to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR when set, /output otherwise).
"""

import os

# The review in its three beats: the stay, the complaint, the verdict.
STAY = "Four billion years watching: lovely oceans, impressive lights"
COMPLAINT = "the tenants keep redecorating with smoke"
VERDICT = "Three stars"

ENTRY = f"{STAY}, but {COMPLAINT}. {VERDICT}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
