# HW2 – Data Cleaning

## Datasets
- `data/dirty/corrupt_twitter_corpus.txt` — 16,556 lines of tweets
- `data/dirty/corrupt_movie_corpus.txt` — 304,713 lines of movie dialogue

## Issues found while examining the data
1. **Fake HTML-style tags** wrapping random words, e.g. `<i>`, `<b>`, `</span>`,
   and even nonsense ones like `<great>`, `<breathing>`, `<Man>`.
2. **Random junk symbols** injected in the middle of sentences: `%`, `$`, `@`, `^^`.
3. **Emojis** mixed into real text (mainly in the Twitter file).
4. **Extra/inconsistent spacing** left behind once the junk above is removed.
5. Some lines were **100% junk** (just tags/symbols, no real words) — these
   became empty after cleaning and were dropped entirely.

## Cleaning techniques applied (in order)
1. **Regex** (`re` module) to strip anything wrapped in angle brackets: `</?[^>]+>`
2. **Regex** to remove the junk symbol characters: `[%$@^]+`
3. **`clean-text` library** (`clean(text, no_emoji=True)`) to strip emojis
4. **Regex** to collapse repeated whitespace into a single space: `\s+`
5. Dropped any line that became empty after the above steps

## Results
| File | Original lines | Dropped (junk-only) | Final cleaned lines |
|---|---|---|---|
| Twitter | 16,556 | 6,042 | 10,514 |
| Movie | 304,713 | 0 | 304,713 |

## How to run
```bash
uv add clean-text
uv run explore.py       # inspect the data, generate 10-line samples
uv run clean_sample.py  # test cleaning logic on the small samples
uv run clean_full.py    # apply cleaning to the full datasets
```

## Folder structure
```
hw2_data_cleaning/
├── data/
│   ├── dirty/     # original corrupted input files
│   ├── sample/    # 10-line samples used for testing (+ cleaned versions)
│   └── clean/     # final cleaned output files
├── explore.py
├── clean_utils.py
├── clean_sample.py
├── clean_full.py
└── README.md
```
