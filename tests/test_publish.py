"""誤投稿を防ぐ仕組みの試験。一時的な Git リポジトリで動かし、Qiita には接続しない。"""
import contextlib
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import check_private  # noqa: E402
import preview  # noqa: E402
import publish  # noqa: E402
from common import Stop  # noqa: E402

ID = "0123456789abcdef0123"
ONE, TWO = "0001-first-topic", "0002-second-topic"
ZERO = "0" * 40


class Base(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        for module in (publish, check_private, preview):
            patch = mock.patch.object(module, "ROOT", self.root)
            patch.start()
            self.addCleanup(patch.stop)
        output = contextlib.redirect_stdout(io.StringIO())
        output.__enter__()
        self.addCleanup(output.__exit__, None, None, None)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "test")
        self.git("config", "user.email", "test@example.com")
        (self.root / publish.PUBLIC).mkdir(parents=True)
        self.article(ONE)
        self.article(TWO)
        self.start = self.commit()

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True, text=True).stdout.strip()

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "test")
        return self.git("rev-parse", "HEAD")

    def write(self, path, text):
        path = self.root / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def article(self, slug, body="本文\n", title=None):
        self.write(f"posts/{slug}/article.md", f"---\ntitle: {title or slug}\ntags:\n  - Git\n---\n\n{body}")

    def public(self, slug):
        return self.root / publish.PUBLIC / f"{slug}.md"

    def set_id(self, slug, item_id=ID):
        path = self.public(slug)
        path.write_text(path.read_text(encoding="utf-8").replace("id: null", f"id: {item_id}"), encoding="utf-8")

    def ci(self, before, titles=()):
        return publish.select_for_ci(before, self.commit(), lambda: set(titles))


class SelectForCi(Base):
    def test_new_article_is_selected(self):
        publish.publish("0001", True)
        self.assertEqual(self.ci(self.start), ONE)

    def test_draft_is_not_published(self):
        self.article(ONE, "書きかけ TODO\n")
        self.assertIsNone(self.ci(self.start))

    def test_editing_published_article_is_not_published(self):
        publish.publish("0001", True)
        self.set_id(ONE)
        before = self.commit()
        self.article(ONE, "修正の途中\n")
        self.assertIsNone(self.ci(before))
        publish.publish("0001", True)
        self.assertEqual(self.ci(before), ONE)

    def test_two_articles_are_rejected(self):
        publish.publish("0001", True)
        publish.publish("0002", True)
        with self.assertRaisesRegex(Stop, "1記事だけ"):
            self.ci(self.start)

    def test_direct_edit_is_rejected(self):
        publish.publish("0001", True)
        path = self.public(ONE)
        path.write_text(path.read_text(encoding="utf-8") + "直接編集\n", encoding="utf-8")
        with self.assertRaisesRegex(Stop, "一致しません"):
            self.ci(self.start)

    def test_duplicate_title_is_rejected(self):
        publish.publish("0001", True)
        with self.assertRaisesRegex(Stop, "二重投稿"):
            self.ci(self.start, [ONE])

    def test_first_push_and_id_registration_do_not_publish(self):
        publish.publish("0001", True)
        self.set_id(ONE)
        self.assertIsNone(self.ci(self.start))
        self.assertIsNone(publish.select_for_ci(ZERO, "HEAD"))

    def test_changed_or_removed_id_is_rejected(self):
        publish.publish("0001", True)
        self.set_id(ONE)
        before = self.commit()
        path = self.public(ONE)
        original = path.read_text(encoding="utf-8")
        for new in ("null", "f" * 20):
            path.write_text(original.replace(ID, new), encoding="utf-8")
            with self.assertRaisesRegex(Stop, "ID が変わって"):
                self.ci(before)

    def test_deleted_file_is_ignored(self):
        publish.publish("0001", True)
        self.set_id(ONE)
        before = self.commit()
        self.public(ONE).unlink()
        self.assertIsNone(self.ci(before))


