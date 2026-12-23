# AI Stocks or Bitcoin: One Line, One Year Out
# Writes the entry text (102 characters) to /output/entry.txt.
# OUTPUT_DIR overrides the output directory for local testing only.
import os

TEXT = 'Bitcoin, because in one year AI stocks will still be explaining why the future needs one more quarter.'

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
