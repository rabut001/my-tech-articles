#!/usr/bin/env python3
"""posts/ の記事を1本だけ、Qiita に投稿する版(qiita/public/)に書き出す。

  python3 scripts/publish.py 0002          点検して内容を表示し、確認後に書き出す
  python3 scripts/publish.py 0002 --yes    確認を省く(利用者の了承を得てから使う)

書き出しただけでは投稿されない。commit して main に push すると、GitHub Actions が
変更された1記事だけを投稿する。--ci は、その Actions の中で使う。
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import urllib.request

from common import ROOT, Stop, find_masks, load_masks, run_main

REPOSITORY = "rabut001/my-tech-articles"
PUBLIC = "qiita/public"
SLUG = re.compile(r"\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*")
IMAGE = re.compile(r"(\]\(|<img[^>]*?\ssrc=[\"'])(?:\./)?(images/[^)\s\"']+)")


def git(*args, check=True):
    result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and result.returncode:
        raise Stop(f"git {args[0]} に失敗しました。\n{result.stderr.strip()}")
    return result.stdout if result.returncode == 0 else None


# --- 読み込みと変換 ---------------------------------------------------------

def split_front_matter(text, name):
    match = re.match(r"---\n(.*?)\n---\n(.*)", text.replace("\r\n", "\n"), re.S)
    if not match:
        raise Stop(f"{name}: 先頭に --- で囲んだ設定がありません。")
    return match.group(1), match.group(2)


def scalar(value):
    value = value.strip()
    if value.startswith('"'):
        return json.loads(value)
    if value.startswith("'"):
        return value[1:-1].replace("''", "'")
    return value


def parse_article(text, name):
    """article.md を (題名, タグ, 本文) にする。書ける項目は title / tags / emoji / type だけ。"""
    front, body = split_front_matter(text, name)
    title, tags, in_tags = "", [], False
    for line in front.split("\n"):
        item = re.fullmatch(r"\s*-\s+(.+)", line)
        if in_tags and item:
            tags.append(scalar(item.group(1)))
            continue
        key, colon, value = line.partition(":")
        in_tags = key == "tags"
        if not line.strip():
            continue
        if not colon or key not in ("title", "tags", "emoji", "type"):
            raise Stop(f"{name}: 設定に読めない行があります: {line}")
        if key == "tags" and value.strip():
            raise Stop(f"{name}: タグは1行に1つずつ「  - タグ」の形で書いてください。")
        if key == "title":
            title = scalar(value)
    return title, tags, body.strip("\n") + "\n"


def outside_code(body):
    """(行, コードブロックの外かどうか) を順に返す。"""
    fence = None
    for line in body.split("\n"):
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if fence:
            yield line, False
            if mark and mark.group(1).startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif mark:
            fence = mark.group(1)
            yield line, False
        else:
            yield line, True


def to_qiita(slug, title, tags, body, item_id, updated_at):
    base = f"https://raw.githubusercontent.com/{REPOSITORY}/main/posts/{slug}/"
    lines = [
        IMAGE.sub(lambda m: m.group(1) + base + m.group(2), line) if outside else line
        for line, outside in outside_code(body)
    ]
    quote = lambda value: json.dumps(value, ensure_ascii=False)
    front = ["title: " + quote(title), "tags:" if tags else "tags: []", *("  - " + quote(tag) for tag in tags)]
    front += [
        "private: false",
        "updated_at: " + quote(updated_at),
        "id: " + (item_id or "null"),
        "organization_url_name: null",
        "slide: false",
        "ignorePublish: false",
    ]
    return "---\n" + "\n".join(front) + "\n---\n" + "\n".join(lines)


def published_state(text, name):
    """投稿する版から (記事 ID または None, 更新日時, 本文) を取り出す。"""
    front, body = split_front_matter(text, name)
    values = dict(re.findall(r"^(id|updated_at):[ \t]*(.*)$", front, re.M))
    item_id = scalar(values.get("id", ""))
    if item_id in ("", "null"):
        item_id = None
    elif not re.fullmatch(r"[0-9a-f]{20}", item_id):
        raise Stop(f"{name}: 記事 ID の形が正しくありません。")
    return item_id, scalar(values.get("updated_at", "")), body


# --- 点検 -------------------------------------------------------------------

def check_article(slug, title, tags, body):
    problems = []
    if not title or title != title.strip():
        problems.append("題名が空か、前後に空白があります")
    if not 1 <= len(tags) <= 5:
        problems.append(f"タグは1〜5個にしてください(今は{len(tags)}個)")
    problems += [f"タグに空白やカンマがあります: {tag}" for tag in tags if re.search(r"[\s,]", tag)]
    if not body.strip():
        problems.append("本文がありません")
    for number, (line, outside) in enumerate(outside_code(body), 1):
        if not outside:
            continue
        if re.search(r"TODO|FIXME|<!--", line):
            problems.append(f"本文の{number}行目: TODO かコメントが残っています")
        for image in IMAGE.finditer(line):
            if not (ROOT / "posts" / slug / image.group(2)).is_file():
                problems.append(f"本文の{number}行目: 画像がありません: {image.group(2)}")
    text = "\n".join([title, *tags, body])
    problems += [f"伏せる文字列が残っています({label} にする)" for _, label in find_masks(text, load_masks(ROOT))]
    if problems:
        raise Stop("公開できない点があります。\n" + "\n".join(f"- {p}" for p in problems))


def find_slug(number):
    found = [p.name for p in (ROOT / "posts").iterdir() if p.is_dir() and number in (p.name, p.name[:4])]
    if not found:
        raise Stop(f"posts/ に {number} の記事がありません。")
    if len(found) > 1:
        raise Stop(f"番号 {number} の記事が複数あります: {', '.join(sorted(found))}")
    if not SLUG.fullmatch(found[0]) or not 12 <= len(found[0]) <= 50:
        raise Stop(f"フォルダ名は「4桁の番号-英小文字と数字とハイフン」で12〜50文字にしてください: {found[0]}")
    return found[0]


# --- 手元での書き出し -------------------------------------------------------

def publish(number, yes):
    if git("remote").strip():
        git("pull", "--ff-only")  # Actions が書き戻した記事 ID を取り込む
    slug = find_slug(number)
    source = ROOT / "posts" / slug / "article.md"
    if not source.is_file():
        raise Stop(f"{source.relative_to(ROOT)} がありません。")
    title, tags, body = parse_article(source.read_text(encoding="utf-8"), source.name)
    check_article(slug, title, tags, body)

    target = ROOT / PUBLIC / f"{slug}.md"
    item_id, updated_at, old_body = None, "", ""
    if target.exists():
        item_id, updated_at, old_body = published_state(target.read_text(encoding="utf-8"), target.name)
        if item_id is None:
            raise Stop(
                "前回書き出した版に、記事 ID がまだ入っていません。\n"
                "push 前なら、そのファイルを消してからやり直してください。\n"
                "push 後なら、GitHub Actions の結果と、Qiita に投稿されたかを先に確認してください。"
            )
    result = to_qiita(slug, title, tags, body, item_id, updated_at)

    print(f"記事: {slug}\n題名: {title}\nタグ: {', '.join(tags)}")
    if item_id:
        new_body = split_front_matter(result, slug)[1]
        diff = list(difflib.ndiff(old_body.strip().split("\n"), new_body.strip().split("\n")))
        added, removed = (sum(d.startswith(mark) for d in diff) for mark in ("+ ", "- "))
        print(f"種別: 更新 https://qiita.com/rabut/items/{item_id}\n本文の差分: 追加{added}行、削除{removed}行")
    else:
        print("種別: 新規投稿")
    if not yes:
        if not sys.stdin.isatty():
            raise Stop("まだ書き出していません。内容の了承を得てから --yes を付けて実行してください。")
        if input("この記事を投稿用に書き出しますか? [y/N] ").strip().lower() != "y":
            raise Stop("書き出しませんでした。")
    target.write_text(result, encoding="utf-8")
    print(f"書き出しました: {target.relative_to(ROOT)}\nこのファイルを commit して main に push すると、Qiita に投稿されます。")
    return 0


# --- GitHub Actions での確認 -------------------------------------------------

def my_titles():
    """自分の投稿済み記事の題名(二重投稿の確認用)。"""
    titles = set()
    for page in range(1, 101):
        request = urllib.request.Request(
            f"https://qiita.com/api/v2/authenticated_user/items?page={page}&per_page=100",
            headers={"Authorization": f"Bearer {os.environ['QIITA_TOKEN']}"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            items = json.load(response)
        titles |= {item["title"] for item in items}
        if len(items) < 100:
            break
    return titles


def select_for_ci(before, after, titles=my_titles):
    """この push で投稿する記事のファイル名(拡張子なし)を返す。なければ None。"""
    if not before.strip("0"):
        print("最初の push なので、投稿しません。")
        return None
    changed = git("diff", "--name-only", "--no-renames", "--diff-filter=AMT", "-z", before, after, "--", PUBLIC)
    targets = []
    for path in filter(None, changed.split("\0")):
        slug = path[len(PUBLIC) + 1:].removesuffix(".md")
        if not path.endswith(".md") or not SLUG.fullmatch(slug):
            raise Stop(f"想定外のファイルが変更されています: {path}")
        text = git("show", f"{after}:{path}")
        item_id, updated_at, _ = published_state(text, path)
        old = git("show", f"{before}:{path}", check=False)
        old_id = published_state(old, path)[0] if old else None
        if old_id != item_id:
            if old_id:
                raise Stop(f"{path}: 記事 ID が変わっています。別の記事を上書きするおそれがあります。")
            print(f"{path}: 投稿済みの記事の ID を登録する変更なので、投稿しません。")
            continue
        targets.append((slug, path, text, item_id, updated_at))
    if not targets:
        print("投稿する記事はありません。")
        return None
    if len(targets) > 1:
        raise Stop("1回の push で投稿できるのは1記事だけです: " + ", ".join(t[0] for t in targets))

    slug, path, text, item_id, updated_at = targets[0]
    source = git("show", f"{after}:posts/{slug}/article.md")
    article = parse_article(source, f"posts/{slug}/article.md")
    if to_qiita(slug, *article, item_id, updated_at) != text:
        raise Stop(f"{path}: posts/ の内容と一致しません。直接編集せず、publish.py で書き出してください。")
    if item_id is None and article[0] in titles():
        raise Stop("同じ題名の記事が、すでに Qiita にあります。二重投稿を防ぐため止めました。\n"
                   f"投稿済みなら、その記事の ID を {path} の id に書いてください。")
    print(f"投稿します: {slug}({'更新' if item_id else '新規'})")
    return slug


def main():
    parser = argparse.ArgumentParser(description="記事を1本、Qiita に投稿する版に書き出す")
    parser.add_argument("number", nargs="?", help="記事の番号(例: 0002)")
    parser.add_argument("--yes", action="store_true", help="確認を省く")
    parser.add_argument("--ci", nargs=2, metavar=("BEFORE", "AFTER"), help="GitHub Actions 用")
    args = parser.parse_args()
    if args.ci:
        slug = select_for_ci(*args.ci)
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            output.write(f"name={slug or ''}\n")
        return 0
    if not args.number:
        parser.error("記事の番号を指定してください")
    return publish(args.number, args.yes)


if __name__ == "__main__":
    run_main(main)
