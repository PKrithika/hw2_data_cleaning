"""
Step 1: Understand the dataset before touching it.
- Count lines
- Print a few sample lines
- Save 10 random lines from each file into a smaller sample file,
  so we can experiment on a small piece before cleaning the whole thing.
"""

import random

FILES = {
    "twitter": "data/dirty/corrupt_twitter_corpus.txt",
    "movie": "data/dirty/corrupt_movie_corpus.txt",
}

random.seed(42)  # so the "random" sample is the same every time we run this

for name, path in FILES.items():
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()

    print(f"--- {name} ---")
    print(f"Total lines: {len(lines)}")
    print("First 3 lines:")
    for line in lines[:3]:
        print("  ", line.strip())
    print()

    # Save 10 random lines to a small sample file to experiment on
    sample_lines = random.sample(lines, 10)
    sample_path = f"data/sample/{name}_sample.txt"
    with open(sample_path, "w", encoding="utf-8") as f:
        f.writelines(sample_lines)
    print(f"Saved 10 random lines to {sample_path}\n")
