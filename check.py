"""Checks that every language of a book has the same blocks, and that all the diagrams exist and are used.

With --update it also writes the versions of the books in books/index.json, which tell the app what is new.
"""
import hashlib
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



def version(book):
    """It changes with the contents."""
    digest = hashlib.sha256()
    for path in sorted([*book.glob("text/*.txt"), *book.glob("diagrams/*.json")]):
        digest.update(path.relative_to(book).as_posix().encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()[:12]


index = Path(__file__).parent / "books" / "index.json"
versions = {book.name: version(book) for book in sorted(index.parent.iterdir()) if book.is_dir()}
if "--update" in sys.argv:
    index.write_text(json.dumps(versions, indent=1) + "\n", encoding="utf-8")
elif not index.exists() or json.loads(index.read_text(encoding="utf-8")) != versions:
    errors.append("books/index.json is old: run python3 check.py --update")

print("\n".join(errors) or "Everything agrees.")
sys.exit(bool(errors))
