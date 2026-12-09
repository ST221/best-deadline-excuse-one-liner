"""Best Excuse Wins: writes one deadline excuse to /output/entry.txt.

Deterministic: no randomness, no clock, no network.
Set MAKEFUN_OUTPUT_DIR to write somewhere else for local testing.
"""
import os

LINE = (
    "I missed the deadline because my out-of-office was on, "
    "and I didn't want to make it a liar."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Same gate as the sealed scorer: 1-140 characters, not only white space.
    if not (1 <= len(LINE) <= 140 and LINE.strip()):
        raise SystemExit("entry fails the 1-140 character gate")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
