"""
Step 2: Try the cleaning function on the small 10-line sample files first,
before running it on the full dataset. This makes it easy to check the
output actually looks right.
"""

from clean_utils import clean_line

FILES = ["twitter", "movie"]

for name in FILES:
    in_path = f"data/sample/{name}_sample.txt"
    out_path = f"data/sample/{name}_sample_cleaned.txt"

    with open(in_path, encoding="utf-8") as f:
        lines = f.readlines()

    cleaned = [clean_line(line) for line in lines]

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(cleaned) + "\n")

    print(f"--- {name} sample: before vs after ---")
    for before, after in zip(lines, cleaned):
        print("BEFORE:", before.strip())
        print("AFTER :", after)
        print()
