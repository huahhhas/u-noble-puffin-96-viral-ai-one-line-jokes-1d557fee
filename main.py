import os
import sys

JOKE = "My AI therapist told me to talk to someone, so I opened a second tab."

def main():
    # Self-check gate: one non-blank single line, 1-280 chars.
    if not JOKE.strip():
        print("error: joke is blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in JOKE or "\r" in JOKE:
        print("error: joke must be a single line", file=sys.stderr)
        sys.exit(1)
    if len(JOKE) > 280:
        print("error: joke exceeds 280 characters", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
