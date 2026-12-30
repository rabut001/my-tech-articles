# 問題の、直す前と直した後

英文と和訳。「直す前」の和訳は、ユーザーが確認したときに見ていた確認用の訳（リポジトリには入っていない）。直した後の和訳は、公開中のデータのもの。

**問題はすべて自作の練習問題で、本物の試験問題ではない。** 元は公開リポジトリ [rabut001/claude-code-training](https://github.com/rabut001/claude-code-training)（MIT License）にある。各版の見出しの下のリンクが、その版のデータ。

## 1.1-001

見逃していたもの。ユーザーは 12/14 に OK にしていた。

### 1.1-001：直す前（ユーザーが OK にした版）

[`a11125b4`](https://github.com/rabut001/claude-code-training/blob/a11125b4/data/questions/ccar-p-2612/d1/ccarp2612-og-1.1-001.json)

**和訳**

> 通関業者が1日900件の申告を処理しています。「Claude」は人の介入なしに Claude が行うこと、「Human」は Claude の準備なしに人が行うこと、「Claude with human approval」は Claude が準備した作業を、効力を持つ前に人が承認することです。申告は提出までは編集できます。追跡ページはいつでも訂正できます。各申告の提出には、資格を持つ通関士の署名が必要です。関税の支払いは取り消せません。スタッフは1日900件をレビューすることはできますが、準備することはできません。過去の誤りを税関に報告するかどうかは、方針により、準備された推奨案なしに、コンプライアンス部長自身の分析で決める必要があります。各作業について、誰が行うべきかを選んでください。

| | 作業 | 意図した答え |
|---|---|---|
| a | 各インボイスの行の品名・数量・価額を抽出して、輸入申告の下書きに入れる | Claude（人の介入なし） |
| b | 税関が貨物の許可を通知したら、顧客向けの追跡ページを更新する | Claude（人の介入なし） |
| c | 貨物を引き取れるように、完成した各輸入申告を税関に提出する | Claude（人の承認つき） |
| d | 提出した各申告の関税を、顧客の預託口座から支払う | Claude（人の承認つき） |
| e | 過去の関税分類の誤りを税関に報告するかどうかを決める | 人（Claude の準備なし） |

**英文**

> A customs brokerage processes 900 entries daily. Claude acts without human intervention; Human works without Claude's preparation; Claude with human approval prepares work that a person approves before it takes effect. Entries remain editable until filing. Tracking pages are correctable anytime. Each filing needs a licensed broker's signature. Duty payments cannot be recalled. Staff can review, but cannot prepare, 900 items daily. Policy requires the compliance director's own analysis, without a prepared recommendation, to decide whether to report past errors to customs. For each task, select who should perform it.

| | Task | Intended answer |
|---|---|---|
| a | Extract each invoice line's description, quantity, and value into the draft import entry. | Claude |
| b | Update the client tracking page when customs reports that a shipment has been released. | Claude |
| c | File each completed import entry with customs so the goods can be released. | Claude with human approval |
| d | Pay the duty on each filed entry from the client's deposit account. | Claude with human approval |
| e | Decide whether to report a past tariff misclassification to customs. | Human |

### 1.1-001：直した後（公開中）

[`22fb65aa`](https://github.com/rabut001/claude-code-training/blob/22fb65aa/data/questions/ccar-p-2612/d1/ccarp2612-og-1.1-001.json)

**和訳**

> ある通関業者は、毎日900件の輸入申告（エントリー）を提出し、運送会社から請求される保管料を約200件支払います。「Claude」は人の介入なしに Claude が処理すること、「人」は Claude の準備なしに人が作業すること、「Claude（人の承認あり）」は Claude が準備した作業を、効力が生じる前に人が承認することです。申告は提出するまで編集できます。追跡ページはいつでも訂正できます。各申告の提出には、資格を持つ通関士の署名が必要です。支払いは取り消せません。職員は1日1,200件を確認することはできますが、同じ件数を自分たちで準備することはできません。方針により、過去の誤りを税関に報告するかどうかは、用意された推奨案を使わずに、コンプライアンス責任者が自ら分析して決める必要があります。それぞれの作業について、担当を選んでください。

| | 作業 | 意図した答え |
|---|---|---|
| a | 請求書の明細ごとに品名、数量、価格を取り出し、輸入申告の下書きに記入する | Claude |
| b | 税関から貨物の輸入が許可されたと連絡があったときに、顧客向けの追跡ページを更新する | Claude |
| c | 貨物の輸入が許可されるように、完成した各輸入申告を税関に提出する | Claude（人の承認あり） |
| d | 顧客が通関業者に預けた資金から、各運送会社の保管料を支払う | Claude（人の承認あり） |
| e | 過去の関税分類の誤りを税関に報告するかどうかを決める | 人 |

**英文**

> A customs brokerage files 900 import declarations (entries) and pays about 200 storage charges billed by carriers daily. Claude acts without human intervention; Human works without Claude's preparation; Claude with human approval prepares work that a person approves before it takes effect. Declarations remain editable until filing. Tracking pages are correctable anytime. Each filing needs a licensed customs broker's signature. Payments cannot be recalled. Staff can review, but cannot prepare, 1,200 items daily. Policy requires the compliance director's own analysis, without a prepared recommendation, to decide whether to report past errors to customs. For each task, select who should perform it.

| | Task | Intended answer |
|---|---|---|
| a | Extract each invoice line's description, quantity, and value into the draft import declaration. | Claude |
| b | Update the client tracking page when customs reports that a shipment has been released. | Claude |
| c | File each completed import declaration with customs so the goods can be released. | Claude with human approval |
| d | Pay each carrier's storage charge from funds the client has deposited with the brokerage. | Claude with human approval |
| e | Decide whether to report a past tariff misclassification to customs. | Human |

## 2.2-002

ユーザーの指摘と、確認役の指摘がいちばんよく重なった問題。

### 2.2-002：最初の版（変更要求）

[`47733536`](https://github.com/rabut001/claude-code-training/blob/47733536/data/questions/ccar-p-2612/d2/ccarp2612-og-2.2-002.json)

**和訳**

> ある SRE チームのアシスタントは変更要求を起草します。システムプロンプトは、サービス、変更の時間枠、リスクの水準、ロールバック計画を必須としており、指示は `Produce a complete change request from the engineer's message.`（エンジニアのメッセージから完全な変更要求を作る）です。300件の要求のログ：必要なものがそろった210件のメッセージは1回のやり取りで下書きになり、レイアウトは変更審査会（board）に承認されました。足りないものがある90件のうち、58件はアシスタントが補った値（`window: Sat 02:00` など）で下書きになり、審査会は値の誤りで31件を却下しました。残りの32件では、アシスタントがエンジニアに質問を返しました。エンジニアは時間枠とロールバック計画をサービスごとに決めており、チーム共通の既定値はありません。そろったメッセージは、引き続き質問なしで下書きにする必要があります。成功している要求を遅くせずに、これらの失敗を最もよく直すシステムプロンプトの改訂はどれですか？

- **a. 必須の項目が足りなければエンジニアに尋ね、そろってから下書きにする。そろったメッセージはそのまま下書きにする。足りないメッセージでやり取りが1回増えることは受け入れる（正解）**
- b. 各変更要求を起草する前に4つの項目すべてをエンジニアに確認し、確認した値を使う。すべての要求で確認のやり取りが1回増えることは受け入れる
- c. 足りない時間枠とロールバック計画をチームの標準の値で埋め、その項目に「仮定」の印をつける。印をつけた値を審査会が1つずつ確かめることは受け入れる
- d. 4つの項目を決まった順に並べ、項目ごとに語数の上限を設けた固定のレイアウトを指定する。要求の自由記述が減ることは受け入れる

**英文**

> An SRE team's assistant drafts change requests. Its system prompt requires service, change window, risk level, and rollback plan: `Produce a complete change request from the engineer's message.` Logs for 300 requests: 210 complete messages yielded drafts in one turn, with board-approved layouts. Of 90 incomplete messages, 58 yielded drafts with assistant-supplied values such as `window: Sat 02:00`; the board rejected 31 for incorrect values. The remaining 32 prompted questions. Engineers set windows and rollback plans per service; no team-wide defaults exist. Complete messages must still be drafted without questions. Which system prompt revision best corrects these failures without slowing successful requests?

- **a. Ask the engineer for any missing required fields and draft once they arrive, drafting complete messages directly; accept another turn for incomplete messages.（正解）**
- b. Confirm all four fields with the engineer before drafting each change request, then use the confirmed values; accept a confirmation turn on every request.
- c. Fill missing windows and rollback plans with the team's standard values, marking those entries as assumed; accept board review of each labelled value.
- d. Specify a fixed layout with the four fields in a set order and a word limit per field; accept less free text in requests.

### 2.2-002：2つ目の版（売上の分析）。ユーザーは OK にしたが、確認役が指摘した

[`ff94e537`](https://github.com/rabut001/claude-code-training/blob/ff94e537/data/questions/ccar-p-2612/d2/ccarp2612-og-2.2-002.json)

**和訳**

> 社内の売上分析アシスタントのチャットのプロンプトには `Answer employees' sales questions from the sales database.`（売上データベースから社員の売上の質問に答える）とあります。プロンプトは、会計年度（4月始まり）の四半期と暦年の四半期を定義しています。財務部は会計年度を、営業部とマーケティング部は暦年を使い、全社共通の決まりはありません。返信には四半期の名前と数字だけが出ます。月次のログ：はっきりした質問700件（数え方や日付が書いてある、または四半期や年に触れない）は、1回のやり取りで正しく答えました。300件は、数え方を書かずに四半期や年を挙げていました。アシスタントは180件にそのまま答え（70件は、意図と逆の数え方としては正しい数字）、120件ではどちらの数え方かを社員に尋ねました。以前、`If a question is unclear, ask before answering.`（質問がはっきりしなければ、答える前に尋ねる）を試したところ、はっきりした質問140件でも尋ねました。はっきりした質問を遅らせずにこれを直す改訂はどれですか？

- **a. 質問が会計年度か暦年かを書かずに四半期や年を挙げているときは、どちらの意味かを社員に尋ね、ほかの質問にはそのまま答える。それらの質問でやり取りが1回増えることは受け入れる（正解）**
- b. アシスタントがはっきりしないと考える質問には、答える前に社員に確認を求める。この指示のもとでアシスタントが曖昧と判断した質問でやり取りが1回増えることは受け入れる
- c. すべての売上の質問に会計年度の四半期を使い、財務部の報告の基準を部署をまたいで当てはめる。営業部とマーケティング部が結果を暦年の報告期間に換算することは受け入れる
- d. 会計年度と暦年の四半期の定義を、両方の数え方で各四半期の月を並べて詳しくする。すべての要求でシステムプロンプトが長くなることは受け入れる

**英文**

> An internal sales analytics assistant's chat prompt says `Answer employees' sales questions from the sales database.` It defines fiscal (year starts April) and calendar quarters. Finance uses fiscal; sales and marketing use calendar; neither is universal. Replies show only quarter labels and figures. Monthly logs: 700 clear questions (basis or dates given, or no quarter or year) answered correctly in one turn; 300 named quarters or years without a basis. The assistant answered 180 (70 correct figures for the unintended basis), asking employees which basis on 120. Previously, `If a question is unclear, ask before answering.` also triggered on 140 clear questions. Which revision fixes this without delaying clear questions?

- **a. When a question names a quarter or year without specifying fiscal or calendar, ask the employee which is meant; answer other questions directly; accept another turn for those questions.（正解）**
- b. Ask the employee for clarification before answering any question the assistant considers unclear; accept another turn on questions judged ambiguous by the assistant under this instruction.
- c. Use fiscal quarters for every sales question, applying finance's reporting basis across departments; accept that sales and marketing convert the results to their calendar reporting periods.
- d. Expand the definitions of fiscal and calendar quarters by listing the months in each quarter under both systems; accept a longer system prompt for every request.

### 2.2-002：最終の版（会議の予定。公開中）

[`22fb65aa`](https://github.com/rabut001/claude-code-training/blob/22fb65aa/data/questions/ccar-p-2612/d2/ccarp2612-og-2.2-002.json)

**和訳**

> ある社内の予定調整アシスタントのチャット用プロンプトには、`Reschedule meetings as employees request, using the calendar tool.` と書かれています。会議を移動すると、すぐに全出席者にメールが届きます。1か月分のログでは、700件の依頼は該当する会議がちょうど1つで、1ターンで正しく移動されました。300件は、同じチームとの週次会議が2つある場合など、該当する会議が複数ありました。そのうち180件ではアシスタントが1つを選んで移動し、70件は誤った会議を移動していました。残る120件では、どの会議かを尋ねました。以前、`If a request is unclear, ask before acting.` を加えたプロンプトでは、該当する会議が1つの依頼でも、140件で質問していました。該当する会議が1つの依頼を遅らせずに、この問題を直す修正はどれですか？

- **a. 該当する会議が複数あるときは一覧を示してどれを移動するか尋ね、1つだけのときはそのまま移動する。該当が複数ある依頼ではターンが1つ増えることを受け入れる（正解）**
- b. アシスタントが依頼を不明確だと考えたときは、実行する前に従業員に確認を求める。この指示のもとで曖昧だと判断した依頼ではターンが1つ増えることを受け入れる
- c. 該当する会議が複数あるときは、通常の意図とみなして直近の会議を移動する。それでも残る誤った移動は、従業員が後でカレンダーから直すことを受け入れる
- d. システムプロンプトで、カレンダーツールの検索パラメーターと結果のフィールドの説明を詳しくする。予定調整のすべての依頼で、その詳細をプロンプトに含めることを受け入れる

**英文**

> An internal scheduling assistant's chat prompt says `Reschedule meetings as employees request, using the calendar tool.` Moving a meeting immediately emails every attendee. Monthly logs: 700 requests matched exactly one meeting and were moved correctly in one turn; 300 matched several, such as two weekly meetings with the same team. On 180 of those, the assistant picked one and moved it, the wrong one 70 times; on 120, it asked which meeting. An earlier prompt that added `If a request is unclear, ask before acting.` made the assistant ask on 140 single-match requests too. Which revision fixes this without delaying single-match requests?

- **a. When several meetings match, list them and ask which to move; move single matches directly; accept an extra turn for requests with several matches.（正解）**
- b. Ask the employee to clarify before acting whenever the assistant considers a request unclear; accept an extra turn for requests it judges ambiguous under this instruction.
- c. When several meetings match, move the next upcoming meeting as the usual intent; accept that employees correct any remaining wrong moves through the calendar afterward.
- d. Expand the system prompt's description of the calendar tool's search parameters and result fields; accept including those details in the prompt on every scheduling request.

## 5.4-001

確認役が1回目は見逃し、聞き方を変えた2回目で見つけた問題。

### 5.4-001：直す前

[`d61587df`](https://github.com/rabut001/claude-code-training/blob/d61587df/data/questions/ccar-p-2612/d5/ccarp2612-og-5.4-001.json)

**和訳**

> ある食料品チェーンの補充エージェントは、600店の1日5,000件の発注について、数量を決めて発注のツールを呼びます。生鮮品は、仕入れ先の18時の締め切りまでは無料で取り消せます。店の過去4週間の平均の3倍を超える発注は、仕入れ先に届く前に人の承認が必要です。免許のない店には、エージェントの提案にかかわらず、酒類を届けてはいけません。その基準を超える発注は1日20件で、ほとんどは地域の催しのためです。仕入れ先との契約に署名できるのは本部のカテゴリーバイヤーだけで、1日にレビューできるのは60件です。地域の催しを知っているのは、各店の店長だけです。発注サービスのコードのゲートは、決まったルールを当てはめ、承認待ちの発注を止めます。取り消せる発注は流し続ける必要があります。各作業について、誰が行うべきかを選んでください。

| | 作業 | 意図した答え |
|---|---|---|
| a | 締め切りの前に、各店の毎日の生鮮品の発注を仕入れ先に出す | 補充エージェント |
| b | 店の過去4週間の平均の3倍を超える発注を、人が承認するまで止める | 発注のゲート |
| c | ある店が町の収穫祭のために出し、止められた発注を承認する | 店長 |
| d | 新しいオリーブオイルの仕入れ先との、12か月のまとめ買いの契約に署名する | カテゴリーバイヤー |
| e | 酒類の免許を持たない店からの酒類の発注を拒否する | 発注のゲート |

**英文**

> A grocer's replenishment agent chooses quantities and calls the ordering tool for 5,000 daily orders across 600 stores. Perishables cancel free until suppliers' 18:00 cutoff. Orders exceeding 3× the store's four-week average require human approval before reaching suppliers; unlicensed stores must receive no alcohol, regardless of agent proposals. Twenty orders/day exceed that threshold, mostly for local events. Head-office category buyers alone sign supplier contracts and review 60 items/day. Each store's manager alone knows its local events. The ordering service's code gate applies fixed rules and holds orders for approval. Cancellable orders must keep flowing. For each task, select who should perform it.

| | Task | Intended answer |
|---|---|---|
| a | Place each store's daily perishable order with its supplier before the cutoff. | Replenishment agent |
| b | Hold each order exceeding three times the store's four-week average until a person approves it. | Order gate |
| c | Approve a held order that a store placed for its town's harvest festival. | Store manager |
| d | Sign a twelve-month bulk-buy commitment with a new olive-oil supplier. | Category buyer |
| e | Refuse any alcohol order from a store that holds no alcohol licence. | Order gate |

### 5.4-001：直した後（公開中）

[`22fb65aa`](https://github.com/rabut001/claude-code-training/blob/22fb65aa/data/questions/ccar-p-2612/d5/ccarp2612-og-5.4-001.json)

**和訳**

> あるスーパーマーケットチェーンの補充エージェントは、600店舗の1日5,000件の発注について、在庫量をもとに発注数量を決め、天気予報や地域のイベントに合わせて調整します。生鮮品の発注は、仕入れ先の締め切りである18:00までは無料で取り消せます。その店舗の過去4週間の平均の3倍を超える発注は、エージェントの提案内容にかかわらず、仕入れ先に届く前に人の承認を得なければなりません。3倍を超える発注は1日約20件で、その大半は地域のイベントに合わせて数量を増やしたものです。仕入れ先との契約に署名できるのは本部のカテゴリーバイヤーだけで、バイヤーが確認できるのは1日60件です。イベントでその店舗にどれくらい客が集まるかを知っているのは、各店舗の店長だけです。発注サービスに組み込まれたコードのゲートが、承認されるまで発注を保留します。それぞれの作業について、担当を選んでください。

| | 作業 | 意図した答え |
|---|---|---|
| a | 締め切り前に、各店舗の毎日の生鮮品の発注を仕入れ先に出す | 補充エージェント |
| b | その店舗の過去4週間の平均の3倍を超える発注を、人が承認するまで保留する | 発注ゲート |
| c | 店舗の近くで開かれる収穫祭に合わせてエージェントが数量を増やし、保留された発注を承認する | 店長 |
| d | オリーブオイルの新しい仕入れ先と、12か月間の大口購入契約に署名する | カテゴリーバイヤー |

**英文**

> A grocer's replenishment agent sets quantities for 5,000 daily orders across 600 stores from stock levels, adjusting them for weather forecasts and local events. Perishables cancel free until suppliers' 18:00 cutoff. Orders over 3× a store's four-week average must get human approval before reaching suppliers, whatever the agent proposes. About 20 orders daily exceed 3×, mostly raised for local events. Only head-office category buyers sign supplier contracts; they review 60 items/day. Only each store's manager knows how much an event draws its customers. A code gate in the ordering service holds orders for approval. For each task, select who should perform it.

| | Task | Intended answer |
|---|---|---|
| a | Place each store's daily perishable order with its supplier before the cutoff. | Replenishment agent |
| b | Hold each order exceeding three times the store's four-week average until a person approves it. | Order gate |
| c | Approve a held order the agent raised for a harvest festival near the store. | Store manager |
| d | Sign a twelve-month bulk-buy commitment with a new olive-oil supplier. | Category buyer |

## 2.3-001

言葉を直して OK にしたあと、確認役が別の無理を見つけた問題。

### 2.3-001：最初の版

[`834951fa`](https://github.com/rabut001/claude-code-training/blob/834951fa/data/questions/ccar-p-2612/d2/ccarp2612-og-2.3-001.json)

**和訳**

> ある貨物フォワーダーの、運賃表にもとづく見積もりアシスタントが扱う要求は、80%が単一区間の参照（正答率99%）、20%が区間の組み合わせ（combined-leg）・容積重量・追加料金を含む計算（正答率81%）です。チームは、combined の正答率95%以上と、思考を含めた1要求あたりの平均出力400トークン以下を求めています。モデルはネイティブの思考（native thinking）に対応していますが、チームはオフにしています。設計記録の案は、見積もりの前に料金を段階的に書き出させ、届ける前にそれを取り除くことを提案しています。試験の結果（combined の正答率／平均出力トークン）：案は97%／610、プロンプトはそのままでネイティブの思考をオンにすると96%／290、見積もりの作業例を3つ入れると88%／125。単一区間の正答率は、どれでも99%のままでした。両方の要件を満たすために、アーキテクトは記録をどう直すか、または承認すべきですか？

- **a. 料金を段階的に書き出させる指示の代わりに、ネイティブの思考をオンにするよう記録を直す。出力トークン数が要求ごとに変わることは受け入れる（正解）**
- b. 記録を案のとおりに承認し、荷主が見積もりを受け取る前に書き出した料金を取り除く。すべての要求で応答が長くなることは受け入れる
- c. 指示を、方法と答えを示す見積もりの作業例いくつかに置き換えるよう記録を直す。すべての要求でプロンプトが長くなることは受け入れる
- d. 記録を承認し、運賃表と指示を再利用できるプロンプトの先頭部分としてキャッシュする。キャッシュした内容の有効期間を管理することは受け入れる

**英文**

> A freight forwarder's tariff-based quote assistant handles 80% single-lane lookups (99% correct) and 20% combined-leg, dimensional-weight, surcharge calculations (81%). The team requires combined accuracy of at least 95% and average output of at most 400 tokens/request, including thinking. Its model supports native thinking, which the team has off. A draft decision record proposes written step-by-step charges before quotes, stripped before delivery. Trials report combined accuracy/average output tokens: draft 97%/610; native thinking, unchanged prompt 96%/290; three worked quotes 88%/125. Single-lane accuracy remained 99% throughout. How should the architect revise or approve the record to meet both requirements?

- **a. Revise the record to turn on native thinking instead of instructing written step-by-step charges; accept output tokens that vary between requests.（正解）**
- b. Approve the record as drafted, removing the written charges before shippers receive their quotes; accept longer responses on every request.
- c. Revise the record to replace the instruction with a few worked quotes showing method and answer; accept a longer prompt on every request.
- d. Approve the record and cache the tariff and instructions as a reusable prompt prefix; accept managing the lifetime of the cached content.

### 2.3-001：言葉を直した版（ユーザーが OK）

[`5676da51`](https://github.com/rabut001/claude-code-training/blob/5676da51/data/questions/ccar-p-2612/d2/ccarp2612-og-2.3-001.json)

**和訳**

> ある貨物フォワーダーの、運賃表にもとづく見積もりアシスタントが扱う要求は、80%が単一区間の参照（正答率99%）、20%が区間・容積重量・追加料金を組み合わせる複数区間（multi-leg）の見積もり（正答率81%）です。チームは、複数区間の見積もりの95%以上が正しいことと、思考を含めて、すべての要求を通じた1要求あたりの平均出力が400トークン以下であることを求めています。モデルはネイティブの思考（native thinking）に対応していますが、チームはオフにしています。設計記録の案は、見積もりの前に料金を段階的に書き出させ、届ける前にそれを取り除くことを提案しています。試行の結果（複数区間の正答率／平均出力トークン）：案は97%／610、プロンプトはそのままでネイティブの思考をオンにすると96%／290、見積もりの作業例を3つ入れると88%／125。単一区間の正答率は、どれでも99%のままでした。両方の要件を満たすために、アーキテクトは記録をどう直すか、または承認すべきですか？

- **a. 料金を段階的に書き出させる指示の代わりに、ネイティブの思考をオンにするよう記録を直す。出力トークン数が要求ごとに変わることは受け入れる（正解）**
- b. 記録を案のとおりに承認し、荷主が見積もりを受け取る前に書き出した料金を取り除く。すべての要求で応答が長くなることは受け入れる
- c. 指示を、方法と答えを示す見積もりの作業例いくつかに置き換えるよう記録を直す。すべての要求でプロンプトが長くなることは受け入れる
- d. 記録を承認し、運賃表と指示を再利用できるプロンプトの先頭部分としてキャッシュする。キャッシュした内容の有効期間を管理することは受け入れる

**英文**

> A freight forwarder's tariff-based quote assistant handles 80% single-lane lookups (99% correct) and 20% multi-leg quotes combining legs, dimensional weight, and surcharges (81% correct). The team requires at least 95% of multi-leg quotes correct and average output of at most 400 tokens per request across all requests, including thinking. Its model supports native thinking, which the team has off. A draft decision record proposes written step-by-step charges before quotes, stripped before delivery. Trials report multi-leg accuracy/average output tokens: draft 97%/610; native thinking, unchanged prompt 96%/290; three worked quotes 88%/125. Single-lane accuracy remained 99% throughout. How should the architect revise or approve the record to meet both requirements?

- **a. Revise the record to turn on native thinking instead of instructing written step-by-step charges; accept output tokens that vary between requests.（正解）**
- b. Approve the record as drafted, removing the written charges before shippers receive their quotes; accept longer responses on every request.
- c. Revise the record to replace the instruction with a few worked quotes showing method and answer; accept a longer prompt on every request.
- d. Approve the record and cache the tariff and instructions as a reusable prompt prefix; accept managing the lifetime of the cached content.

### 2.3-001：題材を変えた最終の版（公開中）

[`22fb65aa`](https://github.com/rabut001/claude-code-training/blob/22fb65aa/data/questions/ccar-p-2612/d2/ccarp2612-og-2.3-001.json)

**和訳**

> ある旅行保険会社の約款アシスタントは、コールセンターの担当者からの質問に答えます。質問の80%は1つの条項を調べるもの（正答率99%）、20%は免責事由、例外、旅行の内容が組み合わさる複数条項の質問（正答率81%）です。チームの要件は、複数条項の質問の正答率が95%以上であることと、全リクエストでの1リクエストあたりの平均出力が、思考を含めて400トークン以下であることです。使っているモデルは組み込みの思考機能に対応していますが、チームはこれを無効にしています。決定記録の草案では、回答の前に条項の分析を段階的に書き出させ、届ける前にそれを取り除くことを提案しています。試行で測定した複数条項の正答率と全リクエストの平均出力トークン数は、草案が97%／610、プロンプトを変えずに組み込みの思考機能を使うと96%／290、解答例を3つ示すと88%／125でした。1つの条項を調べる質問の正答率は、どの場合も99%のままでした。アーキテクトは、両方の要件を満たすために、この記録をどう修正または承認すべきですか？

- **a. 条項の分析を段階的に書き出させる指示の代わりに、組み込みの思考機能を有効にするよう記録を修正する。出力トークン数がリクエストごとに変わることを受け入れる（正解）**
- b. 書き出した分析を担当者が回答を受け取る前に取り除く形で、記録を草案のまま承認する。すべてのリクエストで応答が長くなることを受け入れる
- c. 指示を、解き方と結論を示す少数の解答例に置き換えるよう記録を修正する。すべてのリクエストでプロンプトが長くなることを受け入れる
- d. 記録を承認し、約款の文面と指示を再利用できるプロンプトのプレフィックスとしてキャッシュする。キャッシュした内容の有効期間を管理することを受け入れる

**英文**

> A travel insurer's policy assistant answers call-center staff: 80% single-clause lookups (99% correct) and 20% multi-clause questions where exclusions, exceptions, and trip details combine (81% correct). The team requires at least 95% of multi-clause questions correct and average output of at most 400 tokens per request across all requests, including thinking. Its model supports native thinking, which the team has off. A draft decision record proposes written step-by-step clause analysis before answers, stripped before delivery. Trials report multi-clause accuracy and average output tokens across all requests: draft 97%/610; native thinking, unchanged prompt 96%/290; three worked answers 88%/125. Single-clause accuracy remained 99% throughout. How should the architect revise or approve the record to meet both requirements?

- **a. Revise the record to turn on native thinking instead of instructing written step-by-step clause analysis; accept output tokens that vary between requests.（正解）**
- b. Approve the record as drafted, removing the written analysis before staff receive their answers; accept longer responses on every request.
- c. Revise the record to replace the instruction with a few worked answers showing method and conclusion; accept a longer prompt on every request.
- d. Approve the record and cache the policy wording and instructions as a reusable prompt prefix; accept managing the lifetime of the cached content.

## 1.3-002

ユーザーは指摘したが、確認役は2回とも見逃した問題。

### 1.3-002：直す前

[`83b60e25`](https://github.com/rabut001/claude-code-training/blob/83b60e25/data/questions/ccar-p-2612/d1/ccarp2612-og-1.3-002.json)

**和訳**

> ある保険会社の要件メモは、毎月2万通の保険料の更新通知を送る6つの商品部門を対象にしています。どの通知にも、その商品と州についてコンプライアンス部門が定める開示文を載せる必要があり、送った通知は取り消せません。通知の作成に関わる変更は、使う前にすべてコンプライアンス部門の承認が必要です。各部門のエンジニアは、コンプライアンスのレビューなしに毎週自分たちのシステムを変えています。どの部門も、契約データと保険料の変更理由を送ることはできます。試行では、2つの部門の汎用エージェントが、400通のうち372通でコンプライアンス部門の開示の指示パッケージを読み込みました。残りの28通は、義務づけられた開示文が少なくとも1つ欠けていました。保険会社はどの設計を採るべきですか？

- **a. コンプライアンス部門が所有するサービスを動かす。承認済みの開示文はコードが差し込み、送る前に確かめる。Claude は説明文を書く。商品部門が自分の通知を変えるにはコンプライアンス部門の承認が要ることは受け入れる（正解）**
- b. 開示の指示とテンプレートを、コンプライアンス部門がレビューして版を管理するスキルとして公開する。通知のためにいつ読み込むかは各部門のエージェントが決める。版ごとに公開前のレビューとテストが要ることは受け入れる
- c. 各部門に、固定の通知作成ワークフローを所有させる。そのコードはコンプライアンス部門が承認した開示テンプレートの写しを使い、Claude は説明文を書く。コンプライアンス部門が改訂するたびに6つの写しを保守することは受け入れる
- d. コンプライアンス部門が所有するエージェントを動かす。エージェントは契約データを読み、コンプライアンスの規則から当てはまる開示文を選び、義務の段落をすべて入れる指示に従う。モデルが通知の作成を進めるぶん費用が高くなることは受け入れる

**英文**

> An insurer's requirements note covers six product lines sending 20,000 premium-renewal letters monthly. Every letter must carry compliance's disclosures for its product and state; sent letters cannot be recalled. Compliance must approve every change to letter production before use. Each line's engineers change their systems weekly without compliance review; each can send policy data and the premium-change reason. In a pilot, two lines' general-purpose agents loaded compliance's disclosure-instruction package for 372 of 400 letters; the other 28 lacked at least one mandated disclosure. Which design should the insurer adopt?

- **a. Run a service owned by compliance: code inserts approved disclosures and checks them before sending, while Claude writes the explanation; accept that product lines need compliance's approval to change their letters.（正解）**
- b. Publish disclosure instructions and templates as a skill compliance reviews and versions; each line's agent decides when to load it for letters, accepting review and testing of each version before release.
- c. Give each line ownership of a fixed letter workflow whose code uses copies of compliance's approved disclosure templates and Claude writes explanations; accept maintaining six template copies whenever compliance revises them.
- d. Run an agent owned by compliance that reads policy data, chooses applicable disclosures from compliance's rules, and follows instructions to include every mandated paragraph; accept the higher cost of model-directed letter production.

### 1.3-002：直した後（公開中）

[`22fb65aa`](https://github.com/rabut001/claude-code-training/blob/22fb65aa/data/questions/ccar-p-2612/d1/ccarp2612-og-1.3-002.json)

**和訳**

> ある保険会社の更新通知は、保険料の変更を説明し、商品と州ごとにコンプライアンス部門が承認した固定の開示文を必ず含める必要があります。送付済みの通知は回収できません。すべての通知は、保険契約データと変更理由を読み、説明を書き、開示文を加え、送るという同じ手順に従います。試作のエージェントは、自分で関連すると判断したときに開示の指示と文章を読み込みました。400件中372件では読み込みましたが、残りの28件には開示文がありませんでした。コンテキストに入っていた372件のうち9件でも、開示文が欠けていました。保険会社が通知の作成に使うべきアーキテクチャはどれですか？

- **a. 保険契約データを読み、Claudeが説明を書き、その後コードで承認済みの開示文を挿入・確認してから送る、固定の手順を作る。すべての通知が1つの固定経路を通ることを受け入れる（正解）**
- b. 開示の指示と文章をバージョン管理したスキルとして公開し、通知エージェントが必要なときに読み込む。利用可能にする前に、各バージョンをレビューし、テストすることを受け入れる
- c. 通知ごとにモデルを1回呼び出し、適用される開示文を検索してプロンプトに入れ、各段落を含めるようClaudeに指示する。通知ごとにプロンプトが長くなることを受け入れる
- d. 保険契約データの読み取り、開示ルールの検索、通知の執筆と送付のツールをエージェントに与え、自分で手順を選ばせる。作成する通知ごとの費用が高くなることを受け入れる

**英文**

> An insurer's renewal letters explain premium changes and must contain compliance's fixed, approved disclosure paragraphs for each product and state. Sent letters cannot be recalled. Every letter follows the same steps: read policy data and the change reason, write the explanation, add disclosures, send. A pilot agent loaded disclosure instructions and paragraphs when it judged them relevant, doing so for 372 of 400 letters; the other 28 lacked disclosures. Even with them in context, 9 of the 372 letters lacked a disclosure. Which architecture should the insurer use to produce the letters?

- **a. Build a fixed sequence: read policy data, have Claude write the explanation, then insert and check approved disclosures in code before sending; accept one fixed path for every letter.（正解）**
- b. Publish disclosure instructions and paragraphs as a versioned skill that the letter agent loads when needed; accept reviewing and testing each version before releasing it for use.
- c. Use one model call per letter, retrieving applicable disclosures into the prompt and instructing Claude to include each paragraph; accept a longer prompt on every letter.
- d. Give an agent tools to read policy data, find disclosure rules, write and send letters, choosing its own steps; accept higher cost for each letter it produces.

## 1.4-002

ユーザーは指摘したが、確認役は2回とも見逃した問題（言葉）。

### 1.4-002：直す前

[`fa024381`](https://github.com/rabut001/claude-code-training/blob/fa024381/data/questions/ccar-p-2612/d1/ccarp2612-og-1.4-002.json)

**和訳**

> ある診療所ネットワークの紹介状パケットのオーケストレーターは、3つのサブエージェントを同時に起動し、それぞれに紹介状の用紙を渡します。保険の確認役は、支払者（患者の保険会社）に問い合わせて、この診療所がその保険の提携先（ネットワーク内）か提携外（ネットワーク外）かを調べます。費用の見積もり役は、ネットワークの区分に応じて診療所の料金表を使います。予約役は空き枠を提示します。オーケストレーターはそれらの報告をまとめます。月次のトレースでは、2,800件のパケットのうち196件で自己負担額が誤っていました。196件のすべてで、確認役が保険会社に確かめたネットワークの区分は、紹介状の用紙に書かれたネットワークの区分と異なっていました。請求担当のスタッフは、確認役の区分のほうが正しいことを確かめました。費用の見積もりは、用紙に書かれた区分で料金表を引いた金額と一致していました。どのパケットにも、そのパケット自身の見積もり役の金額が入っています。最も可能性の高い根本原因は何ですか？

- **a. 費用の見積もりは保険の確認の結果を必要とするのに確認と並行して動くため、代わりに用紙のネットワークの区分を使っている（正解）**
- b. 見積もり役が古い料金表か価格の指示を使っているため、患者のネットワークの区分に誤った料金を当てはめている
- c. 保険の確認役が、患者のプランについての支払者の応答を読み違えるため、費用の見積もりに誤ったネットワークの区分を伝えている
- d. オーケストレーターが3つの報告をまとめるときに紹介状を取り違え、ある患者の費用を別の患者の保険の判定の横に置いている

**英文**

> A clinic network's referral-packet orchestrator starts three subagents together, each receiving the referral form. Coverage checks the payer for in-network or out-of-network status; cost estimates use the clinic's fee schedule by network status; scheduling offers slots. The orchestrator assembles their reports. Monthly traces show 2,800 packets, 196 with wrong out-of-pocket costs. In all 196, coverage's status differs from the form's, billing staff confirm coverage's status, and the cost estimate matches the schedule for the form's status. Each packet contains its own cost subagent's figure. What is the most likely root cause?

- **a. The cost estimate runs alongside the coverage check although it needs that check's result, so it uses the form's network status instead.（正解）**
- b. The cost subagent uses an outdated fee schedule or pricing instructions, so its calculations apply the wrong charges to the patient's network status.
- c. The coverage subagent misinterprets the payer's response for the patient's plan, so it reports the wrong network status for the cost estimate.
- d. The orchestrator confuses referrals while combining the three reports, so it places one patient's cost beside another patient's coverage decision in the packet.

### 1.4-002：直した後（公開中）

[`22fb65aa`](https://github.com/rabut001/claude-code-training/blob/22fb65aa/data/questions/ccar-p-2612/d1/ccarp2612-og-1.4-002.json)

**和訳**

> ある診療所グループの紹介資料をまとめるオーケストレーターは、3つのサブエージェントを同時に開始し、それぞれに紹介状を渡します。補償確認用サブエージェントは、患者の保険会社に、その診療所がプランの提携先（ネットワーク内で患者の負担が少ない）か、提携外（ネットワーク外）かを問い合わせます。費用見積もり用サブエージェントは、ネットワーク内か外かに応じた診療所の料金表を使い、予約用サブエージェントは空き枠を提示します。オーケストレーターが報告をまとめます。月次のトレースでは、2,800件の資料のうち196件で自己負担額が誤っていました。196件すべてで、補償確認用サブエージェントが保険会社から得たネットワーク内外の区分は紹介状の区分と異なり、請求部門の職員は補償確認用サブエージェントの区分が正しいと確認しました。各見積もりは、紹介状の区分に対応する料金表に一致しています。それぞれの資料には、その紹介の費用見積もり用サブエージェントが返した金額が入っています。最も可能性の高い根本原因はどれですか？

- **a. 費用見積もりは補償確認の結果が必要なのに並行して実行するため、代わりに紹介状に書かれたネットワーク内外の区分を使う（正解）**
- b. 費用見積もり用サブエージェントが、古い料金表や料金の指示を使うため、患者のネットワーク内外の区分に誤った料金を適用する
- c. 補償確認用サブエージェントが、患者のプランに対する保険会社の応答を誤解するため、費用見積もりに誤ったネットワーク内外の区分を報告する
- d. オーケストレーターが3つの報告をまとめる際に紹介を取り違えるため、ある患者の費用を、別の患者の補償判断と一緒に資料に入れる

**英文**

> A clinic network's referral-packet orchestrator starts three subagents together, each receiving the referral form. Coverage asks the patient's insurer whether the clinic is in the plan's network (lower patient costs) or out of network; cost estimates use the clinic's fee schedule by network status; scheduling offers slots. The orchestrator assembles their reports. Monthly traces show 2,800 packets, 196 with wrong out-of-pocket costs. In all 196, the network status that coverage obtained from the insurer differs from the status written on the referral form; billing staff confirm coverage's status, and each estimate matches the fee schedule for the form's status. Each packet contains its own cost subagent's figure. What is the most likely root cause?

- **a. The cost estimate runs alongside the coverage check although it needs that check's result, so it uses the form's network status instead.（正解）**
- b. The cost subagent uses an outdated fee schedule or pricing instructions, so its calculations apply the wrong charges to the patient's network status.
- c. The coverage subagent misinterprets the payer's response for the patient's plan, so it reports the wrong network status for the cost estimate.
- d. The orchestrator confuses referrals while combining the three reports, so it places one patient's cost beside another patient's coverage decision in the packet.
