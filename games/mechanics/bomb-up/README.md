---
title: "BOMB UP — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# BOMB UP — メカニクス記録

押下で爆弾を投げ、次の押下で爆発させて反動で移動する。爆発の輪に触れた岩を得点へ変換し、岩と自機が同時に接触しても爆発消去が優先する。爆発は画面位置に残り、次の爆発で上書きされる。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-377a7493-standard.json](web-377a7493-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
