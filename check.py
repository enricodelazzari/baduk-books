"""Checks that every language of a book has the same blocks, and that all the diagrams exist and are used."""
import json
import re
import sys
from pathlib import Path

errors = []


def blocks(path):
    return [block.strip() for block in path.read_text(encoding="utf-8").split("\n\n") if block.strip()]


def kind(block):
    return block if re.fullmatch(r"\[[\w-]+\]", block) else re.match(r"#*", block)[0]


for book in sorted(Path(__file__).parent.glob("books/*")):
    for path in sorted(book.glob("diagrams/chapter-*.json")):
        diagrams = json.loads(path.read_text(encoding="utf-8"))
        texts = sorted(book.glob(f"text/{path.stem}.*.txt"))
        if not texts:
            errors.append(f"{path}: no text")
            continue
        first = [kind(block) for block in blocks(texts[0])]
        for text in texts:
            if [kind(block) for block in blocks(text)] != first:
                errors.append(f"{text}: not the same blocks as {texts[0].name}")
            for block in blocks(text):
                if "\n" in block:
                    errors.append(f"{text}: more than one line in: {block[:60]}")
        ids = [block[1:-1] for block in first if block.startswith("[")]
        if sorted(ids) != sorted(diagrams):
            errors.append(f"{path}: not the diagrams of the text: {sorted(set(ids) ^ set(diagrams))}")
        for name, sgf in diagrams.items():
            if not re.fullmatch(r"\(;SZ\[19\](?:;?(?:[A-Z]+(?:\[[^\]]*\])+))*\)", sgf):
                errors.append(f"{path}: {name} is not valid")
        print(f"{book.name} {path.stem}: {len(diagrams)} diagrams, {len(texts)} languages")

print("\n".join(errors) or "Everything agrees.")
sys.exit(bool(errors))
