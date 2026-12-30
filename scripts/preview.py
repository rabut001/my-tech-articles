#!/usr/bin/env python3
"""posts/ の記事を1本、Qiita での見た目で確認する(投稿はされない)。

  python3 scripts/preview.py --login    最初の1回だけ。Qiita のトークンを登録する
                                        (.env に QIITA_TOKEN=... と書いてもよい)
  python3 scripts/preview.py 0002       http://localhost:8888 で確認する(Ctrl+C で終了)

article.md を保存すると、画面に反映される。書きかけでも表示できる。
"""
import argparse
import shutil
import subprocess
import time

from common import ROOT, Stop, find_masks, load_masks, run_main
from publish import find_slug, parse_article, to_qiita

COMPOSE = ["docker", "compose", "run", "--rm", "--build"]
CONTAINER = "my-tech-articles-preview"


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


def preview(number):
    slug = find_slug(number)
    folder = ROOT / ".preview" / "public"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    export(slug)
    source = ROOT / "posts" / slug / "article.md"
    seen = source.stat().st_mtime_ns
    print(f"{slug} を http://localhost:8888 で表示します(Ctrl+C で終了)。", flush=True)
    process = subprocess.Popen([*COMPOSE, "--name", CONTAINER, "--service-ports", "preview"], cwd=ROOT)
    try:
        while process.poll() is None:
            time.sleep(0.5)
            now = source.stat().st_mtime_ns if source.is_file() else seen
            if now == seen:
                continue
            seen = now
            try:
                export(slug)
            except (Stop, ValueError) as error:
                print(f"表示は前のままです: {error}", flush=True)
    except KeyboardInterrupt:
        pass
    finally:
        # Ctrl+C のあとにコンテナが残り、次の起動でポートがぶつかるのを防ぐ
        subprocess.run(["docker", "rm", "--force", CONTAINER], capture_output=True)
        process.wait()
    return 0 if process.returncode in (0, 130, 143) else 1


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
