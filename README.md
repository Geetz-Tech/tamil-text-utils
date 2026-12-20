# tamil-text-utils

**Small, honest helpers for Tamil text in Python — no dependencies.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Tamil uses combining vowel signs, so everyday string code misbehaves:
`len("கி")` is 2, most slugify functions delete Tamil completely, and
"is this text Tamil?" has no one-liner. I kept rewriting the same
helpers across projects, so they live here now.

## Install

```bash
pip install tamil-text-utils
```

Or copy `tamil_text_utils.py` into your project — single file, stdlib
only.

## Usage

```python
from tamil_text_utils import (
    contains_tamil, count_tamil_letters, extract_tamil_words,
    to_tamil_digits, slugify_tamil, tamil_word_frequency,
)

text = "வணக்கம்! இது தமிழ் உரை. தமிழ் அழகான மொழி."

contains_tamil(text)          # True
count_tamil_letters("வணக்கம்")  # 5  (combining marks counted with their letter)
extract_tamil_words(text)     # ['வணக்கம்', 'இது', 'தமிழ்', 'உரை', 'தமிழ்', 'அழகான', 'மொழி']
to_tamil_digits("2026")       # '௨௦௨௬'
slugify_tamil("வணக்கம் உலகம்! 2026")  # 'வணக்கம்-உலகம்-2026'
tamil_word_frequency(text)    # [('தமிழ்', 2), ('வணக்கம்', 1), ...]
```

## API

| Function | What it does |
|---|---|
| `contains_tamil(text)` | True if any Tamil character is present |
| `is_tamil_char(char)` | True for a single Tamil-block character |
| `count_tamil_letters(text)` | Letter count, vowel signs/pullis counted with their base letter |
| `extract_tamil_words(text)` | Tamil words from mixed text, in order |
| `to_tamil_digits(text)` | `2026` → `௨௦௨௬` |
| `to_english_digits(text)` | `௨௦௨௬` → `2026` |
| `slugify_tamil(text)` | URL slug that keeps Tamil instead of stripping it |
| `tamil_word_frequency(text)` | `[(word, count), ...]`, most common first |

## Honest limits

- Letter counting is a simple grapheme approximation (base letter +
  combining marks = one). Fine for counters and validation; it is not
  a full Unicode grapheme-cluster segmenter.
- `slugify_tamil` keeps Tamil characters. Percent-encode the slug if
  your URL stack needs ASCII; it does not transliterate to Latin
  ("Tanglish") because transliteration choices are personal and often
  wrong.
- Word extraction splits on anything outside the Tamil block, so
  hyphenated or mixed-script words come back as their Tamil parts.

## Tests

```bash
python3 -m unittest -v
python3 examples/demo.py
```

8 tests covering detection, combining-mark counting, mixed-text
extraction, digit round-trip, slugify, frequency and empty input.

## Roadmap

- [ ] Tamil number-to-words (௧௨௩ → நூற்று இருபத்து மூன்று)
- [ ] Optional Tanglish transliteration, clearly marked approximate

## About

I build ERP and AI workflow systems for businesses in India and the
GCC, and a lot of my users read Tamil first. These are the text
helpers that work needed.

**Geetha K S** · Founder @ Kripra's Digital AI Pvt. Ltd. · CTO @ Krishvi International
[GitHub](https://github.com/Geetz-Tech) · [kriprasdigitalai.com](https://kriprasdigitalai.com)

## License

MIT — see [LICENSE](LICENSE).
