---
title: "メカニクス第1段階・全候補の資料調査"
type: source
tags: [sources, game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games", "https://github.com/abagames/claude-one-button-game-creation", "https://github.com/abagames/crisp-game-lib-11-games", "https://github.com/abagames/crisp-game-lib-12-games", "http://wa.zozuar.org/user.php?name=ABA", "https://www.asahi-net.or.jp/~cs8k-cyu/"]
status: draft
updated: 2026-11-05
---

# メカニクス第1段階・全候補の資料調査

**Non-deterministic research snapshot。** [対象台帳](../games/mechanics/stage1-targets.json)で着手前に`not_started`だった525候補について、資料経路を照合し、選択したGitファイルとページ応答を保存した。選択は候補URL・query・pathと手元のcacheに依存する。再調査時には資料選択・版・到達結果が変わりうる。収集したという事実からゲームルールの確認済みを推定しない。

[mechanics-stage1-survey.json](mechanics-stage1-survey.json)には525件の経路と1,795選択ファイル、展開後27,265,005 bytesを保存した。520候補に少なくとも一つの資料候補を得た。ここにはframework、tool、紹介ページ、複数ゲームを説明するREADMEもある。「520ゲームのコードが揃った」という意味ではない。取得後の文書読解・対象分類・不足は[調査ノート](../games/mechanics/stage1-survey-notes.json)に別途記録する。

## 取得範囲と手順

2026-10-07に以下の順で取得した。台帳の元locatorは訂正・上書きしていない。

1. `sources/`の既存snapshotに入っている元ページbytesをURLで照合した。再利用元は各sourceの`acquisition_origin`に残した。元cacheの収集日を今回の取得日に読み替えない。
2. GitHub Pagesのrepository名・query・pathからゲームのディレクトリ候補を求め、手元のGit repositoryのHEADを40桁commitへ固定した。ファイル選択はmain.js、game/source、個別README等を基本とした。`repositories`と各sourceの`revision`/`path`が選択manifestになる。ライブ配信版との同一性はこの取得で確認していない。
3. 手元にrepositoryがなかったstgldemo、zyoukuu、rowcov、rewinders、solitaire-forgeはGitHub APIのHEAD応答を確認し、そこで得たcommitのcodeload tar.gzから選択ファイルを取得した。ソースを実行していない。
4. cacheにない非GitHubの157 locatorを`curl -L --max-time 18 --connect-timeout 8`で取得した。HTTP結果は`acquisition_attempts`に保存した。URLは作者の公式ページ、公式配布先、既存カタログの公開先、保存されたWonderflコードのページ。HTTP200をコードや遊び方の存在と読み替えない。
5. fl.corge.netの3件は証明書のhostname不一致で取得失敗した。同じcode IDの`http://wa.zozuar.org/code.php?c=...`を取得し、保存された作者のAS3コードを資料候補として得た。証明書検証を無効化していない。元URLと資料候補URLはrouteの`catalog_locator`と`locator`で区別した。
6. 旧HTML5ページからリンクされるmain.js等25 scriptも取得した。`script_acquisition_attempts`で確認できる。共通libraryや生成bundleの混在をルールの不存在へ読み替えない。

URLがundefinedの5候補は、公式カタログ・既存年代資料・題名検索から主要ルールの資料に未到達だった。PingPongDash、SPRINGING TREE、BOUNCY BALLS、ROBOT SWARM、PC-6001版METEORITE。未到達は今回の探索範囲についての結果で、資料の永久消失やゲームの不存在を意味しない。同名のZaurus版METEORITEからルールを転記しない。

2026-10-07の継続調査で、jsgame256の8作品について同じ固定commitの配信用HTML8件とbuilder.jsを追加した（初回1,350件から9件追加）。HTMLのinline Uと入力・時計処理をTSソースと照合した。ライブ配信の取得ではなく、commit内の配信成果物である。

2026-10-08の継続読解で、WASD THRUST・TANK FIRES BLOCK・LaserShield、およびJUMP GAME・TOWER TOP・typingcommand・rgrid・carpieces・vault・undermine・ocwalls・boxed・boxinbox・I'M FRONTLINE・SEA VS ISLANDの保存HTMLについて、`pre.as3-col`にAS3ゲーム更新コードがあることを確認した。これら15資料の暫定kind `document_or_embedded_source`を`source_code`へ再分類し、分類経緯を各sourceに残した。取得追加ではなく、1,371ファイルと原bytes/hashは変わらない。読解結果は[調査記録](../games/mechanics-stage1.md)へ記録する。

同日の次の継続読解で、propagate・commandmissile・beanball・p3j2・exvert・formula・pwing・downward・bacrush・dimcom・astball・NO BULLET NO DEATHの12保存HTMLにもAS3更新コードを確認し、同じ手順でsource_codeへ再分類した。原bytes/hash・初回履歴は維持し、取得数は変わらない。

さらにufast・timebomb・ULTRA SUPER REFLECTION GUIDE・DEADLY BALLS BOUNCE・SUPER SPEED SNAKE CHASES CURSOR・BLOCKS FLYING AT ME・DIE IN EXTENDINGの7保存HTMLを継続読解し、pre.as3-colのAS3更新コードを根拠にsource_codeへ再分類した。分類経緯を保持し、原bytes/hash・初回履歴・取得数は変わらない。


初期文書読解済みのSKI GAME・DefeatMe・LeftRedRightBlue・WallAll・AmidaDaMida・LASER WINDER・LOCK ON TO ALL OF THEM・TOSSED HUMANS SPLIT OVER・BallBlast・DUAL PISTOLS RGにも保存HTML内AS3を直接確認し、10資料をsource_codeへ再分類した。外部MGL SWFの内部実装確認は別途残る。原bytes/hash・初回分類履歴・取得数を維持し、読解結果は調査記録へ追加した。


2026-10-08にFROM FOUR SIDES・MISSILE COMES BACK TO ME・SUM10・SCAFFOLD NOW・DON’T SEE ME・LURE AWAY・ENVIRON・SATELLITE CATCH・CRISS CROSS BOMB・BADDALION・PROMINENT MOUNTAIN・DETERMINISTIC PANELSの公式掲載ページに保存されていたMain.hxリンクから12コードを追加取得した。`curl -L --fail --max-time 30 <掲載URL>/Main.hx`でHTTP200を得て、原bytes/hashを保存した。追加84,096 bytes、合計1,383件/22,246,969 bytes。URLとlinked_from source IDはcontinuation_acquisition_attemptsに記録し、gzip+base64で原bytesを再生できる。既存資料hashを変更していない。非Git資料のrevisionはnull。掲載ページ取得時とMain.hx取得時の配信SWF同一性、対応MGL版、実行は未確認。ノートのinitial_source_idsに初回資料束を残し、現在のsource_idsへ追加束を接続した。


続く同日調査でDRUNK TILT・BALLOON BURROWER・SPEED BARRIER・OVER EXPLODE・COT OFF LINE AMEBA・REFLECTOR SATELLITES・POLE SLIP DOWN・LEFT RIGHT HAND RULE・POLAR NS・CALC +-*/のMain.hxも同じcurl手順で取得した。10ファイル・63,466 bytesを追加し、合計1,393ファイル・22,310,435 bytes。continuation_acquisition_attemptsのURL/linked_from/取得日と原bytes/hash、ノートのinitial_source_idsで初回資料束を保存する。対応MGL版/配信SWF同一性・実行は未確認。

さらに同日、PINCER ATTACK・SIDE WALLS MULTI KICKS・EARTH DEFENSE STICKS・TYPHOON AVENUE・CIRCLE TRIANGLE CROSS・STRONG BUY STRONG SELL・LONG EDGE WINS・SPACE SHIPS CONTACT ACCIDENTAL・SIDE SHOT BOOSTER・MAGNETIC ACTIONのMain.hxを同じcurl手順で追加取得した。10ファイル・56,313 bytesを追加し、合計1,403ファイル・22,366,748 bytes。公式掲載ページのリンクとcontinuation_acquisition_attemptsのURL/linked_from/取得日、原bytes/hash、initial_source_idsを保持する。対応MGL/配信SWFとの同一性・実行は未確認。

## bytesの保存・再照合

各sourceは`source_id`、URL、commitまたはnull、原ファイルpath、元bytesのSHA-256とbyte数を持つ。容量を抑えるため、原bytesをmtime=0のgzipに圧縮してbase64で保存した。`payload_encoding`は`gzip+base64`。hashはgzipファイルではなく展開後の原bytesへ適用する。

Git部分を再収集する場合、manifestの各repositoryで指定commitを取得し、各sourceの`path`を`git show COMMIT:PATH`で読み出す。旧ページは指定URLを再取得して元bytesのhashを比較する。可変ページの応答が変われば同じsnapshotの再現とは数えず、別の取得として記録する。取得ページと源コードの題名一致、依存library、別mode、instance関係の意味的な確認はこの手順の範囲外。

保存済みbytesの完全性とノート/台帳への接続は、ネットワークなしで次を実行する。

```sh
python3 scripts/check-stage1-survey.py
```

特定ファイルの原bytesはJSONのsourceを選び、Python標準ライブラリの`base64.b64decode`と`gzip.decompress`で復元できる。復元したbytesのSHA-256が`sha256`、長さが`byte_count`と一致することを照合する。再収集で[調査ノート](../games/mechanics/stage1-survey-notes.json)や[構造化メカニクス記録](../games/mechanics/README.md)を生成・上書きしない。

## 調査状態との境界

資料取得のみ、操作説明等の初期文書読解、主要ルールの8カテゴリ/15slotへの構造化、第二読、Atlas profile成立はそれぞれ別の工程。新規525候補を第1段階完了へ自動昇格させていない。全敵・全stage・全乱数分布・全弾幕の詳細調査も行っていない。今回の時刻記録は工程別・作品別に揃っていないので、作業費用は未確定のまま残す。

継続読解はノートの`subsequent_reviews`へ追加し、初回の取得のみという履歴は残す。8作品の15slotを文章で読解した状態は`read_unstructured`。型付き17セクションやPointer/claimのチェックを完了した状態へ昇格させない。読解時計は8作品と共有bootの合計区間のみ記録し、個別費用はnull。

2026-10-08にDOT CAR、SIDE TO SIDE、SPRINGING、REFLECRED、IN AND OUT、GRAVITY BOMBの公式個別ページが参照するmgl.jsを6件追加した。各main.jsも再取得し初回保存hashと一致した。`continuation_acquisition_attempts`に取得先と再照合hashを保存する。commitは不明のためnullで、応答の原bytes hashを版識別根拠として保持する。現在の継続ノートは17候補、うち8候補に型付き部分記録がある。

2026-10-08の次の継続調査ではBUBBLE CONNECTION・CROSS CANNON・ROW LEFT RIGHT・CHARGE RUSH・HAVE IT COMING・CAUGHT IN THE MIDDLEの個別mgl.jsを6件追加し、各main.jsの再取得hash一致を確認した。新規前者3作品と固定commitのREFREV・INVORB・IMBALL・ROPESの主要ソース/共通処理を読解し、継続ノートは24候補となった。追加読解は文章15slotで、型付き記録・第二読・実行確認の完了を意味しない。

2026-10-08に保存済み資料のSPIKE SIDE・DOCKING・BOARD SURF・PSEUDO COLLISIONを追加読解した。追加取得はなく1,371ファイルのまま。継続ノートは28候補。前者3作品は固定commitの共通処理も照合し、後者の当該mgl未読はノートへ明記した。

2026-10-08に保存済み固定commit資料のthread・Inf-regex-q・folmuraを追加読解し、継続ノートは31候補となった。追加取得はなく1,371ファイルのまま。対象分類の再確認事項は解釈側ノートに記録し、資料取得とゲーム認定を区別する。

2026-10-08に保存main.jsのITEMS FOR YOU AND ME・TRIPLE TRAPLE・POKER ASSORTMENTを追加読解した。継続ノートは34候補、追加取得はなく1,371ファイルのまま。当該共通依存の未確認とcommit不明をノートへ保持する。

2026-10-08に保存固定commit資料のHAKOSAN・soniper・SLICK SLACK・sort-war・rowcov・zyoukuu・TOBURIED・SKY GOLF・vader・MAZTICを追加読解した。継続ノートは44候補。追加取得はなく1,371ファイルのまま。read_unstructuredの文章記録であり、型付き記録・第二読・実行完了の認定ではない。

### XNA配布ソースの追加（2026-10-08）

Mazer MayhemとGearToyGearの公式紹介ページのSource filesリンクへ `curl -L --fail --max-time 30 <ZIP URL> -o <temporary ZIP>` を実行しHTTP200を得た。Python zipfileで拡張子.csかつ/obj/を含まないmemberを選択し、Mazer Mayhem29件/GearToyGear34件の原bytesをgzip+base64（mtime=0）で保存した。追加410,369 bytes、合計1,466件/22,777,117 bytes。URL/member path/原bytes SHA-256/byte_countと配布ZIPのSHA-256/byte_count、linked_fromと取得日をcontinuation_acquisition_attemptsへ記録した。現在のroute/note source_idsへ追加し、初回束はinitial_source_idsに残した。初回取得のみという履歴は変更しない。

再生は各payloadをbase64 decode/gzip decompressしてmember pathへ書き出す。公開ZIPは変更され得るため再取得時にはarchive_sha256とmember sha256の双方を照合し、一致しない再取得を同版として上書きしない。Git commitは不明でrevision=null、配布binaryとの一致・C#全ファイルの読解・XNA実行は未確認。主要更新の読解範囲と文書/実装差はKB側調査ノートへ記録した。

### one-button作品4件の主要ソース追加（2026-10-08）

保存済みcommit d81f02a0928b35d9c979e9918aa9dc3c2770821bのGitHub recursive treeを取得し、docs/{magnetic_pendulum,ricochet_pins,arc_spin,wind_rang}/main.tsを確認した。raw.githubusercontent.com/abagames/claude-one-button-game-creation/<commit>/<path>へcurl -L --fail --max-time 30を実行し4件ともHTTP200。原bytesをgzip+base64（mtime=0）、SHA-256/byte_count/commit/path/URL付きで保存した。追加4件28,439 bytes、合計1,470件22,805,556 bytes。再生はbase64 decode/gzip decompressし、SHA-256を照合する。

route/noteのsource_idsへ追加し、initial_source_idsに初回束を保持した。continuation_acquisition_attemptsに取得経路と未確認範囲を記録した。dist indexの直接参照先ではなく同commitのtree経由で取得したソースであり、compiled bundleとの一致・依存ライブラリ内部・実行は未確認。主要更新全体の継続読解と15slotの観察はKB側調査ノートへ記録した。

### Java配布ソース2作品の追加（2026-10-08）

BONGとThe River Meguroの公式紹介ページがリンクするhttps://www.asahi-net.or.jp/~cs8k-cyu/java3d/bong_src1_10.zipと同ディレクトリのriver1_0.zipへcurl -L --fail --max-time 30を実行しHTTP200を得た。Python zipfileで.javaおよびreadme.txt memberを選択し、原bytesをgzip+base64（mtime=0）で保存した。追加62件118,435 bytes、合計1,532件22,923,991 bytes。ZIP hash/byte_countとmember URL/path/hash/byte_count、linked_fromをcontinuation_acquisition_attemptsへ記録した。route/noteのsource_idsへ追加しinitial_source_idsに初回束を保持した。

再生はpayloadをbase64 decode/gzip decompressしmember pathへ書き出す。再取得時にはarchive/member双方のSHA-256を照合し、不一致版を上書きしない。Git commitは不明でrevision=null、配布classとの一致/Java3D・GL4Java実行は未確認。主要更新と必要接続を読解した範囲はKB側調査ノートに記録し、全ソース/全stageを読解したという意味ではない。

### 配布マニュアル3作品の追加（2026-10-08）

公式紹介ページのリンク先https://www.asahi-net.or.jp/~cs8k-cyu/free/szr_11.zip、同free/mas1_11e.zip、java3d/comraid1_12.zipへcurl -L --fail --max-time 30を実行しHTTP200。Python zipfileで硯readme.txt、Masashikun Hi!のmas/readme.txt、Comraidのreadme.txt/readme_e.txt/doc内3HTMLを選択し原bytesをgzip+base64（mtime=0）で保存した。追加7件19,525 bytes、合計1,539件22,943,516 bytes。ZIPとmemberのSHA-256/byte_count、URL/member path、linked_fromをcontinuation_acquisition_attemptsへ記録した。

再生はbase64 decode/gzip decompressしmember pathへ書き出す。再取得時はarchive/memberの双方を照合し、不一致版を上書きしない。Git revision=null。route/noteのsource_idsへ追加し初回束はinitial_source_idsに保持。今回の選択は文書のみで、binary/source code一致・実行は未確認。硯の内蔵ヘルプは未保存/未読。文書による観察と不足はKB側調査ノートへdocumentedとして記録する。

### Flash配布ソース3作品の追加（2026-10-08）

公式紹介ページのリンク先https://www.asahi-net.or.jp/~cs8k-cyu/flash/la2/la2_0_2.zip、同flash/lbr/lbr0_2.zip、flash/dngn/dngn0_1.zipへcurl -L --fail --max-time 30を実行しHTTP200を得た。Python zipfileで.as memberを選択し原bytesをgzip+base64（mtime=0）で保存。追加90件263,545 bytes、合計1,629件23,207,061 bytes。ZIP/memberのSHA-256/byte_count、URL/member path、linked_fromをcontinuation_acquisition_attemptsへ記録した。

再生はbase64 decode/gzip decompressしmember pathへ書き出す。再取得時はarchive/memberの双方を照合し、不一致版を上書きしない。Git revision=null。route/note source_idsへ追加しinitial_source_idsに初回束を保持。主要更新/必要接続の読解範囲はKB側ノートに記録し、全AS/全弾幕/依存内部/配布SWF一致/実行は未確認。硯は保存配布ZIPのSETUP.PKGでSUZURI.HLP名を確認したが、旧InstallShield展開tool不在で原bytes未取得という経路結果を追記した。

### iアプリ3作品/Fangs Outマニュアルの追加（2026-10-08）

公式ページのリンク先https://www.asahi-net.or.jp/~cs8k-cyu/i/urbandrivin_src0_1.zip、同i/mc_src1_0.zip、i/bld_src1_01.zipとjava3d/fomw_manual.htmlへcurl -L --fail --max-time 30を実行しHTTP200を得た。ZIPはPython zipfileで.java/readme.txt memberを選択し、manualはHTML原bytesを選択してgzip+base64（mtime=0）で保存した。追加11件140,210 bytes、合計1,640件23,347,271 bytes。ZIP/memberのSHA-256/byte_count、URL/member path、linked_fromをcontinuation_acquisition_attemptsへ記録した。

再生はbase64 decode/gzip decompressしてpathへ書き出す。再取得時はarchive/member双方またはmanual原bytes SHA-256を照合し、不一致版を上書きしない。Git revision=null。route/note source_idsへ追加しinitial_source_idsに初回束を保持。文書/実装観察を区別し、Docomo C3D/配布binary一致/実機/Java3D版実行は未確認。今回読解の範囲はKB側調査ノートへ記録した。

### 時計アプリ3候補の追加（2026-10-08）

公式掲載ページのリンク先https://www.asahi-net.or.jp/~cs8k-cyu/palm/flptime0_1.zip、同i/flp_src1_12.zip、i/cameraclock_src0_1.zipをcurl -L --fail --max-time 30で取得しHTTP200を得た。Python zipfileでC/h/Java/readme.txt memberを選択し原bytesをgzip+base64（mtime=0）で保存した。追加16件49,049 bytes、合計1,656件23,396,320 bytes。archive/member SHA-256・byte_count・URL/path・linked_fromをcontinuation_acquisition_attemptsへ記録した。

再生はbase64 decode/gzip decompressでpathへ書き出す。再取得時はarchive/member hashを照合し不一致版を上書きしない。Git revision=null。route/note source_idsを追加し初回束をinitial_source_idsに保持。同名時計のPalm/iアプリ版をtarget_idで区別した。README保存は読解完了を意味しない。全描画/実機/配布binary一致は未確認。時計アプリとしての対象分類再確認を残し、対象外へ変更していない。

### Narrative Engine固定commit資料の追加（2026-10-08）

GitHub APIのgit/trees/030d8a0da075124cb500b1359d5f2678a081bba7?recursive=1で経路を確認し、https://raw.githubusercontent.com/abagames/narrative-engine/030d8a0da075124cb500b1359d5f2678a081bba7/ のsrc/{process_ai_responses,generate_next_turn,start_session,finalize_session}.ts、docs/eiroku_mist_chronicles_ja/{playlog.md,world_initial.json}、docs/triple_light_linked_ring_ja/{playlog.md,world_initial.json,world_current.json}をcurl -L --fail --max-time 30で取得した。全9件HTTP200、追加118,355 bytes、合計1,665件23,514,675 bytes。tree応答は経路探索に使用しsnapshot payload数へ加算していない。

原bytesをgzip+base64（mtime=0）で保存。再生はdecode/decompress、再取得は同commit/raw URLでSHA-256/byte_count照合。不一致版は上書きしない。route/noteへ追加し初回束をinitial_source_idsに保持。campaign JSON/playlogはdocumentation、TSはsource_codeとして区別した。全prompt/schema validator/全JSONL/実行は未確認。既存sarad bundleとThunder Storm資料を再生して読解したが重複取得として数えない。

初回収集でsource_codeに分類されていたThunder Stormのworld_initial.json/world_current.jsonの2件を、保存世界状態のdocumentationへ訂正した。kind_correctionに旧分類/日付/理由を保持し、原bytes/hash/取得履歴は変更していない。

### SWITCHBOARD埋め込み/PC-98 LZH配布物の追加（2026-10-08）

保存itch紹介ページのdata-iframeからhttps://html-classic.itch.zone/html/14743911/index.htmlへ辿りmain.jsを取得した。公式PC-98ページのリンク先https://www.asahi-net.or.jp/~cs8k-cyu/free/fo2src.lzh、fo2.lzh、kibsou.lzh、kib.lzhもcurl -L --fail --max-time 30で取得、いずれもHTTP200。HTML/mainとLZH内C/h/ASM/DOC/PRJ、各game配布readme.txtを選択し、原bytesをgzip+base64（mtime=0）で保存した。追加54件342,978 bytes、合計1,719件23,857,653 bytes。

LZHはuv venv /tmp/mechanics-lha-venv、uv pip install --python /tmp/mechanics-lha-venv/bin/python lhafileで作った一時環境のlhafile 0.3.1で展開した。readmeはCP932 decodeして表示したがpayloadは変換前原bytes。再生はbase64 decode/gzip decompress、再取得はarchive/member双方のSHA-256/byte_countを照合し不一致版を上書きしない。Git revision=null。配布mainの依存CGL/音源とPC-98実機/driver/binary一致は未確認。PC-98ソースは保存のみ。初回束をinitial_source_idsへ保持し、route/note source_idsへ追加した。SWITCHBOARDの初回経路problemも履歴として保持し、追加sourceと継続ノートで到達結果を記録した。

### Kongregate4作品の配布SWF/選択逆コンパイルAS（2026-10-08）

保存紹介ページの/games/abagames/{sin-car,visitan,you-have-one-shot,rev-grav}/embedをcurl -L --fail --max-time 30で取得し、iframeConfigのgame127900/game135576/game194264/game194274.konggames.comのframe/research/経路へ辿った。frame内swf_locationのhttps://chat.kongregate.com/gamez/{0012/7900/live/SinCar.swf,0013/5576/live/Visitan.swf,0019/4264/live/youhaveoneshot.swf,0019/4274/live/revgrav.swf}を取得。version queryはそれぞれ1319322811/1327200405/1387068203/1387074880。embed/frame/SWFは全HTTP200。公式asahi-net flash/index.htmlの探索はHTTP404、GitHub mglのtreeと作品名web検索から原ソースの直接経路は得なかった。探索結果をコード不存在の証明とはしない。

JPEXS公式release version26.3.0のffdec_26.3.0.zipを/tmpへ展開しjava -Djava.awt.headless=true -jar ffdec.jar -export script OUTPUT INPUT.swfを各4件に実行して全てexit0/OK。選択ASは各source.derivationにtool/version/release URL/tool ZIP SHA-256/command/input SWF SHA-256を保持。原SWFはkind=binary、逆コンパイルASはkind=source_codeだがacquisition_origin/derivationで原ソースと明確に区別した。選択対象はゲームmain/actorと必要共通層で、全音源/全依存をsnapshotへ含めていない。追加50件2,005,007 bytes、合計1,769件25,862,660 bytes。

再生はbase64 decode/gzip decompressしてpathへ出力。逆コンパイル再生は同SWF/hash・同tool/hash・同commandを使用し、AS hashも照合する。出力不一致を上書きしない。Git revision=null。配布version query/原SWF hashで版を固定し初回束をinitial_source_idsへ保持。_temp_/§§等の未解決式、原ソース同一性/bytecode第二読/実行は未確認。

## Flash復元資料の追加保存（2026-10-08）

[flash-recovery.zip](flash-recovery.zip)にSIN CAR・VISITAN・YOU HAVE ONE SHOT・REV GRAVの原SWF4件、JPEXS 26.3.0が出力した全ActionScript482件、toolのlicense/CHANGELOG2件を保存した。[manifest](flash-recovery.json)に各memberのSHA-256/byte数、公式SWF URL、入力SWF hash、逆コンパイルcommand/tool版を記録し、全488 memberのbytesを照合した。ZIPは2,411,700 bytes。既存調査snapshotの選択1,769ファイルに未読依存を混ぜず、将来の移植調査用の保存束として別管理する。

再保存はsnapshotの原SWF bytesを復元し、記録した公式releaseのJPEXSで `java -Djava.awt.headless=true -jar ffdec.jar -export script OUTPUT INPUT.swf` を実行する。tool取得ZIPのSHA-256は各derived memberのderivationに残す。出力はtool版に依存するため、manifestのmember hashと照合し、不一致を同版で上書きしない。保存ZIPの全memberはPython標準zipfileで読み出し、manifestのsha256/byte_countと照合できる。

これは非決定的調査snapshotの保存補完であり、原ソースの回収ではない。未読のlibrary/依存classも保存するが、読解済み数は増やさない。_temp_/§§の未解決式は(unverified)。埋め込み画像・音は原SWFに保持し、個別asset抽出/実行は未実施。原build project、対応compiler/library版も未確認。tool実行環境そのものは保存せず、公開releaseと版/hashを記録した。

## PSEUDO COLLISIONの共通actor依存追加（2026-10-08）

保存page.htmlが参照するhttps://abagames.sakura.ne.jp/html5/pc/mgl.jsをcurl -L --fail --max-time 30で取得し、原bytesのSHA-256/byte_count/gzip+base64をJSONへ追加した。62,978 bytesの1件追加、合計1,770件25,925,638 bytes。routeと初期ノートのsource_idsへ接続した。保存main.js取得時点との配信版一致は未確認。選択JSONからの既存decode/再取得手順が適用できる。非決定的取得snapshotであり、再取得時の同一bytesを保証しない。

## BUBBLE CONNECTION・POKER ASSORTMENTの共通依存追加（2026-10-08）

保存HTMLのscript参照に従い、両作品のmgl.jsをcurl -L --fail --max-time 30で取得した。62,978 bytesと62,009 bytesの2件をURL別に原bytes/hash/gzip+base64で保存しrouteと初期ノートへ接続。合計1,772件26,050,625 bytes。BUBBLE CONNECTIONのmglはPSEUDO COLLISION保存分と同一SHA-256、POKER ASSORTMENTは異なる。配信版の過去時点との一致は未確認。既存のJSON decode/再取得手順が適用でき、非決定的取得snapshotである。

## CROSS CANNON・HAVE IT COMINGの共通依存追加（2026-10-08）

保存HTMLのscript参照から両mgl.jsをcurl -L --fail --max-time 30で取得。各62,978 bytesをURL別に原bytes/hash/gzip+base64で保存しroute/初期ノートへ接続した。両hashは同一でBUBBLE CONNECTION保存分とも一致。合計1,774件26,176,581 bytes。保存mainとの過去配信版一致は未確認。既存decode/再取得手順が適用できる非決定的snapshot。

## CAUGHT IN THE MIDDLE共通処理の追加保存（2026-10-08）

保存HTMLから参照先mgl.jsを取得し、原bytes/hash/gzip+base64とrouteへ接続した。62,978 bytesを追加し、snapshot合計1,775件26,239,559 bytes。ActorGroupのu後postUpdateと集合push/接触一覧を照合した。GEMINI YOU DOは同main内のpreUpdate後uであり、更新順を共通化しない。過去配信時との版一致、同priority同時処理と実行は未確認。

## CHARGE RUSH / ROW LEFT RIGHT共通ソースの追加保存（2026-10-08）

保存HTMLの参照先mgl.jsを個別取得し、URL/hash/原bytesを保存した。追加2件124,429 bytes、snapshot合計1,777件26,363,988 bytes。CHARGEはVector.iiが関数、ROWはActor.irが除去flag getterであることを照合した。ActorGroupの更新順も異なるため共通化しない。過去配信版との一致と実行は未確認。

## ITEMS / TRIPLE共通ソースの追加保存（2026-10-08）

保存HTMLの参照先mgl.jsを個別取得し、原bytes/hashを保存。追加2件122,930 bytes、snapshot合計1,779件26,486,918 bytes。両URLの保存hashは同一だがrouteは分ける。Actorのu後除去/postUpdateとGame.e→endGame→beginTitleを照合した。main初回取得時との配信版一致/実行は未確認。

## ARC / WINDの依存探索とbundle保存（2026-10-08）

同revisionのルートpackage.json/lockを取得したがcrisp-game-lib版は含まれない。作品別package-lock.jsonはHTTP404を台帳へ記録。保存HTMLが参照する各dist/assetsの配信bundleを取得し、URL/revision/hash/原bytesを保存した。追加4件103,947 bytes、snapshot合計1,783件26,590,865 bytes。bundle本文のlibrary/描画collisionとTypeScript一致照合は未完了。

## MAGNETIC / RICOCHETの配信bundle追加（2026-10-08）

保存HTML参照の同revision bundleを2件取得し、102,408 bytesをsnapshotへ追加した。合計1,785件26,693,273 bytes。RICOCHETのHTML titleはMAGNETIC PENDULUMだが、参照bundleのtitle/initはRICOCHET PINSで主要TSと対応する。URL・revision・hash・原bytesとHTTP200到達を保存した。

## IN TOW / JUGGLING CHAINのentry/engine追加取得（2026-10-08）

保存mainと同commitのdocs/index.htmlを取得し、script src参照先を保存した。IN TOWは固定package crisp-game-lib@1.0.2/docs/bundle.js、JUGGLING CHAINは同commit docs/bundle.js。4ファイル223,178 bytes追加し、合計1,789ファイル26,916,451 bytes。HTTP200・URL・revision/hash・原bytesを保存した。画像/audio/pixi等全依存は取得していない。

## GRAPPLING Hのentry/engine取得とLIGHT DARKへのcache接続（2026-10-08）

GRAPPLING Hは同commit docs/index.htmlと参照crisp-game-lib@1.4.0/docs/bundle.jsを取得。2ファイル117,872 bytes追加し1,791ファイル27,034,323 bytes。LIGHT DARKは同commit entryとcrisp-game-lib@1.0.2 bundleのIN TOW取得cacheをrouteへ接続し再取得しなかった。主要input/end/addScore/remove/difficultyを照合し、全依存/audio/実画面は未実行。

## TIMBER TEST / SURVIVORのentry/engine取得（2026-10-08）

同commit docs/index.htmlと参照crisp-game-lib@1.1.1/docs/bundle.jsを2ファイル保存し両routeへ接続。101,347 bytes追加し合計1,793ファイル27,135,670 bytes。URL/revision/hash/原bytes/HTTP200を保存。入力とend/addScore/直接score変更のreplay復元等を照合し、全依存実画面は未実行。

## PRESSBOUND改訂entryと解決依存bytes — 2026-10-09

固定commit `d81f02a0928b35d9c979e9918aa9dc3c2770821b` の `docs/-revised/index.html` をcurlで取得。latest engine URLをredirect追従し1.5.0へ解決した原bytesを別sourceとしてgzip+base64/hash/byte_countで保存した。再取得は固定raw URLとversion明示package URLで行えるが、歴史的latest解決版は不明。source取得は2件、現在1,795ファイル27,265,005 bytes。main update調査/型付き確認結果はgamesの別台帳。推測したoriginal `docs/pressbound/main.js` は404だったが、原版不存在を意味しない。

2026-10-11継続：Torus Trooper ver0.22/PARSEC47 ver0.21の公式配布ZIPを取得し、archive SHA256/展開member hash付きでREADME・D source・BulletML計208資料を追加保存。資料snapshotは525route/2003source。日本語READMEを15slot継続文書ノートへ接続。前者はcharge離し発射/回生brake/破壊数倍率/時間資源、後者はROLL charge離し発射とLOCK保持laser/異なる弾幕/endless stageを文書として確認。実装読解/型付き接続/第二読は未実施、221確認済みを維持。次は両作の取得済みD sourceを読む。全対象goalはactive。

2026-10-12継続：Noiz2sa 0.52/Gunroar 0.15の公式ZIPを取得、README/project source/BulletMLの160 memberをhash付きsnapshotへ追加。資料525route/2163source。両README全文の30slot文書第一読を追記、bonus.cとGunroar4mode分岐はimplementation_read_progressへ部分読解として保存。型付き接続/全体実装読解/第二読は未完了、必要項目確認済み240候補は維持。

2026-10-12継続：Titanion0.3/Mu-cade0.11公式ZIPを取得し、README/D source/XML100 memberをhash付きsnapshotへ保存。資料525route/2263source。両README全文の共通30slot文書第一読を追記、実装/型付き/第二読は未完了。241→242確認済みの前バッチ値を維持し、今回は242確認済み。

2026-10-12継続：A7Xpg0.11公式ZIP30member、Wok1.0 Linux source tar21member/Windows ZIP README2memberをhash付きsnapshotへ追加。資料525route/2316source。両作品30slot文書第一読を保存、WokはLinux source/Windows binary同一性未確認を保持。実装/型付き/第二読未完了、243確認済み維持。

## Flash/Haxe小品の共通依存MGLの追加保存（2026-10-12）

保存済みMain.hxが冒頭コメントで参照する `https://github.com/abagames/mgl` を `git clone` し、HEAD `a999653becec0958c2669cf3399cba53a1bf629f`（2017-04-17、ライブラリ本体の最終変更は2014-06-06のcommit）の `src/mgl/{Actor,Vector,Game,Fiber,Mouse,Key,Util,Random,ShortClassAlias,Text,Particle}.hx` 11件を原bytes/hash/gzip+base64で追加した。snapshot合計2,327件。`repositories.mgl` にrevisionを記録し、各作品のroute/初期ノートへの接続は、その作品の型付き接続時に `continuation_acquisition_attempts` へ日付付きで追加する。

HEADは長い名前と短縮名（`p.v`/`v.aw`/`G.eg`/`A.acs` 等）の両方を持つ。各SWFをbuildした時点のMGL版は不明で、HEADとの一致は確認していない。初期の `u()`/`b()` 形式（`A.hx` 等の一文字ファイル名、2013年）のMain.hxには、このHEADをそのまま対応版として扱わない。Actorの `p += v` 自動加算は最初のcommit `1f3425e`（2013-05-05）から存在することを履歴で確認した。非決定的取得snapshotであり、再取得時の同一bytesを保証しない。

### 旧API形式Main.hx向けMGL過去revisionの追加（2026-10-12）

`u()`/`b()`/`i()` 形式の4作（MAGNETIC ACTION、SPACE SHIPS CONTACT ACCIDENTAL、LONG EDGE WINS、SIDE SHOT BOOSTER）はHEADのAPIと合わないため、同じclone済みrepositoryの履歴から2 revisionの `src/mgl/` 一文字ファイルを追加保存した。`141b3ee`（2013-08-29）はA/V/G/K/R/U/Mの7件で、`A.tc`・配列引数の `ih`・`hr(ratio)`・shape methodを持つ。`49f1e5f`（2013-12-23）はA/V/G/K/R/U/F/Mの8件で、`A.t`・class名引数の `ih` と `h()` callback・`R.st/bst/dc` を持つ。snapshot合計2,342件。どのrevisionを採るかは各Main.hxが使うAPI名の有無で選んだもので、SWF build時の実際の版は確認していない。両revisionともActorの更新は move（p+=v）→Fiber→`u()` の順で、`G.eg` はtitleへ戻すだけでactorを消さない。

### wonderfl listingが読み込む初期MGL（mgl0_1x.swf）向けrevisionの追加（2026-10-13）

wonderfl保存ページのうち5 listing（WASD THRUST、TOSSED HUMANS SPLIT OVER、DUAL PISTOLS RG、LOCK ON TO ALL OF THEM、LASER WINDER）は、ルール本体をlistingに持ちつつ、共通処理を `http://abagames.sakura.ne.jp/flash/mgl/mgl0_1.swf`〜`mgl0_14.swf` から実行時に読み込む。これらのSWFは保存していない。代わりに、clone済み `abagames/mgl` の2013年5月の履歴から、各listingが使うAPI名と合う4 revisionの `src/mgl/` A/V/G/K/R/U/M（各7件、計28件）を追加保存した。snapshot合計2,371件。

| listingが読むSWF | 対応させたrevision | API名での根拠 | 同じ条件を満たす範囲 |
|---|---|---|---|
| mgl0_1.swf（WASD THRUST）、mgl0_11.swf（TOSSED HUMANS SPLIT OVER） | `337f22f`（2013-05-12） | `G.eg`、`S.bmj/bmn`、比率指定の当たり判定、`hit` callback | `45ac84d`〜`337f22f`（2行titleを使うTOSSED HUMANSは `e54ea28` 以降） |
| mgl0_12.swf（DUAL PISTOLS RG） | `1432398`（2013-05-12） | `G.eg`、`S.mj/mn`（`bmj` なし）、`hit` callback | `1432398`〜`23677bc` |
| mgl0_13.swf（LOCK ON TO ALL OF THEM） | `5e34020`（2013-05-20） | `G.e`、`hit` callback、melody（`mn.m`） | この1件 |
| mgl0_14.swf（LASER WINDER） | `08bb16c`（2013-05-26） | `G.e`、`h` callback | `b97e917`〜`5c4a243` |

対応はAPI名の有無だけで選んだもので、SWFの版番号とcommitの対応、SWFのbytesとの一致は確認していない。この期間に `V.aa`（addAngle）の角度の取り方が `x += sin, y += cos` から `x += cos, y += sin` へ変わるなど、同じ名前で意味が変わる関数があるため、各記録は対応させたrevisionの定義で読んでいる。

2026-10-13の継続で、業平 / Narihiraの公式紹介ページ（https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/narihira/index.html）のリンク先https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/narihira/narihira_src0_03.zipへcurl -L --fail --max-time 90を実行しHTTP200を得た（ZIP SHA-256 2e525c56053c4891…）。Python zipfileでsourceのmemberを選択し原bytesをgzip+base64（mtime=0）で保存。追加7件33,070 bytes、合計2,378件29,503,990 bytes。URL/member path、SHA-256/byte_count、linked_fromをsource entryとcontinuation_acquisition_attemptsへ記録した。実行と配布binaryとの一致は未確認。

2026-10-20の継続で、公式紹介pageだけを保存していたstarted候補について、保存pageをCP932で読んでリンク先の配布ZIPを確かめ、20件（free/mas1_11e.zip、ww/putipati1_12.zip・nametry1_01.zip・noiz_ws0_62.zip、piece/br0_1.zip・fukuro0_1.zip・sbrg1_1.zip・re1_0.zip、palm/pavg1_02.zip・attt0_1.zip・mckm0_1.zip・noiz1_0.zip・srbn0_11.zip・saeki0_1.zip・noiz_java_src0_5.zip、java/noiz2_0_21.zip・noiz2_cosmo0_21.zip、java3d/comraid1_12.zip、zaurus/meteorite0_21.zip、free/szr_11.zip）へcurl -L --fail --max-time 90を実行し、全てHTTP200を得た。Python zipfileで遊び方の文書とgame固有のsourceのmemberだけを選び（音声・画像data、共通library、build補助は選ばない）、原bytesをgzip+base64（mtime=0）で保存した。初回の選択で120件、読解で必要になった同じZIPのmember 2件（attt/src/displaymanager.c、saeki/src/drawpaper.c）を追加し、計122件704,658 bytes、合計2,500件30,208,648 bytes。各source entryにURL/member path、SHA-256/byte_count、archive_sha256、linked_fromを記録し、continuation_acquisition_attemptsへ取得ごとに記録した。szr_11.zip（Suzuri）はInstallShieldの配布物でsourceを含まず、既に保存済みのreadme以外に選ぶmemberはなかった。Fangs Out（java3d/fomw.html）のリンク先は実行file（fomw_100_beta1.exe）だけ、Sensya（java/Sensya/Sensya.html）の保存pageには配布物のリンクがない。配布prcや実行fileとsourceの一致は未確認。

同じ2026-10-20の継続で、上の段落で配布ZIPがなかった2件も読める形にした。Fangs Outのリンク先https://www.asahi-net.or.jp/~cs8k-cyu/java3d/fomw_100_beta1.exe（HTTP200）はLHAの自己展開形式で、先頭のLHA header（offset 18432）以降を、uv venvで作った一時環境のlhafile 0.3.1で展開した（directory entryの-lhd-は展開対象外）。同梱のJava sourceのうちgame規則を持つ8 file（Fomw/Craft/FG116/CraftKeyOperation/ComOperation/HmMsl/LtnWav/Laser）と同梱manualを、exeのSHA-256をarchive_sha256として保存した。Sensyaは保存pageのAPPLET CODE=Sensya.classから同じdirectoryのclassを取得し（全HTTP200）、game規則を持つ4 class（Sensya/SnMain/Tank/Sabot）の原bytesをkind=binaryで、CFR 0.152（GitHub release、jar SHA-256 f686e8f3…）で逆コンパイルしたJavaをkind=source_codeで保存した。逆コンパイル結果は原ソースではなく、各entryのderivationにtool/版/release URL/jar SHA-256/command/入力class SHA-256を残した。SnMain.moveにはCFRが構造化しきれなかったgotoが残る。Noiz2（Java/PocketCosmo）は同じZIPからbulletmlkxmlのBulletmlManager/BulletImplを追加した。この日の追加は計143件822,718 bytes、合計2,521件30,326,708 bytes。Suzuriのhelp file（SUZURI.HLP）はInstallShield 3の_SETUP.1内にあり、展開手段がこのsessionになかったため未保存・未読。

同じ2026-10-20の続きで、不足のある記録の補完のために2件を追加した（再取得はしていない）。Comraidは取得済みの配布ZIP（comraid1_12.zip、sha256 1b309920…）から、stage data（StageData/EngData/Stage1〜6の8 member、StageManagerは取得済み）を追加で選んで接続した。Suzuriは2026-10-08に取得した配布ZIP（szr_11.zip、sha256 3ef5a0cb…）の_SETUP.1（InstallShield 3 archive、signature 0x8C655D13、sha256 a8e618df…）について、目録（元size・圧縮size・offset）を読み、PKWARE DCL implode圧縮をzlib contrib/blast/blast.cと同じ手順でPython実装して復号し、SUZURI.HLP（11,335 byte、sha256 dd9b6173…）を原bytesのまま保存した。同じarchiveの4 fileが全て目録の元sizeどおりに復号でき、復号したreadme.txtは配布ZIP直下のreadme.txtとbyte一致したことで復号を検証した。WinHelpの本文は圧縮されておらずCP932で読める。復号scriptはsession補助で恒久保存していない。由来はsource entryのderivationに記録した。合計2,530 source。

2026-10-22の継続で、不足のある記録の補完に要る資料を5件追加した（どれも保存済み資料と同じnamed commitのfile）。HAKOSAN（commit b0756fe6…）は、UI buttonの判定を照合するために公開buildのdocs/build/assets/vendor.22f432c1.js（crisp-game-libのbundle、36,953 bytes、sha256 9ae9c49f…）と、依存の版を記録するpackage.json（crisp-game-lib ^1.0.0、lock fileはcommitに無く、bundleに版番号も無いので解決された版は未確定）を取得した。JUGGLING CHAIN（crisp-game-lib-12-games commit 8c71950c…）は、画像characterの当たり判定（alphaの外接矩形）を確かめるためにdocs/jugglingchain/images/のbackground.png・ball.png・arrow.pngを取得した。いずれもraw.githubusercontent.comのcommit固定URLを`curl -sL --fail --max-time 60/90`で取得してHTTP200を得、tree一覧はapi.github.comで確かめた。追加55,256 bytes、合計2,535 source。各source entryのrevision・sha256とcontinuation_acquisition_attempts（2026-10-22の5件）から辿れ、調査ノートのinitial_source_idsに追加前の束を残した。画像のalphaは標準libraryのzlibでPNGを復号して数えた（session内の補助script、恒久保存はしない）。実行・配信buildとの同一性は未確認。

同じ2026-10-22の続きで、資料未到達だったMETEORITE（PC-6001、catalog-92b336d4ec60509f）の資料を5件取得した。著者が示した紹介page http://p6ers.net/hashi/bm198909.html（PC-6001の第三者archive、Hashi）と、同siteのdownload index http://p6ers.net/hashi/p6programs.html（METEORITEの項がmeteorite.lzhへlink）、配布archive http://p6ers.net/hashi/archive/meteorite.lzh（14,696 bytes、sha256 d6f1f799…、LHA -lh5- level 2）のmember 3つ（meteorite.txt 3,328 bytes、readme.txt 5,827 bytes、meteorite.p6 2,574 bytes）を保存した（`curl -sL --fail --max-time 60`でHTTP200）。archiveはuvで作った一時環境のlhafile 0.3.1で展開した（session内の補助、恒久保存はしない）。テープ音のmeteorite.wav（344,304 bytes）は保存していない。合計2,540 source。routeとsurvey noteのsource_idsへ接続し、noteには元のroute探索の状態をroute_changeとして残した。listingのDATA行はテープイメージの中の文字列と一致したが、tokenに変わったBASIC命令の部分は照合していない。

2026-11-05の継続で、同日にカタログへ追加したPILEUP（catalog-8fba9ee433696021）とPARALLAXIA（catalog-cce48e4d55a563f6）の資料を27件（ルートREADMEは2作品で共有するので新規26件）取得した。ローカルクローン /home/cs8k/github/agentic-gamedev-games がリモートHEAD f30b52a1707282b1559f7bae1fc301925612f5a6 と一致することを `git ls-remote` で確かめ、そのcommitのGit blob（`git show <commit>:<path>`）を読んだ。選んだのは、ルートREADME.md、PILEUPのdocs/pileup/README.md・index.html・core.js・main.js、PARALLAXIAのdocs/parallaxia/README.md・index.html・src/main.js・src/sim/の18ファイルで、描画・音・検査道具・設計文書は保存していない。source_idは既存と同じく `{url}@{revision}:{path}` のSHA-256の先頭20桁、payloadはgzip（mtime=0）+base64。各targetのroute、continuation_acquisition_attemptsの記録、repositoriesの `agentic-gamedev-games@f30b52a` を足した（既存の `agentic-gamedev-games` はfd55b36のまま）。
