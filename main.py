"""Write the funniest deadline excuse to entry.txt.

The program takes the destination folder from MAKEFUN_OUTPUT_DIR
(falling back to /output), makes sure it exists, and drops the
one-line excuse in as entry.txt.
"""

import os

EXCUSE = "My toddler renamed all my files 'poop', so I spent the morning in hostage negotiations with a three-year-old."
MAX_CHARS = 120


def main():
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise ValueError(f"EXCUSE must be 1 to {MAX_CHARS} characters, got {len(EXCUSE)}")
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest_dir, exist_ok=True)
    dest_path = os.path.join(dest_dir, "entry.txt")
    with open(dest_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    assert os.path.isfile(dest_path)
    print(f"Wrote the excuse to {dest_path}")


if __name__ == "__main__":
    main()
