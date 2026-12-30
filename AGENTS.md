# このリポジトリについて

技術記事の企画、調査、執筆、公開を管理するリポジトリ。Qiita に投稿し、将来は Zenn にも並行投稿する可能性がある。GitHub 上で公開しており、記事をリポジトリで管理する方法の参考例も兼ねる。

このファイルが、すべてのエージェント共通のルールの実体。`CLAUDE.md` はこのファイルを読み込むだけにする。エージェント固有の記憶機能に頼らず、残すべき決めごとはここか、各記事の `notes.md` に書く。

## 構成

| 場所 | 内容 |
|---|---|
| `posts/NNNN-topic/` | 執筆する場所。push しても Qiita には投稿されない |
| `posts/*/article.md` | 記事の正本。先頭の設定は `title` と `tags`(Zenn に出す記事だけ `emoji` と `type`)。メモやコメントは書かない |
| `posts/*/notes.md` | 企画、調査、決定事項 |
| `posts/*/data/` | 公開用に加工したデータ |
| `posts/*/images/` | 画像。`article.md` からは `images/...` と相対パスで書く |
| `qiita/public/` | Qiita に投稿する版。`scripts/publish.py` が作る。直接編集しない(記事 ID の復旧だけは例外) |
| `private/` | Git 管理外。生データ、伏せる文字列の一覧、未公開のネタ |
| `tools/preview/`、`compose.yaml` | Qiita のプレビュー用の Docker 設定。書き出し先は Git 管理外の `.preview/` |
| `.agents/skills/` | skill の実体。`.claude/skills/` には skill ごとのリンクだけを置く |

- `NNNN` は4桁の連番で、フォルダを作った順。公開順ではない。欠番は埋めない。番号の重複を避けるため、フォルダは `main` で作る。
- フォルダ名は、英小文字、数字、ハイフンで12〜50文字(Zenn の slug の条件に合わせている)。公開後は変えない。
- リポジトリ直下の `articles/`、`books/`、`images/` は、Zenn の GitHub 連携が使う名前なので空けておく。

## 公開するものと、しないもの

- `private/` の外に置くものは、書きかけも含めてすべて公開される前提で書く。
- 伏せる名称は `private/` の中にだけ書く。ほかの場所では置換後の名前を使う。
- 生データは `private/NNNN-topic/raw/` に置く。`private/` はバックアップされないので、残したいものは、できるだけ加工して `posts/*/data/` に置く。手順は skill `prepare-data` に従う。
- 会社の業務データや機密は、一切使わない。
- トークンを commit しない。
- `git add -f` と `git clean -x` は使わない(前者は `private/` を公開し、後者は消してしまう)。

## 公開の流れ

1. skill `pre-publish` に従って点検する。見た目は `python3 scripts/preview.py NNNN` で確認できる。
2. `python3 scripts/publish.py NNNN` で内容を表示する。利用者の了承を得てから `--yes` を付けて実行し、`qiita/public/` に書き出す。
3. commit して `main` に push する。GitHub Actions が、変更された1記事だけを投稿し、記事 ID を書き戻す。
4. `git pull` し、README の記事一覧を更新する。

- **`qiita/public/` の変更を push すると、Qiita に公開される。push の前に、必ず利用者の了承を得る。**
- 1回の push で投稿できるのは1記事だけ。
- 記事 ID(`id`)を消したり変えたりしない。ID がないと、更新のつもりが二重投稿になる。
- 投稿後に ID の書き戻しに失敗した場合は、記事の URL の末尾を `id` に書いて push する(この変更では投稿されない)。

## 記事の方針

- 技術的な正確性を優先する。確認していないことは断定しない。
- 仕様や料金など変わる情報は、一次情報で確認し、URL と確認日を `notes.md` に残す。
- 手順だけでなく、他の開発者にも役立つ知見を書く。
- 文体と体裁は `docs/style-guide.md` を目安にする。
- 著者の GitHub リポジトリ(`rabut001`)は元ネタにしてよい。根拠にした場合は、URL と commit を `notes.md` に残す。非公開リポジトリの内容は、利用者に確認してから使う。
- 著者の過去記事(https://qiita.com/rabut)と題材が重ならないかを、執筆前に確認する。一覧は `https://qiita.com/api/v2/users/rabut/items?per_page=100` で取得できる。

## 作業環境

- スクリプトは Python 3.9 以降の標準ライブラリだけで動く。プレビューだけは Docker を使う。
- Qiita CLI を直接実行しない。過去記事が取り込まれ、画面のボタンからも投稿できてしまう。`scripts/preview.py` は、どちらも止めている。
- Qiita CLI のバージョンは、`tools/preview/Dockerfile` と `.github/workflows/publish-qiita.yml` でそろえる。
- clone したら `git config core.hooksPath .githooks` を実行する。伏せる文字列を含む commit を止める検査が有効になる。
- `scripts/` を変えたら `python3 -m unittest discover tests` を実行する。
