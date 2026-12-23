# Format of the books

Each book is a folder of `books`, with two files or more for each chapter; chapter 0 is the introduction.
A set of problems has files of its own, with the number of the chapter that it follows.

    books/<book>/text/chapter-<number>.<language>.txt
    books/<book>/diagrams/chapter-<number>.json
    books/<book>/text/problems-<number>.<language>.txt
    books/<book>/diagrams/problems-<number>.json

`books/index.json` has the version of each book, which `python3 check.py --update` writes.

## Text

Blocks separated by an empty line, each one on a single line:

- `# title` of the chapter, `## title` of a section, `### title` of a box;
- `[p11-1]`, alone, is the diagram with that id;
- anything else is a paragraph, with `*italic*` and `**bold**`.

The diagrams are shown one below the other, each before the text about it. A translation has the same blocks
in the same order.

## Problems

A set of problems has the same blocks. After its `# title`, each problem is:

- `## Problem 1`, the title;
- the diagram of the question, which has no moves, and a paragraph with what to do;
- `[right]`, alone, and then the diagrams and the paragraphs about the right answer;
- if the book has them, `[wrong]` and then the diagrams and the paragraphs about the wrong answer.

The answer is a move on the diagram of the question. The right ones are the moves with number 1 in the diagrams
after `[right]`, and the wrong ones those after `[wrong]`; each part has one at least. Only the diagrams that start
from the position of the question count, where both show the board: others may show what happens later. If the question has letters, they are the only points to choose from,
and each one is right or wrong; the book may speak of other moves too.

## Diagrams

A JSON object with an SGF game for each id, the same for every language. The id has the page of the printed book
and the place of the diagram in it. The board is always 19x19.

- The first node has the stones without a number (`AB`, `AW`), the marked ones (`TR`), the letters (`LB`) and the
  part of the board to show (`VW`).
- Then there is a node for each numbered stone, with `MN` when the number does not follow the previous one.
- `BADUKLN[x1,y1:x2,y2]` is a line drawn on the board, in points from the top left corner, which is 0,0;
  9.5 is halfway between two points.
- `BADUKCO[1]` in the first node shows the coordinates around the board.
