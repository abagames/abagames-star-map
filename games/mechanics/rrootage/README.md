---
title: "rRootage — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
updated: 2026-11-05
---

# rRootage — メカニクス記録

[記録規則](../README.md)に従うvariant別JSON。[試行結果・要約](../../../docs/history/mechanics-pilot.md)で比較と調査限界を確認できる。各JSONのcoverageとsurvey_scopeを併読する。

2026-10-20に4 modeとも採用主要15slotを原資料第二読した（記録は語彙0.2へ移行）。mode別の規則に誤りは見つからず、共通の未調査部を埋めた：1 stageはboss 5体（scene 0〜4）で、5体目の後にSTAGE CLEAR。bossのshieldは30000+scene×10000で約3割で形態が変わる。boss戦は90秒の制限時間（bossTimer毎update+17、90000）で、時間切れはmissにならず撃破bonus 0で次へ進む。撃破bonusは早いほど大きく、そのsceneの撃墜数とbomb数の和+1で割る。stage選択がrankを決める。Pでpause、弾が180を超えると処理全体が遅くなる。軌跡が自機に当たった弾は無敵中でも消える。mode別にはNORMALのbombの消弾1発10点、IKA/GWの反撃shotのbossへのdamage（64/30）を追記した。NORMAL/GWは必要項目確認、PSY/IKAは自機属性color（ship.color）の分類保留（proposed attribute、著者判断待ち）で1項目不足。STAGE_NUM等を定義するheaderは保存資料になく、stage数の具体値は未確認。根拠は各JSONのc-second-core-20261020とr2-*。

### 著者による直接の言明（2026-10-20）

> PSY にはカラーは無く、 敵弾に一定量かすると一定時間無敵になる
>
> — 著者による直接の言明, 2026-10-20

同日、IKAの自機と弾の白黒属性（ship.color）を語彙0.2のconfigurationに分類すると著者が判断した。これによりPSY/IKAの分類保留は解消した。PSY記録のship.colorは、操作で変わらない内部値（0固定）として同じconfigurationに置き、無敵中にIKAの吸収処理へ進む分岐は作者の規則ではない実装上の挙動として書き分けた（(unverified) 意図とプレイでの影響）。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [windows-1a4e316-normal.json](windows-1a4e316-normal.json) | draft | 対象版・mode、17項目、claimと根拠、調査範囲を保持。2026-10-20全15slot第二読/必要項目確認。 |
| [windows-1a4e316-psy.json](windows-1a4e316-psy.json) | draft | 対象版・mode、17項目、claimと根拠、調査範囲を保持。2026-10-20全15slot第二読/必要項目確認（color分類は著者判断）。 |
| [windows-1a4e316-ika.json](windows-1a4e316-ika.json) | draft | 対象版・mode、17項目、claimと根拠、調査範囲を保持。2026-10-20全15slot第二読/必要項目確認（color分類は著者判断）。 |
| [windows-1a4e316-gw.json](windows-1a4e316-gw.json) | draft | 対象版・mode、17項目、claimと根拠、調査範囲を保持。2026-10-20全15slot第二読/必要項目確認。 |
