# Format of the books

Each book is a folder of `books`, with two files or more for each chapter; chapter 0 is the introduction.

    books/<book>/text/chapter-<number>.<language>.txt
    books/<book>/diagrams/chapter-<number>.json

`books/index.json` has the version of each book, which `python3 check.py --update` writes.

## Text

Blocks separated by an empty line, each one on a single line:

- `# title` of the chapter, `## title` of a section, `### title` of a box;
- `[p11-1]`, alone, is the diagram with that id;
- anything else is a paragraph, with `*italic*` and `**bold**`.

The diagrams are shown one below the other, each before the text about it. A translation has the same blocks
in the same order.

## Diagrams

A JSON object with an SGF game for each id, the same for every language. The id has the page of the printed book
and the place of the diagram in it. The board is always 19x19.

- The first node has the stones without a number (`AB`, `AW`), the marked ones (`TR`), the letters (`LB`) and the
  part of the board to show (`VW`).
- Then there is a node for each numbered stone, with `MN` when the number does not follow the previous one.
- `BADUKLN[x1,y1:x2,y2]` is a line drawn on the board, in points from the top left corner, which is 0,0;
  9.5 is halfway between two points.
