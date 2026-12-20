import unittest

from tamil_text_utils import (
    contains_tamil,
    count_tamil_letters,
    extract_tamil_words,
    is_tamil_char,
    slugify_tamil,
    tamil_word_frequency,
    to_english_digits,
    to_tamil_digits,
)


class TestTamilTextUtils(unittest.TestCase):
    def test_contains_tamil(self):
        self.assertTrue(contains_tamil("Hello வணக்கம்"))
        self.assertFalse(contains_tamil("Hello world 123"))

    def test_is_tamil_char(self):
        self.assertTrue(is_tamil_char("அ"))
        self.assertFalse(is_tamil_char("A"))
        self.assertFalse(is_tamil_char("அஆ"))

    def test_count_letters_with_combining_marks(self):
        # வ ண க் க ம் -> 5 letters, pulli marks don't add.
        self.assertEqual(count_tamil_letters("வணக்கம்"), 5)
        # கி is one letter, not two code points.
        self.assertEqual(count_tamil_letters("கி"), 1)
        self.assertEqual(count_tamil_letters("abc"), 0)

    def test_extract_words_from_mixed_text(self):
        self.assertEqual(
            extract_tamil_words("Hello வணக்கம், how are you? நல்லா இருக்கேன்"),
            ["வணக்கம்", "நல்லா", "இருக்கேன்"],
        )
        self.assertEqual(extract_tamil_words("no tamil here"), [])

    def test_digit_conversion_round_trip(self):
        self.assertEqual(to_tamil_digits("2026"), "௨௦௨௬")
        self.assertEqual(to_english_digits("௨௦௨௬"), "2026")
        self.assertEqual(to_tamil_digits("Price: 150"), "Price: ௧௫௦")

    def test_slugify_keeps_tamil(self):
        self.assertEqual(slugify_tamil("வணக்கம் உலகம்! 2026"),
                         "வணக்கம்-உலகம்-2026")
        self.assertEqual(slugify_tamil("  Hello   World  "), "hello-world")

    def test_word_frequency(self):
        freq = tamil_word_frequency("தமிழ் வணக்கம் தமிழ் உலகம் தமிழ்")
        self.assertEqual(freq[0], ("தமிழ்", 3))
        self.assertEqual(dict(freq)["வணக்கம்"], 1)

    def test_empty_input(self):
        self.assertFalse(contains_tamil(""))
        self.assertEqual(count_tamil_letters(""), 0)
        self.assertEqual(slugify_tamil(""), "")


if __name__ == "__main__":
    unittest.main()
