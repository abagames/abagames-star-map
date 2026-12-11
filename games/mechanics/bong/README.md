---
title: "BONG — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java3d/bong.html"]
status: draft
updated: 2026-10-13
---

# BONG — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。block崩しを裏返した作り。動かすのは球を打ち返す板ではなく床の隙間で、球が隙間に入ると落ちて持ち時間が5秒減る。blockは壊れると球を吐き出し、その球は一度床で打ち返すとblockを壊せるようになる。球が増えるほど連続hitで時間を稼げる。7分の持ち時間が尽きると終了。 公式page配布のsource zip（bong_src1_10.zip）のJavaを読解した。Racket/BallManager/StageData（隙間の移動量と幅、球の上限、stage clear時の球の扱い、block配置）は今回再読しておらず、該当する記述は2026-10-08の読解所見による。入力UI、描画（OpenGL binding）、音、配布binaryとの同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [java-1-10-3de6bd2a-standard.json](java-1-10-3de6bd2a-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
