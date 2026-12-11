---
title: "JUMP AND LASER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/rewinders"]
status: draft
updated: 2026-11-05
---

# JUMP AND LASER — メカニクス記録

rewinders repository（保存commit 483c47a）の収録作。rewindersの2作は、失敗するとその場で止まり、押している間だけ時間を巻き戻してやり直せる。巻き戻すとscoreも戻り、押さずに300 tick放置すると終了する。保存commitのsrc/jumpandlaser/main.tsと、同梱crisp-game-libの巻き戻しに関わる部分（frameState/rewind/updateRewind、replay.ts）を読解した。描画色による衝突判定の内部、音、配信build（build/配下）との同一性・実行・戦略は未確認。

2026-10-13にはrewindersの1作品・2 variantとして記録していたが、2026-10-20の著者判断で別々の作品に分けた（もう1作は[BOMB RAIN](../bomb-rain/README.md)）。台帳ではrewinders repositoryの1候補が両方の記録を指す。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [web-4610a511-standard.json](web-4610a511-standard.json) | draft | JUMP AND LASER。主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
