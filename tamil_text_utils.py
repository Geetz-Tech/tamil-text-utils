"""
tamil_text_utils - small helpers for working with Tamil text in Python.

Tamil is written in its own Unicode block (U+0B80-U+0BFF) and uses
combining vowel signs, so naive len()/split() logic gives surprising
answers. These helpers cover the things I kept rewriting: detecting
Tamil, counting letters, pulling words out, converting digits,
making URL slugs that keep the Tamil, and word frequency.

No external dependencies.

Honest limits:
- "Letter" counting counts base letters plus their combining marks as
  one letter (a simple grapheme approximation). It is good enough for
  UI counters and validation, not a full Unicode grapheme segmenter.
- Slugify keeps Tamil as-is (percent-encode it for URLs if needed);
  it does not transliterate to Latin.
"""

import re
import unicodedata
from collections import Counter

__version__ = "0.1.0"
__all__ = [
    "contains_tamil",
    "is_tamil_char",
    "count_tamil_letters",
    "extract_tamil_words",
    "to_tamil_digits",
    "to_english_digits",
    "slugify_tamil",
    "tamil_word_frequency",
]

TAMIL_START = "\u0b80"
TAMIL_END = "\u0bff"

# Tamil digits ௦-௯ are U+0BE6-U+0BEF.
_EN_TO_TA_DIGITS = str.maketrans("0123456789", "௦௧௨௩௪௫௬௭௮௯")
_TA_TO_EN_DIGITS = str.maketrans("௦௧௨௩௪௫௬௭௮௯", "0123456789")

# A Tamil "word": one or more Tamil-block characters. The zero-width
# joiner/non-joiner are allowed inside so joined forms stay together.
_TAMIL_WORD_RE = re.compile(r"[\u0b80-\u0bff\u200c\u200d]+")


def is_tamil_char(char):
    """True if a single character is in the Tamil Unicode block."""
    return len(char) == 1 and TAMIL_START <= char <= TAMIL_END


def contains_tamil(text):
    """True if the text contains at least one Tamil character."""
    return any(is_tamil_char(c) for c in text)


def count_tamil_letters(text):
    """
    Count Tamil letters, treating a base letter plus its combining
    vowel signs (e.g. க + ி = கி) as one letter.

    >>> count_tamil_letters("வணக்கம்")
    5
    """
    count = 0
    for char in text:
        if not is_tamil_char(char):
            continue
        # Combining marks (vowel signs, pulli) belong to the previous
        # letter, so they don't add to the count.
        if unicodedata.category(char) in ("Mn", "Mc", "Me"):
            continue
        count += 1
    return count


def extract_tamil_words(text):
    """
    Return the Tamil words in mixed text, in order.

    >>> extract_tamil_words("Hello வணக்கம், how are you? நல்லா இருக்கேன்")
    ['வணக்கம்', 'நல்லா', 'இருக்கேன்']
    """
    return _TAMIL_WORD_RE.findall(text)


def to_tamil_digits(text):
    """Convert ASCII digits 0-9 to Tamil digits ௦-௯."""
    return str(text).translate(_EN_TO_TA_DIGITS)


def to_english_digits(text):
    """Convert Tamil digits ௦-௯ back to ASCII digits 0-9."""
    return str(text).translate(_TA_TO_EN_DIGITS)


def slugify_tamil(text):
    """
    Make a URL-style slug that keeps Tamil letters instead of
    stripping them (which is what most slugify functions do).

    >>> slugify_tamil("வணக்கம் உலகம்! 2026")
    'வணக்கம்-உலகம்-2026'
    """
    text = unicodedata.normalize("NFC", str(text)).strip().lower()
    # Keep letters/digits (any script, including Tamil combining marks
    # which are part of the word), turn everything else into hyphens.
    slug_chars = []
    for char in text:
        if char.isalnum() or unicodedata.category(char) in ("Mn", "Mc", "Me"):
            slug_chars.append(char)
        else:
            slug_chars.append("-")
    slug = re.sub(r"-+", "-", "".join(slug_chars))
    return slug.strip("-")


def tamil_word_frequency(text):
    """
    Word frequency for the Tamil words in a text, most common first.

    Returns a list of (word, count) tuples.
    """
    return Counter(extract_tamil_words(text)).most_common()
