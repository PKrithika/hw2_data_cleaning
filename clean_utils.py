"""
Shared cleaning logic used on both the sample and the full files.

Issues found while examining the data (see explore.py output):
1. Fake HTML-style tags wrapping random words, e.g. <i>, <b>, </span>, <great>, <breathing>
2. Random junk symbols injected mid-sentence: %, $, @, ^^
3. Emojis mixed into real text (mostly in the Twitter file)
4. Leftover double/extra spaces once the junk above is removed
"""

import re
from cleantext import clean


def clean_line(line: str) -> str:
    # 1. Remove anything wrapped in angle brackets, e.g. <i>, </span>, <great>
    line = re.sub(r"</?[^>]+>", "", line)

    # 2. Remove the junk symbols (allow repeats like ^^ or $$)
    line = re.sub(r"[%$@^]+", "", line)

    # 3. Remove emojis using the clean-text library
    line = clean(line, no_emoji=True)

    # 4. Collapse multiple/extra spaces down to a single space, and trim ends
    line = re.sub(r"\s+", " ", line).strip()

    return line
