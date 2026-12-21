"""Writes the funniest excuse for missing a meeting to /output/entry.txt."""
import os

LINE = "I missed the meeting because the invite went straight to spam, and my spam folder has better judgment than me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
