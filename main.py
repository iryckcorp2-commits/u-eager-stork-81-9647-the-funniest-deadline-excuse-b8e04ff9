"""u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9: write the funniest
deadline excuse to /output/entry.txt.

Pure Python 3.13, standard library only, no network. Deterministic: the
same line is written on every run. The entry is one line of text, at most
120 characters, giving the funniest excuse a human gives for missing a
deadline. The line is 109 characters.
"""
import os

EXCUSE = (
    "My toddler renamed all my files 'poop', so I spent the morning "
    "in hostage negotiations with a three-year-old."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    print("wrote %s (%d characters)" % (path, len(EXCUSE)))


if __name__ == "__main__":
    main()
