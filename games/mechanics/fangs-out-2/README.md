---
title: "Fangs Out 2 — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/free/fo2.html"]
status: draft
updated: 2026-10-13
---

# Fangs Out 2 — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。味方と敵が多数飛ぶ3Dの宇宙戦闘で、mouseで機体を操り、短射程のlaserとlockして撃つ誘導兵器で戦う。missionごとの指令（生還、敵艦の破壊、護衛など）を満たすとmission pointが出て、撃墜や生還の貢献度に応じた取り分が自分の点になる。自機が落ちても終わらず、missionに失敗するとgame over。 公式page配布のsource（fo2src.lzh由来の保存file）のCと配布readmeを読解した。再読したのはFO2MAIN.Cのmain、FO2MM.Cのmissionend/putdebrief/checkmissionend、FO2WE.Cの命中処理、FO2CR.Cの撃墜/対艦命中の記録とgetmouseで、操縦の式（movecr）、lock-onと収束、味方と敵のAI（commouse）、missionごとの編成と出現表（makemission/appenemy）、HUD、描画/音、PC-98実機での実行・戦略は未確認。操作と画面の説明は配布readmeによる。

| Path | Status | Summary |
| --- | --- | --- |
| [pc98-78c54ec7-standard.json](pc98-78c54ec7-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
