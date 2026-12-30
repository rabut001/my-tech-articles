#!/usr/bin/env python3
"""posts/ の記事を1本、Qiita での見た目で確認する(投稿はされない)。

  python3 scripts/preview.py --login    最初の1回だけ。Qiita のトークンを登録する
                                        (.env に QIITA_TOKEN=... と書いてもよい)
  python3 scripts/preview.py 0002       表示された URL を開いて確認する(Ctrl+C で終了)

article.md を保存すると、画面に反映される。書きかけでも表示できる。
"""
import argparse
import shutil
import subprocess
import time
import urllib.request
import uuid

from common import ROOT, Stop, find_masks, load_masks, run_main
from publish import find_slug, parse_article, to_qiita

COMPOSE = ["docker", "compose", "run", "--rm", "--build"]
CONTAINER = "my-tech-articles-preview"
SERVER = "http://localhost:8888"


def export(slug):
    """article.md を .preview/public/ に書き出す。本文は表示のため Qiita に送られる。"""
    source = ROOT / "posts" / slug / "article.md"
    if not source.is_file():
        raise Stop(f"posts/{slug}/article.md がありません。")
    text = source.read_text(encoding="utf-8")
    hits = find_masks(text, load_masks(ROOT))
    if hits:
        raise Stop("伏せる文字列があるため、表示しません。\n"
                   + "\n".join(f"- {number}行目({label} にする)" for number, label in hits))
    title, tags, body = parse_article(text, source.name)
    target = ROOT / ".preview" / "public" / f"{slug}.md"
    target.write_text(to_qiita(slug, title, tags, body, None, ""), encoding="utf-8")


def containers(filter_):
    """条件に合うコンテナの ID を返す(止まっているものも含む)。"""
    result = subprocess.run(["docker", "ps", "--all", "--quiet", "--filter", filter_], capture_output=True, text=True)
    if result.returncode:
        raise Stop(f"Docker を使えません。\n{result.stderr.strip()}")
    return result.stdout.split()


def is_ready():
    """プレビューの画面を開ける状態かどうか。"""
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(f"{SERVER}/api/items", timeout=1) as response:
            return response.status == 200
    except OSError:
        return False


def preview(number):
    slug = find_slug(number)
    # 書き出し先も共有しているので、何かを変える前に確かめる
    if containers(f"name=^/{CONTAINER}$"):
        raise Stop("プレビューは、すでに動いています。動かしたターミナルで Ctrl+C を押してから、やり直してください。\n"
                   f"見つからないときは、次のコマンドで止められます: docker rm --force {CONTAINER}")
    folder = ROOT / ".preview" / "public"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    export(slug)
    source = ROOT / "posts" / slug / "article.md"
    seen = source.stat().st_mtime_ns
    print(f"{slug} のプレビューを起動しています。", flush=True)
    label = f"my-tech-articles.preview={uuid.uuid4().hex}"
    process = subprocess.Popen(
        [*COMPOSE, "--name", CONTAINER, "--label", label, "--service-ports", "preview"], cwd=ROOT)
    ready = interrupted = False
    try:
        while process.poll() is None:
            time.sleep(0.5)
            if not ready and is_ready():
                ready = True
                print(f"\n次の URL で確認できます(Ctrl+C で終了)。\n{SERVER}/items/show?basename={slug}\n", flush=True)
            now = source.stat().st_mtime_ns if source.is_file() else seen
            if now == seen:
                continue
            seen = now
            try:
                export(slug)
            except (Stop, ValueError) as error:
                print(f"表示は前のままです: {error}", flush=True)
    except KeyboardInterrupt:
        interrupted = True
    finally:
        # Ctrl+C のあとにコンテナが残り、次の起動でポートがぶつかるのを防ぐ。
        # 名前で消すと、ほかで動いているプレビューを止めうるので、自分が作ったものだけを消す
        for container in containers(f"label={label}"):
            subprocess.run(["docker", "rm", "--force", container], capture_output=True)
        process.wait()
    return 0 if interrupted or process.returncode in (0, 130, 143) else 1


def main():
    parser = argparse.ArgumentParser(description="記事を Qiita での見た目で確認する")
    parser.add_argument("number", nargs="?", help="記事の番号(例: 0002)")
    parser.add_argument("--login", action="store_true", help="Qiita のトークンを登録する")
    args = parser.parse_args()
    if args.login:
        (ROOT / ".preview").mkdir(exist_ok=True)
        return subprocess.run([*COMPOSE, "preview", "qiita", "login"], cwd=ROOT).returncode
    if not args.number:
        parser.error("記事の番号を指定してください")
    return preview(args.number)


if __name__ == "__main__":
    run_main(main)
