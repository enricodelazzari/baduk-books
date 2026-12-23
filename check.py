"""Checks that every language of a book has the same blocks, and that all the diagrams exist and are used.

With --update it also writes the versions of the books in books/index.json, which tell the app what is new.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

errors = []
# Of a problem.
PARTS = ("[right]", "[wrong]")


def blocks(path):
    return [block.strip() for block in path.read_text(encoding="utf-8").split("\n\n") if block.strip()]


def kind(block):
    return block if re.fullmatch(r"\[[\w-]+\]", block) else re.match(r"#*", block)[0]


def points(sgf, key):
    """The first two letters of each value: the point, also of a label."""
    return {value[:2] for values in re.findall(rf"(?<![A-Z]){key}((?:\[[^\]]*\])+)", sgf) for value in re.findall(r"\[([^\]]*)\]", values)}


def first_move(sgf):
    """None if the numbers do not start from 1."""
    move = re.search(r";(?:[A-Z]+\[[^\]]*\])*?[BW]\[(\w\w)\][^;]*", sgf)
    return move[1] if move and not re.search(r"MN\[(?!1\])", move[0]) else None


def stones(sgf, area):
    left, top, right, bottom = area
    return {color: {p for p in points(sgf, color) if left <= p[0] <= right and top <= p[1] <= bottom} for color in ("AB", "AW")}


def shown(sgf):
    return re.search(r"VW\[(\w)(\w):(\w)(\w)\]", sgf).groups()


def is_same_start(question, answer):
    """Where both diagrams show the board."""
    a, b = shown(question), shown(answer)
    area = (max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]))
    return stones(question, area) == stones(answer, area)


def check_problems(path, blocks, diagrams):
    """Every problem has the parts it needs, and its answers start from its question."""
    problems = "\n".join(blocks).split("\n##\n")[1:]
    for number, problem in enumerate(problems, 1):
        def wrong_if(is_wrong, text):
            if is_wrong:
                errors.append(f"{path}: problem {number}: {text}")
        head, *parts = re.split(r"\n(?=\[right\]|\[wrong\])", problem)
        names = re.findall(r"\[([\w-]+)\]", head)
        wrong_if(len(names) != 1 or [part[:7] for part in parts] not in (["[right]"], ["[right]", "[wrong]"]), "not the right parts")
        if len(names) != 1 or names[0] not in diagrams:
            continue
        question = diagrams[names[0]]
        wrong_if(first_move(question), "the question has moves")
        moves = []
        for part in parts:
            moves.append(set())
            for name in re.findall(r"\[([\w-]+)\]", part)[1:]:
                move = first_move(diagrams.get(name, ""))
                if move and is_same_start(question, diagrams[name]):
                    moves[-1].add(move)
                elif move:
                    print(f"{path.stem}: {name} is not an answer to problem {number}: it starts from another position")
            wrong_if(not moves[-1], f"no answer after {part[:7]}")
        letters = points(question, "LB")
        wrong_if(not letters <= set().union(*moves), "a letter is not in the answers")
        wrong_if(len(moves) == 2 and moves[0] & moves[1], "a move is both right and wrong")
    print(f"{path.stem}: {len(problems)} problems")


for book in sorted(Path(__file__).parent.glob("books/*")):
    for path in sorted(book.glob("diagrams/*.json")):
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
        ids = [block[1:-1] for block in first if block.startswith("[") and block not in PARTS]
        if sorted(ids) != sorted(diagrams):
            errors.append(f"{path}: not the diagrams of the text: {sorted(set(ids) ^ set(diagrams))}")
        for name, sgf in diagrams.items():
            if not re.fullmatch(r"\(;SZ\[19\](?:;?(?:[A-Z]+(?:\[[^\]]*\])+))*\)", sgf):
                errors.append(f"{path}: {name} is not valid")
        if path.stem.startswith("problems-"):
            check_problems(path, first, diagrams)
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
