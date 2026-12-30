# 全問に広げた結果（2026-12-18〜12-19）

元は、公開リポジトリの記録 [realism.json](https://github.com/rabut001/claude-code-training/blob/c1431eaa/docs/ccar-p-2612/review/realism.json)（コミット [`c1431eaa`](https://github.com/rabut001/claude-code-training/commit/c1431eaa) の時点）と、そのときの会話。問題はすべて自作の練習問題で、本物の試験問題ではない。

## 数

| 段階 | 問題数 |
|---|---|
| 対象（180問のうち、作り直し中の2問を除く） | 178 |
| 1回目に指摘が出た | 44 |
| 別の確認役にもう一度見せて、同じ項目で指摘が出た（確かな指摘） | 24 |
| うち、言葉だけの直し（wording） | 10 |
| うち、筋の直し（story） | 14 |
| 確かな指摘のうち、直さないと判断したもの | 0 |

- 確かな指摘の内訳（1問に複数あり）：better_fix 12、wording 12、obvious_check 3。
- この178問は、正解を隠して解く役のレビューなどを通り、いったん合格していた問題。
- 24問はすべて直した。直した問題をもう一度確認役に通し、2回続けて指摘が残った3問も言葉を直して、最後は全問が合格した。

## 筋を直した14問

| 問題 | 項目 | 確認役の指摘（most_serious、原文） | 会話の Claude が書いた仕分けの理由 |
|---|---|---|---|
| 1.1-001 | better_fix | Two approvals per entry needs 1,800 reviews a day, beyond the stem's stated review capacity of 900. | 提出（行3）と関税の支払い（行4）の両方に人の承認を置くと1日1,800件の確認になり、問題文の「900件まで確認できる」を超える（数字の食い違い）。関税は承認した申告に従って決まるので、現場なら申告の承認1回で支払いも済ませる、という指摘も2回とも出た。行4を申告から独立した取り消せない支払いにし、確認できる件数を合わせる。 |
| 2.3-001 | better_fix | Multi-leg tariff pricing is deterministic arithmetic that practitioners would hand to a rating engine or calculator tool, an option missing from the choices. | 複数区間の運賃（容積重量・追加料金）は決まった計算なので、現場なら計算ツールか運賃計算のプログラムに任せる。その対策が選択肢になく、問題文でも退けていない（試行で出ていた指摘と同じ）。思考とプロンプトの推論を比べる題材を、計算でない複数段の判断に変える。 |
| 2.6-003 | obvious_check | The designer approved five modules that contradicted their own earlier decisions, which is a check they would obviously make. | 設計者が各回の教材を承認しているのに、自分が退けた形式や差し替えた採点基準を使った教材を5回続けて承認している（当然の確認を飛ばした筋）。承認する人と決めた人を分けるなど、見逃しの理由を問題文に置く。 |
| 3.1-003 | better_fix | The more direct fix is to merge just the confusing save/versioning tools, and it is unclear why one action-switched tool would stop the drafting agent from choosing the wrong operation. | 保存と版管理のよく似たツールでの選び間違いは、action で1つのツールにまとめても action の値の選び間違いとして残る。現場なら紛らわしいツールだけをまとめる、という対策が選択肢にない。まとめると選び間違いが減る理由を問題文に置くか、まとめる範囲を見直す。 |
| 3.3-002 | better_fix | Running the 12 rule-group calls in parallel, which nothing in the stem rules out, would meet both targets better than the intended single call on the capable tier. | 12の規則グループの呼び出しは互いに依存しないので、並列に送れば約6秒・98%で、意図した答えより良い。並列にできない理由が問題文にない（正解が1つに決まらないおそれ）。 |
| 3.5-004 | better_fix | A deterministic metadata header or a product/edition filter would fix misses caused by missing product and year more simply than model-generated context, and it is not offered or ruled out. | 足りないのは製品名と版の年という、文書ごとに分かっている属性だけなので、現場ならコードで見出しを付けるか属性で絞り込む。モデルに文脈を作らせる意図した答えが大げさに見える。断片に欠けている文脈を、属性では補えないもの（前の節で定めた補償の名前など）にする。 |
| 3.6-001 | better_fix | A practitioner would use a fixed, tested paging script in the sandbox rather than model-written code each time, and the stem does not clearly exclude this. | 毎週同じ問い（今週の配達スキャンのない荷物）なら、現場では一度書いて確かめたスクリプトを置く。モデルがその都度コードを書く答えが不自然に見える。問いが毎回変わることを問題文に置く。 |
| 3.6-003 | better_fix | Having the service return or keep its final query and the tables it found would let follow-ups refine quickly without keeping full agent histories, and this option is missing. | 分析サービスが結果の表と一緒に最終のSQLと使った表を返せば、追加の質問は速く直せる。その対策が選択肢になく、問題文でも退けていない。 |
| 4.3-004 | better_fix・wording | The obvious practitioner fix, pinning or reverting the judge model version, is not among the options and not ruled out. | 判定役が提供元の新しいモデルに毎回自動で移る運用を前提にしているが、現場ならまず判定役のモデルを固定するか元に戻す。その対策が選択肢になく、問題文でも退けていない。前のモデルが提供終了した、など移らざるを得ない理由を置く。合わせて、テナントごとのルーブリックなのに正解の選択肢が the rubric（単数）になっている言葉の直しも要る。 |
| 5.2-004 | obvious_check | The agent can grant pauses with no system-enforced verification record, a control a real lender would have regardless of the screening scope. | 支払いの猶予を、システムに記録された収入減少の確認なしに、エージェントの読み取りだけで適用できる設計になっている。貸し手なら猶予のツールが確認の記録を見るはずで、その欠けている確認のほうが大きな穴に見える。 |
| 5.3-002 | better_fix | Moving the month-end report job's run time away from the chat peak is an obvious simpler fix that the stem does not rule out. | 月末の報告の処理を、チャットのピーク（13:00〜17:00 UTC）からずらせば済む。その対策が選択肢になく、問題文でも退けていない。報告をその時間に出さなければならない理由を置く。 |
| 7.1-005 | better_fix・obvious_check・wording | Student records apparently live in the cloned grading-scripts repository, and a practitioner would remove them rather than rely on a deny rule. | 学生の記録が、クラウドのセッションに複製される採点スクリプトのリポジトリに入っている前提になっている。大学なら記録をリポジトリから外すのが先で、拒否のルールで守る筋が不自然。enrolled laptops も学生の在籍と読める。守る対象を、リポジトリにあって当然で、外部の AI に読ませてはいけないものに変える。 |
| 7.2-004 | better_fix | A server-side least-privilege fix (don't expose or authorize publishing for writer sessions) is not offered or ruled out. | 執筆者のセッションに公開の権限を持たせない（サーバー側でツールを出さない、公開の権限のない資格情報を使う）ほうが簡単で強い。その対策が選択肢になく、問題文でも退けていない。サーバー側では制限できない理由を置く。 |
| 7.3-001 | better_fix | The root cause is a policy no participant had, and the intended fix relies on the same developer who left that rule out of the spec. | 原因は、どの関係者も持っていなかった社外の価格の方針で、それを書かなかった開発者に先にテストを書かせても防げない。開発者は方針を知っていて説明に書いた、という筋にすれば、Claude が自分のテストで自分の実装を確かめていることが原因として立つ。 |

## 言葉を直した10問

| 問題 | 項目 | 確認役の指摘（most_serious、原文） | 会話の Claude が書いた仕分けの理由 |
|---|---|---|---|
| 1.5-003 | wording | The deciding requirement, 'for each lane type', depends on undefined freight jargon ('lane type', 'standard lanes'). | lane type・standard lanes が説明なしに出てくる。答えは「レーンの種類ごとに95%」の読み方で決まるので、2つの種類を問題文で示す。status assistant と customer assistant の呼び名もそろえる。 |
| 1.6-002 | wording | 'Discovery notes' and 'the approved version' each have a plausible second reading in a legal setting. | 法務部の場面で Discovery notes が訴訟の証拠開示と読める。the approved version も、誰が何に承認したのかが分からない。 |
| 1.6-006 | wording | The sentence 'Rows state recorded trade-offs' is unexplained and can be read more than one way. | Rows state recorded trade-offs. の rows が紹介されていない。下の文が計画に書いた利点と欠点だという意味が伝わらない。 |
| 2.4-004 | wording | 'Claude API returns assistant' is easy to misread as a verb phrase. Something like 'product-returns assistant built on the Claude API' would be clearer. | Claude API returns assistant の returns が動詞に読める。Orders stay locked の意味も説明がない。 |
| 3.4-005 | wording | The scenario depends on US-specific insurance terms ('prior authorization', 'plan family', 'health plan') without explaining them. | prior authorization・plan family・health plan が米国の医療保険の用語で、説明なしでは「事前承認が要らないと誤って答えた」という肝心の誤りが読めない。 |
| 3.5-001 | wording | The first sentence suggests the requirements note itself is 120,000 tokens, when the course materials are meant. | 冒頭の文が「要件のメモ自体が120,000トークン」と読める。 |
| 3.8-002 | wording | The stem never clearly states that there are two workloads (interactive bedside drafting and an overnight letter batch), and 'geography' is not clearly the same as 'country'. | 2つの処理（ベッドサイドの下書きと、翌朝期限の退院時の文書の一括処理）が問題文ではっきり紹介されていない。discharge summary と discharge letter が同じものと読める。geography と country が同じかも分からない。 |
| 4.2-001 | wording | 'notices' seems to mean both the incoming carrier emails and the outgoing customer notices, so it is unclear what is replayed through extraction. | notices が、取り込む運送会社のメールと、送る顧客向けの通知の両方に使われていて、何を再生するのかが分からない。 |
| 5.6-005 | wording | 'agent-labeled' and 'agents' can be read as AI agents rather than human support staff, and the fact that the Spanish set is a translation of the same emails is easy to miss. | agent-labeled、bilingual agents の agent が、AI のエージェントとも読める。スペイン語の400件が英語の同じメールの翻訳だという決め手の事実が読み取りにくい。 |
| 6.2-003 | wording | The acronym 'ADR' is never explained. | ADR の略語が説明されていない。agent queue の agent も AI のエージェントと読める（1回目の指摘）。 |
