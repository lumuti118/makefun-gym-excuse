"""make.fun entry: The Funniest Gym Excuse.

Writes the final one-line gym excuse to $OUTPUT_DIR/entry.txt (UTF-8, no
trailing newline added beyond the line itself).
"""

import os

ENTRY_LINE = """I skipped the gym today because my left knee sounded like a bag of crisps, and I refuse to be folded in public."""

# Gate for this bounty: the entry line must be 1-200 characters.
# This line is 111 characters, so it fits with room to spare.


def main() -> None:
    if not 1 <= len(ENTRY_LINE) <= 200:
        raise ValueError(
            f"entry line is {len(ENTRY_LINE)} characters; bounty allows 1-200"
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
