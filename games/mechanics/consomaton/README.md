---
title: "CONSOMATON — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/16/consomaton/"]
status: draft
updated: 2026-10-13
---

# CONSOMATON — メカニクス記録

配信bundleのmodule 1の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。16×16の文字盤面に対し、「この3×3の並びがあったら、こう書き換える」という規則を文字で書く。PLAYすると全ての規則が10 frameごとに盤面全体へ適用され、盤面が目標と一致すれば解決。全25問。scoreも失敗もなく、止めて規則を直して何度でも試せる。 配信bundle.jsのmodule 1（規則/盤面/実行/正解判定/保存）を読解した。console入力、main menu（quiz進行の保存）、tutorial、25問の内容、共通library内部・実行・解法は未確認。採用範囲はquiz mode。playgroundからquizを作る機能は同じmoduleにあるが、ここでは補足として扱う。

| Path | Status | Summary |
| --- | --- | --- |
| [web-3a855127-standard.json](web-3a855127-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
