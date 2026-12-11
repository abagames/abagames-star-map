---
title: "METEORITE（PC-6001） — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://p6ers.net/hashi/bm198909.html", "http://p6ers.net/hashi/archive/meteorite.lzh"]
status: draft
updated: 2026-10-22
---

# METEORITE（PC-6001） — メカニクス記録

マイコンBASIC Magazine 1989年9月号に掲載されたPC-6001用のBASIC＋machine codeのgame（作者表記「長 健太」、readmeの著作権表示はCopyright 1989 Kenta Cho）。24個のkeyの並びが画面を6列×4段に分けた区画に対応し、押した区画に爆風を書いて、落ちてくる隕石を消す。町（13行目の24文字）に落ちた隕石の文字は残り、その割合（DAMAGE）が60%に達するとGAME OVER。一定時間耐えると面のクリアで、全15面。scoreは無い。[Zaurus版のMETEORITE](../meteorite/README.md)とは別の作品idで、別のgame_idとして記録し、両者の関係は主張しない。

資料の経路は著者が示した。PC-6001の第三者archive（Hashi）の紹介pageから、同siteの配布archive meteorite.lzhを取得し、listing（meteorite.txt、2005年にarchiveの管理者が追加）、readme（雑誌記事の本文を含む）、テープイメージ（meteorite.p6）を保存した。listingのDATA行10本（machine code・爆風の形・keyの表・動きの表）と画面の文字列はテープイメージと一致した。machine code（約90 byte）は手で逆アセンブルした。VRAMの配置は番地からの推定（inferred）で、ROMの処理（EXEC &H1058）・TIMEの単位・実行・戦略は未確認。

### 著者による直接の言明（2026-10-22）

資料が残っているかという問いに対する、METEORITE（PC-6001）についての答え：

> 3. http://p6ers.net/hashi/bm198909.html
>
> — 著者による直接の言明, 2026-10-22

game_idについての確認（エージェントがZaurus版METEORITEとは別のgame_id meteorite-pc6001にしてよいかを尋ねた）：

> pc-6001 は 別id
>
> — 著者による直接の言明, 2026-10-22

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [pc6001-1989-5ea3094d-standard.json](pc6001-1989-5ea3094d-standard.json) | draft | 主要15項目、全15項目第二読済み、必要項目確認。listing・machine code・雑誌記事から記録（根拠はc-*）。 |

[上位の入口](../README.md)
