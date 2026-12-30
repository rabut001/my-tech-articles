#!/usr/bin/env python3
"""commit しようとしている内容に、公開しないものが含まれていないかを調べる。"""
import subprocess

from common import ROOT, find_masks, load_masks, run_main


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout


def main():
    masks = load_masks(ROOT)
    if not masks:
        print("注意: private/ に伏せる文字列の一覧がないため、文字列の検査は行いません。")
    names = git("diff", "--cached", "--name-only", "--diff-filter=ACMRT", "-z").decode().split("\0")
    problems = []
    for name in filter(None, names):
        if name.startswith("private/"):
            problems.append(f"{name}: private/ のファイルは commit できません")
            continue
        problems += [f"ファイル名に伏せる文字列があります({label})" for _, label in find_masks(name, masks)]
        data = git("show", f":{name}")
        if b"\0" in data:
            continue  # 画像などは検査できない。目視で確認する
        problems += [
            f"{name}:{number}: 伏せる文字列があります({label} にする)"
            for number, label in find_masks(data.decode("utf-8", "replace"), masks)
        ]
    for problem in problems:
        print(problem)
    if problems:
        print("commit を止めました。")
        return 1
    return 0


if __name__ == "__main__":
    run_main(main)
