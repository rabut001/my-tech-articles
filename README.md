# my-tech-articles

技術記事を GitHub で管理し、選んだ記事だけを Qiita に投稿するためのリポジトリです。記事そのものに加えて、記事をリポジトリで管理する方法の例としても公開しています。

## 記事一覧

| 番号 | 記事 | 公開日 |
|---|---|---|
| 0001 | [再起動後に片方のネットワークドライブだけ「利用不可」 ― 舐めていたら16GBのログダンプを調べるハメになった](https://qiita.com/rabut/items/cba69272d5ac6f5ea150)([原稿とデータ](posts/0001-shared-drive-after-reboot/)) | 2026-11-29 |

## しくみ

```
posts/0002-topic/article.md      執筆する場所。push しても投稿されない
        ↓ python3 scripts/publish.py 0002
qiita/public/0002-topic.md       Qiita に投稿する版
        ↓ commit して main に push
GitHub Actions                   変更された1記事だけを Qiita に投稿
```

複数の記事を並行して書いても、公開の操作をした記事だけが投稿されます。

| 起こりがちなミス | 防ぎ方 |
|---|---|
| 書きかけの記事を push した | `qiita/public/` にないので投稿されない |
| 公開済みの記事を修正している途中で push した | `qiita/public/` は前の版のままなので投稿されない |
| 複数の記事をまとめて公開しそうになった | Actions がエラーで止める |
| `qiita/public/` を直接編集した | `posts/` の内容と一致しないので、Actions が止める |
| 同じ記事を二重に投稿しそうになった | 同じ題名の記事が Qiita にあれば、Actions が止める |

公開しない生データやネタは、Git 管理外の `private/` に置きます。伏せる文字列の一覧を `private/` に用意しておくと、それを含む commit を止めます。

AI エージェント向けのルールは [AGENTS.md](AGENTS.md)、skill は [.agents/skills/](.agents/skills/) が実体です。Claude Code 用の `CLAUDE.md` と `.claude/skills/` は、そこを参照しています。

## 使いはじめるとき

1. `git config core.hooksPath .githooks` で commit 前の検査を有効にします。
2. Qiita で `read_qiita` と `write_qiita` の権限を持つトークンを発行し、GitHub の Secrets に `QIITA_TOKEN` として登録します。
3. 別のリポジトリで使う場合は、`scripts/publish.py` の `REPOSITORY` と、記事 URL のユーザー名を書き換えます。

## ライセンス

- スクリプト、skill、設定、`AGENTS.md` などの管理のしくみ: [MIT License](LICENSE)
- 記事、メモ、画像、データ(`posts/` と `qiita/`): 無断転載を禁止します
