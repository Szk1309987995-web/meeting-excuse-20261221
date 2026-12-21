"""Writes the funniest excuse for missing a meeting to /output/entry.txt."""
import os
import sys

LINE = "I missed the meeting because the invite went straight to spam, and my spam folder has better judgment than me."

def validate(line):
    """Check the entry against the judge's gate: one English sentence of
    at most 20 words, and 1-150 characters in total."""
    if not line or not line.strip():
        sys.exit("error: entry is empty")
    if not 1 <= len(line) <= 150:
        sys.exit(f"error: entry is {len(line)} characters, must be 1-150")
    words = line.split()
    if len(words) > 20:
        sys.exit(f"error: entry is {len(words)} words, must be at most 20")
    if line.count(".") != 1 or not line.rstrip().endswith("."):
        sys.exit("error: entry must be a single sentence ending in a full stop")

def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
