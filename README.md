# Text Data Cleaning

Cleans two corrupted text datasets (Twitter and movie dialogue corpora) by removing
fake HTML tags, junk symbols, emojis, and extra whitespace.

## The problem

Both raw datasets had the same corruption pattern:
- Fake HTML-style tags wrapping random words: `<i>`, `<b>`, `</span>`, and nonsense
  ones like `<great>`, `<breathing>`
- Random junk symbols injected mid-sentence: `%`, `$`, `@`, `^^`
- Emojis mixed into real content (Twitter file only)
- Extra/inconsistent spacing left behind once the junk above is removed

## Approach

1. **Explore** the raw data — count lines, print samples, pull a 10-line random
   sample to test on
2. **Clean the sample first** — verify the approach works before touching the
   full dataset
3. **Clean the full dataset** — apply the same logic at scale, dropping any
   lines that were 100% junk with no real content left

## Cleaning techniques

| Issue | Technique |
|---|---|
| Fake tags (`<i>`, `<great>`, etc.) | Regex: `</?[^>]+>` |
| Junk symbols (`%`, `$`, `@`, `^`) | Regex: `[%$@^]+` |
| Emojis | `clean-text` library, `no_emoji=True` |
| Extra whitespace | Regex: `\s+` → single space |

## Folder structure
hw2_data_cleaning/
├── data/
│ ├── dirty/ # original corrupted files
│ ├── sample/ # 10-line test samples
│ └── clean/ # final cleaned output
├── explore.py # inspect raw data, generate samples
├── clean_utils.py # shared cleaning function
├── clean_sample.py # test cleaning on the small sample
├── clean_full.py # apply cleaning to the full dataset
└── README.md


## How to run

```bash
uv add clean-text
uv run explore.py
uv run clean_sample.py
uv run clean_full.py
```

## Results

| File | Original lines | Dropped (junk-only) | Final cleaned lines |
|---|---|---|---|
| Twitter corpus | 16,556 | 6,042 | 10,514 |
| Movie corpus | 304,713 | 0 | 304,713 |

**Example — before and after:**
BEFORE: I went % to @ jack like $ half an hr ago lol
AFTER : i went to jack like half an hr ago lol
