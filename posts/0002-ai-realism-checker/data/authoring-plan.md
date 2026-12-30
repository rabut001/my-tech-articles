# 発注の問題（5.4-001）の、最初の計画書（抜粋）

AI（Claude Code）が、問題文を書く前に作った計画。2026-12-14 作成。英文の問題は、この計画をもとに Codex が書いた。

- 元は公開リポジトリの [ccarp2612-og-5.4-001.json](https://github.com/rabut001/claude-code-training/blob/1288a2a5/docs/ccar-p-2612/plan/d5/ccarp2612-og-5.4-001.json)（コミット [`1288a2a5`](https://github.com/rabut001/claude-code-training/commit/1288a2a5)、MIT License）。
- 記事の7章で使う項目だけを、原文のまま抜き出した。要点の日本語は、このファイルを作るときに付けた。
- 計画書は完成した形で残っているので、どの項目から書いたかは分からない。「問いたい原則を先に決める」という順番は、AI の説明による（[chat-realism-checker.md](chat-realism-checker.md) の 12/15 11:32）。

## 問いたい考え方（`tests`）

> Place each pause where its owner can enforce or judge it: a step whose effect can be cancelled at no cost within a window, at a volume far beyond reviewers, runs without a person; a rule that must hold whatever the agent proposes is held in code that runs the call, not left to the agent; the approval of an outlier goes to the person who can see what decides it; an irreversible commitment that only one role may sign goes to that role.

要点：承認は、何が決め手かを見られる人に回す。取り消せない契約は、署名できる役が行う。必ず守る決まりは、コードで止める。無料で取り消せて量が多い作業は、人を挟まない。

## 大口の発注を承認する作業（`rows` の3行目）

- 作業（`point`）：Approve a held order that a store placed for its town's harvest festival.
- 答え（`answer`）：manager（店長）
- 理由（`why`）：Only the store's manager knows the local event that explains the large order.

## 場面の事実と、それが退ける選択肢（`avoid` の2項目め）

> Each row is decided by one stated fact, and every owner a row is decided against is in the choices: row 1 by the free cancellation until 18:00 and 5,000 orders against 60 reviews a day (rules out a buyer's approval on each order); row 2 by the requirement that the rule holds whatever the agent proposes (rules out the agent; a person cannot hold 5,000 orders); row 3 by 'only that store's manager knows' local events (rules out the buyer, who has capacity: 20 a day is within 60); row 4 by 'the only people who may sign supplier contracts' (rules out the manager and the agent); row 5 by the requirement (rules out the agent) and by the rule being fixed, so no person's judgment is needed (rules out buyer and manager).

| 場面の事実 | 何を不正解にするためか |
|---|---|
| 生鮮品は18時まで無料で取り消せる。発注は1日5,000件、バイヤーが確認できるのは60件 | 1件ずつバイヤーが承認すること |
| エージェントが何を提案しても、決まりは守られる必要がある | エージェントに任せること |
| 地域の催しを知っているのは、その店の店長だけ | バイヤー（20件なら確認する余裕はある） |
| 契約に署名できるのは、バイヤーだけ | 店長とエージェント |
| 免許のない店には酒類を届けない（決まったルール） | エージェント、バイヤー、店長 |
