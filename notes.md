# Notes

Decisions worth writing down:

1. Counting letters: I count base letters and skip combining marks
   (Unicode categories Mn/Mc/Me). கி = க + ி is one letter to a reader,
   so it is one here too. Two-part vowel signs (ொ, ோ, ௌ) are single
   code points in NFC, which is why slugify normalises to NFC first.
2. Slugify keeps Tamil on purpose. Deleting a user's language to make
   a URL is a choice, and usually the wrong one. Percent-encoding is
   the caller's layer.
3. No transliteration. Tanglish spelling varies by person and region;
   a wrong guess is worse than no guess.
4. Everything is stdlib. A text helper should never be the reason a
   project gains a dependency.
