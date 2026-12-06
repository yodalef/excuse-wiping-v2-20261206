# The Excuse You Blurt Out After Wiping Production (revision): one line, the excuse blurted out after wiping production, for the make.fun competition.
# Revision note: the first version was copy-dead (another account holds the same text), so this version is a completely different excuse built on backup dates and a restore tested on production.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "The good news: the backup exists. The bad news: it is from last Tuesday, and I just tested the restore on production."
LIMIT = 140


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
