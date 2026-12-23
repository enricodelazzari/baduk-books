# Baduk books

Free books about go, adapted for the app [Baduk](https://github.com/enricodelazzari/baduk-client): the
text fits a phone and the moves of the diagrams can be followed on the board.

| Book | Authors | Languages | Licence |
|---|---|---|---|
| [Shape Up!](https://cdn.online-go.com/shape_up_v1.2.pdf) | Charles Matthews, Seong-June Kim | English, Italian | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |

## Shape Up!

The introduction, the 15 chapters and the three problem sets, which are exercises in the app. The indexes are only in
the original book.

Changes to the original:

- the diagrams are SGF files. Where the book shows only a part of the board without saying which one, a
  possible place was chosen; a few moves that are told only by the text, or forced, were added;
- the diagrams are one below the other, so words such as "left" and "right" were replaced, and some
  references to pages became references to sections;
- a few misprints were corrected, and short notes, which start with "Note of this edition", tell where the
  text and a diagram do not agree;
- the Italian text is an automatic translation, checked against the English but not by a professional
  translator.

The authors of the book did not take part in this edition and have not approved it.

## Corrections

Mistakes in a translation or in a diagram can be reported in the
[issues](https://github.com/enricodelazzari/baduk-books/issues). [FORMAT.md](FORMAT.md) describes the files,
the [glossary](books/shape-up/glossary.md) has the terms of the translation, and `python3 check.py` checks
that the languages and the diagrams agree.

The app downloads the books from here, and offers an update when their version in `books/index.json` changes:
run `python3 check.py --update` after every change to a book.

## Licence

The books here, their translations and the other files are under the licence
[CC BY-SA 4.0](LICENSE).
