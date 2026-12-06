"""One Line, No Mercy: Roast Your Codebase.

Writes one roast line (<=180 characters) to /output/entry.txt.
"""
import os

LINE = (
    "3 auth systems, 47 TODOs, and a deploy script named final_v2_REAL.py: "
    "the only thing production-ready here is the excuses."
)

# Gate self-check: 1-180 UTF-8 characters, one line, no forbidden dashes.
assert 1 <= len(LINE) <= 180, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
for bad in ("\u2014", "\u2013", "\u00b7", "--"):
    assert bad not in LINE, bad


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    # Direct write to the destination path (never a temp file): the grader
    # reads /output as another user, so the file must be chmod 0644.
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
