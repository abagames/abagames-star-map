---
title: "Comraid — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java3d/comraid.html"]
status: draft
updated: 2026-10-20
---

# Comraid — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読済み、必要項目に不足あり。レイヤードスフィアshooter（Java＋OpenGL）。過去・現在・未来の時系列を積み重ねたレイヤーを奥へ進み、自機は1つのレイヤーに約20秒いて未来へ移る。敵はレイヤー間を行き来し、過去へ移る敵は未来のレイヤーで再び倒せて、そのたびに点が倍になる（paradox）。敵弾の間のスパークは同じ色を続けて取ると点が上がり、赤→青→黄で10000。かすりも加点。3機制、bossを壊してstageを進む。 公式page配布のsource zip（comraid1_12.zip）のJava（Comraid/Battery/Craftの該当部）と同梱のplaying manualを読解した。各stage（Stage1〜6）の敵配置、各敵（crafts）の動きと弾、ラピッド/シンクの点の決め方（bnScr）の細部、3D描画、Java＋OpenGL環境での実行・戦略は未確認。自機の移動・射撃・レーザーの操作とレイヤー間の敵の動きは主にmanualによる。

2026-10-20の補完で、同じ配布ZIPからStageManager/StageData/EngData/Stage1〜6を追加して読み、不足3項目を埋めて必要項目確認とした。boss本体と部品はmvBssIDで連結し（本体が動けば部品も動き、本体が壊れると部品も消える。mdBssIDの部品は弾のpatternが進む）、dattIDの敵どうしは1体が壊れると残りのシンクcountdownが始まる。敵は自機への参照を持って狙う。過去側へ移った敵は、同じ出現データ（残りshieldとparadox倍率）から新しい敵として次のレイヤーに出る（同じ物の役割は変わらない）。難度はStage1〜6の固定の出現表で決まり、run中に変える処理はない（乱数のseedは0固定）。bossの出現から各stageの時間（2400〜4200 frame）が過ぎるとbossを壊さなくてもstage clearになる。個々の敵の動きと弾の表は未読。

| Path | Status | Summary |
| --- | --- | --- |
| [java-1-12-59b0bb0e-standard.json](java-1-12-59b0bb0e-standard.json) | draft | 主要15項目、全15項目第二読済み。2026-10-20補完で必要項目確認。 |

[上位の入口](../README.md)
