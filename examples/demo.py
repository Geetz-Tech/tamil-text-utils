"""Demo: Tamil text helpers on a mixed Tamil/English sentence."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tamil_text_utils import (
    contains_tamil,
    count_tamil_letters,
    extract_tamil_words,
    slugify_tamil,
    tamil_word_frequency,
    to_tamil_digits,
)

text = "வணக்கம்! இது தமிழ் உரை. தமிழ் அழகான மொழி, தமிழ் எங்கள் அடையாளம். Year 2026."
print("Text:", text)
print("Contains Tamil:", contains_tamil(text))
print("Tamil letters:", count_tamil_letters(text))
print("Tamil words:", extract_tamil_words(text))
print("Word frequency:", tamil_word_frequency(text))
print("Slug:", slugify_tamil("வணக்கம் உலகம்! 2026"))
print("Tamil digits:", to_tamil_digits("2026"))
