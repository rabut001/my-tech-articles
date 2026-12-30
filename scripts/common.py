"""publish.py と check_private.py の共通処理。標準ライブラリだけで動く。"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Stop(Exception):
    """利用者に理由を伝えて処理を止める。"""


def load_masks(root):
    """private/**/mask.md の表から、「検査」列が「する」の行の文字列を集める。

    戻り値は (文字列, 置換後の表記) の一覧。
    """
    masks = []
    for path in sorted((root / "private").glob("**/mask.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and cells[0] == "する":
                masks += [(word, cells[2]) for word in re.findall(r"`([^`]+)`", cells[1])]
    return masks


def find_masks(text, masks):
    """text に残っている伏せる文字列を (行番号, 置換後の表記) で返す。実名は表示しない。"""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        folded = line.casefold()
        hits += [(number, label) for word, label in masks if word.casefold() in folded]
    return hits


def run_main(main):
    try:
        sys.exit(main())
    except Stop as error:
        print(f"中止: {error}", file=sys.stderr)
        sys.exit(1)
