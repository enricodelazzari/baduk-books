# Baduk books

Free books about go, adapted for the app [Kozaru](https://kozaru.enricodelazzari.com): the
text fits a phone and the moves of the diagrams can be followed on the board.

| Book | Authors | Languages | Licence |
|---|---|---|---|
| [Go](https://de.wikibooks.org/wiki/Go) | [The authors of Wikibooks](https://de.wikibooks.org/wiki/Go/_Autorenliste) | German, English, Italian, French, Spanish, Portuguese, Japanese, Chinese, Korean, Russian | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| [Shape Up!](https://cdn.online-go.com/shape_up_v1.2.pdf) | Charles Matthews, Seong-June Kim | English, Italian, German, French, Spanish, Portuguese, Japanese, Chinese, Korean, Russian | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| [The Game of Go](https://www.gutenberg.org/ebooks/66632) | Arthur Smith | English, Italian, German, French, Spanish, Portuguese, Japanese, Chinese, Korean, Russian | Public domain |
| [Relentless: Lee Sedol vs Gu Li](https://gogameguru.com/relentless/) | Younggil An, David Ormerod, Josh Hoak | English, Italian, German, French, Spanish, Portuguese, Japanese, Chinese, Korean, Russian | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) |

## Go

The basics from the book "Go" of the German Wikibooks, as it was in December 2026: liberties, connections, capturing, eyes, life and death, ko and
capturing races. The other chapters, such as the rules, the history and the openings, are left out, and so are the parts for stronger players.

Changes to the original:

- the text is shorter, and the chapters on capturing and on races, which are one in the original, are two;
- the diagrams are SGF files. Those that the original has as pictures were drawn again from the text, and some of them may be different;
- some mistakes were corrected, also in a few positions. Notes, which start with "Note of this edition", tell the important ones;
- the English, Italian, French, Spanish, Portuguese, Japanese, Chinese, Korean and Russian texts are automatic translations, checked against the German but not by a
  professional translator.

The authors did not take part in this edition and have not approved it.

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
- the Italian, German, French, Spanish, Portuguese, Japanese, Chinese, Korean and Russian texts are automatic translations, checked against the English but not by a professional
  translator.

The authors of the book did not take part in this edition and have not approved it.

## The Game of Go

The whole book of 1908, from the edition of Project Gutenberg, but for the lists of contents and plates. The six
illustrative games can be followed on the board, and the problems are also exercises in the app.

Changes to the original:

- the diagrams are SGF files, with the coordinates of the book around the board. Each game is divided into some
  diagrams, with the comments next to the moves they speak of;
- the illustrations are left out;
- some misprints in the moves were corrected. Notes, which start with "Note of this edition", tell which ones, and
  explain what is different today in the rules and in the words;
- the Japanese words are written as the author does, also in the translation; for the
  readers of Japanese, Chinese and Korean they are written in their script, with the terms they use;
- the Italian, German, French, Spanish, Portuguese, Japanese, Chinese, Korean and Russian texts are automatic translations,
  checked against the English but not by a professional translator.

## Relentless

The whole book, published by Go Game Guru in 2016, but for the lists of contents and principles and the dedications.
Each game is divided into some chapters.

Changes to the original:

- the diagrams are SGF files, and one below the other. Moves have their true number, where the book writes only the last
  two digits, and the stones drawn in the text are words: "Black 141";
- references to pages became references to chapters;
- a few misprints were corrected, and notes, which start with "Note of this edition", tell the important ones;
- the Italian, German, French, Spanish, Portuguese, Japanese, Chinese, Korean and Russian texts are automatic translations, checked against the English but not by a professional translator.

The authors and the publisher did not take part in this edition and have not approved it.

## Corrections

Mistakes in a translation or in a diagram can be reported in the
[issues](https://github.com/enricodelazzari/baduk-books/issues). [FORMAT.md](FORMAT.md) describes the files,
each book has a glossary with the terms of the translation ([Shape Up!](books/shape-up/glossary.md),
[in German](books/shape-up/glossary-de.md),
[in French](books/shape-up/glossary-fr.md),
[in Spanish](books/shape-up/glossary-es.md),
[in Portuguese](books/shape-up/glossary-pt.md),
[in Japanese](books/shape-up/glossary-ja.md),
[in Chinese](books/shape-up/glossary-zh.md),
[in Korean](books/shape-up/glossary-ko.md),
[in Russian](books/shape-up/glossary-ru.md),
[The Game of Go](books/game-of-go/glossary.md),
[in German](books/game-of-go/glossary-de.md),
[in French](books/game-of-go/glossary-fr.md),
[in Spanish](books/game-of-go/glossary-es.md),
[in Portuguese](books/game-of-go/glossary-pt.md),
[in Japanese](books/game-of-go/glossary-ja.md),
[in Chinese](books/game-of-go/glossary-zh.md),
[in Korean](books/game-of-go/glossary-ko.md),
[in Russian](books/game-of-go/glossary-ru.md), [Relentless](books/relentless/glossary.md),
[in German](books/relentless/glossary-de.md),
[in French](books/relentless/glossary-fr.md),
[in Spanish](books/relentless/glossary-es.md),
[in Portuguese](books/relentless/glossary-pt.md),
[in Japanese](books/relentless/glossary-ja.md),
[in Chinese](books/relentless/glossary-zh.md),
[in Korean](books/relentless/glossary-ko.md),
[in Russian](books/relentless/glossary-ru.md)), and `python3 check.py` checks
that the languages and the diagrams agree.

The app downloads the books from here, and offers an update when their version in `books/index.json` changes:
run `python3 check.py --update` after every change to a book.

## Licence

Shape Up!, its translations and the other files are under the licence [CC BY-SA 4.0](LICENSE).

Relentless, with its translation, diagrams and notes, is under the licence
[CC BY-NC-SA 4.0](books/relentless/LICENSE.md): it cannot be used for commercial purposes.

The Game of Go is in the public domain. What this edition adds to it (translation, diagrams and notes) can be used
freely too, under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
