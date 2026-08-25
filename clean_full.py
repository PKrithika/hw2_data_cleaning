"""
Step 3: Apply the same cleaning function (tested on the sample) to the
full dataset, and save the cleaned output.

Also drops lines that become empty after cleaning (these were lines that
were 100% junk symbols/tags with no real words in them).
"""

from clean_utils import clean_line

FILES = {
    "twitter": "data/dirty/corrupt_twitter_corpus.txt",
    "movie": "data/dirty/corrupt_movie_corpus.txt",
}

for name, in_path in FILES.items():
    out_path = f"data/clean/clean_{name}_corpus.txt"

    with open(in_path, encoding="utf-8") as f:
        lines = f.readlines()

    cleaned_lines = []
    dropped_empty = 0

    for line in lines:
        cleaned = clean_line(line)
        if cleaned:  # skip lines that are empty after cleaning
            cleaned_lines.append(cleaned)
        else:
            dropped_empty += 1

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(cleaned_lines) + "\n")

    print(f"--- {name} ---")
    print(f"Original lines: {len(lines)}")
    print(f"Dropped empty/junk-only lines: {dropped_empty}")
    print(f"Final cleaned lines: {len(cleaned_lines)}")
    print(f"Saved to {out_path}\n")