class Publish(Base):
    def test_id_is_kept_on_update(self):
        publish.publish("0001", True)
        self.set_id(ONE)
        self.article(ONE, "新しい本文\n")
        publish.publish("0001", True)
        text = self.public(ONE).read_text(encoding="utf-8")
        self.assertIn(f"id: {ID}", text)
        self.assertIn("新しい本文", text)

    def test_stops_while_id_is_missing(self):
        publish.publish("0001", True)
        with self.assertRaisesRegex(Stop, "ID がまだ"):
            publish.publish("0001", True)

    def test_needs_confirmation(self):
        with mock.patch("sys.stdin", io.StringIO()), self.assertRaisesRegex(Stop, "了承"):
            publish.publish("0001", False)
        self.assertFalse(self.public(ONE).exists())

    def test_problems_are_rejected(self):
        for body in ("TODO\n", "<!-- メモ -->\n", "![図](images/none.png)\n"):
            self.article(ONE, body)
            with self.assertRaisesRegex(Stop, "公開できない"):
                publish.publish("0001", True)

    def test_mask_is_rejected_without_showing_it(self):
        self.write("private/0001/mask.md", "| する | `Secret-Name` | Folder-A | |\n| しない | `work` | - | |\n")
        self.article(ONE, "secret-name と work\n")
        with self.assertRaises(Stop) as caught:
            publish.publish("0001", True)
        self.assertIn("Folder-A", str(caught.exception))
        self.assertNotIn("Secret-Name", str(caught.exception))

    def test_images_are_converted_only_outside_code(self):
        self.write(f"posts/{ONE}/images/a.png", "x")
        self.article(ONE, "![図](images/a.png)\n\n```md\n![例](images/b.png) TODO\n```\n")
        publish.publish("0001", True)
        text = self.public(ONE).read_text(encoding="utf-8")
        self.assertIn(f"/main/posts/{ONE}/images/a.png)", text)
        self.assertIn("![例](images/b.png)", text)


class CheckPrivate(Base):
    def test_masked_text_and_private_files_are_blocked(self):
        self.write("private/0001/mask.md", "| する | `Secret-Name` | Folder-A | |\n")
        self.write("posts/memo.md", "ふつうの文\n")
        self.git("add", "posts/memo.md")
        self.assertEqual(check_private.main(), 0)
        self.write("posts/memo.md", "SECRET-NAME\n")
        self.git("add", "posts/memo.md")
        self.assertEqual(check_private.main(), 1)
        self.write("posts/memo.md", "ふつうの文\n")
        self.git("add", "posts/memo.md", "private/0001/mask.md")
        self.assertEqual(check_private.main(), 1)



class Preview(Base):
    def setUp(self):
        super().setUp()
        (self.root / ".preview/public").mkdir(parents=True)
        self.output = self.root / f".preview/public/{ONE}.md"

    def test_draft_is_exported_only_to_preview(self):
        self.write(f"posts/{ONE}/article.md", "---\ntitle: 題名\ntags:\n---\n\n書きかけ TODO\n")
        preview.export(ONE)
        self.assertIn("tags: []", self.output.read_text(encoding="utf-8"))
        self.assertIn("書きかけ TODO", self.output.read_text(encoding="utf-8"))
        self.assertFalse(self.public(ONE).exists())

    def test_masked_text_is_not_sent(self):
        self.write("private/0001/mask.md", "| する | `Secret-Name` | Folder-A | |\n")
        self.article(ONE, "secret-name\n")
        with self.assertRaisesRegex(Stop, "伏せる文字列"):
            preview.export(ONE)
        self.assertFalse(self.output.exists())

    def test_second_start_leaves_the_first_alone(self):
        self.output.write_text("表示中", encoding="utf-8")
        with mock.patch.object(preview, "containers", return_value=["first"]), \
                mock.patch.object(preview.subprocess, "Popen") as popen, \
                mock.patch.object(preview.subprocess, "run") as run:
            with self.assertRaisesRegex(Stop, "すでに動いています"):
                preview.preview("0002")
        popen.assert_not_called()
        run.assert_not_called()
        self.assertEqual(self.output.read_text(encoding="utf-8"), "表示中")

    def test_only_own_container_is_removed(self):
        # 起動の確認をすり抜けて名前がぶつかった場合。自分のコンテナはできていない
        with mock.patch.object(preview, "containers", return_value=[]) as containers, \
                mock.patch.object(preview.subprocess, "Popen") as popen, \
                mock.patch.object(preview.subprocess, "run") as run:
            popen.return_value.poll.return_value = popen.return_value.returncode = 1
            self.assertEqual(preview.preview("0001"), 1)
        self.assertIn("label=my-tech-articles.preview=", containers.call_args.args[0])
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
