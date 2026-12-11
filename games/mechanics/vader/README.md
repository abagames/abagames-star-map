---
title: "vader — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/pixel-art-gen"]
status: draft
updated: 2026-11-05
---

# vader — メカニクス記録

保存commitのsrc/samples/vader.tsの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。pointerの左右に砲台が付いて動き、shotは自動で1発ずつ出る。隊列を組むvaderを倒すと段に応じた点。vaderのbulletをshotで壊すと倍率が上がり、その倍率はときどき横切るufoの100点にだけ掛かる。被弾するかvaderに下まで降りられると終了。全滅させると次のstage。 保存sourceの読解による。配信物との同一性・外部library内部・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [web-873fb924-standard.json](web-873fb924-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
