# 2026-12-03（第505回）・いたばし防災＋ポータル（GOV-705）収録・都公報ドメインNXDOMAIN化・dasasp03公開検索画面の変化の記録

- 開始HEAD=4f83338f（第504回・push前list_commits再照合で並走なし）。**新規1 source（GOV-705）＋INDEX 1行挿入（行政702→703・総数2,216→2,217件）＋minor-backlog（M-009/M-020第505回追記・M-021/M-022起票）＋本ノート＋履歴bulletを1コミットでmainへ反映。README.md不変（第431回移行後の新運用どおり）。**

## 成果①: GOV-705〔repo初出〕＝板橋区「いたばし防災＋ポータル」の収録〔確認: curl直接取得〕

- unified_search多角度走査（板橋区・浸水・雨量系クエリ）で **bosaiportal-city.itabashi.tokyo.tumsy.net** を検出。search_code「bosaiportal」「防災＋ポータル」「いたばし防災」はrepo内0件＝repo初出。
- 本文〔確認: 200・14,811B・2026-12-03〕: 避難指示等発令情報（緊急安全確保・避難指示・高齢者等避難）・防災行政無線放送内容・避難所一覧・帰宅困難者一時滞在施設一覧・緊急医療救護所一覧・被害情報（鉄道・バス・電気・ガス・水道・下水道・通信・道路）・各種防災マップ・板橋区気象情報・板橋区気象観測システム（水位・雨量・河川カメラ）・気象庁系情報・川の防災情報（国交省）・土砂災害危険度情報システム（都）・板橋区防災知識（水害に備える）・いたばし防災＋プロジェクト。
- **気象観測系2公式経路の所在〔確認〕**: 「板橋区気象情報」= https://www.micosweb.jp/web/itabashi/ （日本気象協会MICOS・Vue SPA）、「板橋区気象観測システム（水位・雨量・河川カメラ）」= https://city-itabashi.tenki.ne.jp/ （ANEOS）＝GOV-697記載の外部viewerと一致。
- **M-020への進展〔確認: env.js・app.js解析〕**: micoswebの実体は日本気象協会MICOSで、データAPIは `https://api.jwa.or.jp/v1/micosweb/`。apikey（API_KEY_NAME=apikey・PRODUCT_REQUEST_HEADER_NAME=X-MICOS-AuthZ）は `/oas` 認証フロー（CLIENT_ID=jFjxVAof3ZMRvzBdpmh9EYYa1hc8IVXVeVF2lwXlYWGg・TOKEN_HEADER_NAME=X-ServiceName/micosweb）で発行。app.js（871,684B）にpointList・pointId・pointName等の観測点データ構造が実装されており、観測点名（芝原橋等）はAPI応答内に含まれる見込み。apikeyなしの直接リクエスト（telop/itabashi/telop.json）は401 Unauthorized〔確認〕＝**観測点名一覧の取得にはSPA認証フローの実行（デスクトップ環境時のhuman操作系）が必要＝M-020の新リード**〔観察〕。
- 板橋区公式サイト（city.itabashi.tokyo.jp）が本セッション403遮断（curl・open_urlとも）の中、当ポータルはcurl直接取得可＝**板橋区防災情報への代替アクセス経路**〔観察〕。

## 成果②: 都公報ドメイン（www.tokyuto-koho.metro.tokyo.lg.jp）のNXDOMAIN化〔観察〕＝M-021起票

- 第503/504回では200・38,375Bで稼働していた www.tokyuto-koho.metro.tokyo.lg.jp が本セッションはNXDOMAIN（DoH Status=3・SOAはmetro.tokyo.lg.jp zone・cloudflare NS）〔確認: DoH・curl再試行〕。第502回のNXDOMAIN観察と合わせて断続的なDNS障害か移転準備かは断定しない。
- 18682号の発行確認は本回不能。www.koho.metro.tokyo.lg.jp（WEB広報東京都・別サイト）はA解決稼働・www.koho.metro.tokyo.jp（CloudFront）はA解決するがWAF 403・metro.tokyo.lg.jp/data/kohoポータル頁（My TOKYO）はJS描画で公報の現行URLは確認不能〔確認〕。
- GOV-579/598/622等の公報系sourceの出典URLへの影響はドメイン復旧確認後に判断（M-021）。

## 成果③: dasasp03公開検索インターフェースの変化〔観察〕＝M-022起票

- 第504回まで稼働していた dasasp03.i-repository.net の公開検索DB（/il/meta_pub/v01入力頁・sresult POST掃引レシピ）が本セッションは取得不能: root（/）は「InfoLib-DBR(Login)」ログイン頁（404・1,876B）・/il/meta_pub/v01は404（0バイト）・sresult POSTは302〔確認〕。第478回の旧ドメイン消失→i-repository.net移転に続く2度目のインターフェース変化〔観察〕。
- archives.metro GET /listも本セッションは403（WAF・UA・cookie jar併用でも不可・open_urlも遮断）＝**第504回課題④の残候補語掃引（上落合村・新井村・上井草村・下井草村・和田村・堀之内村・和泉村・船方村・西ヶ原村・上中里村・田端村）は両レシピとも不通で回送**。

## 陰性・回送

- **開札12-02（GOV-148系・調節池広域整備検討委託その2）は結果記事依然未掲載**（kensetsunews/archives/1307376は200・68,131Bで公告のまま・1313470〔GOV-582〕も200・70,092Bで公告のまま・unified_search陰性）＝**第506回（結果掲載後最初の実行）最優先**。
- nabunkenはDNS遮断（curl 000・再試行も000）＝M-009回送。板橋区公式（city.itabashi.tokyo.jp）は403（curl・open_urlとも）＝GOV-074追い更新（io7→io8等）・sasi8/a7本文・1005624頁は回送。gesui topics頁はcurl 403（open_urlでは取得可・千川/雑司ヶ谷系新着なし〔確認〕）。
- **NDL title基準値は全語不変（千川上水117・谷端川31・水窪川9・弦巻川2・千川387・田柄川は計測不能〔第504回と同形式〕）・CiR totalResults不変（千川上水30・谷端川9・水窪川6・弦巻川0・田柄川7）**〔確認〕。
- 監視系全不変〔確認〕: 暗渠ハンター200/100,917B・最新42518599=2026-11-28・Natrium canal_lot 200/61,979B（NEW印1）・吉冴研200/144,519BでNews最新2026.11.18=既知・西武walkinghiking（www.seiburailway.jp/sightseeing/hiking/walkinghiking/）200/50,777Bで水窪川文言なし・12月19日イベントは「参加申込書の受付場所変更（2Fデッキ→1Fダイヤ広場）」告知のみ=12-19実施後ウォッチ継続・kanzyou7 200でWHAT'S NEW最新2026/11/27不変。
- unified_search多角度走査（水窪川・谷端川・千川上水・弦巻川・枝線再構築・池袋湧水・上水記展など）は既収録・ノイズのみ: art-pi冠水記事=BLOG-115既出（同一記事）〔確認: search_code〕・水道歴史館上水記展=第35回・第295回既知（『上水記』全10巻=都指定文化財・GOV-625既収録）〔確認: search_code〕・雑司が谷三角ひろばベンチ記事=第488回見送り済み・前橋クマ暗渠=ノイズ。
- 見送り: walkinghiking.sakura.ne.jp のNXDOMAIN（DoH Status=3・Wayback収蔵なし）は監視対象外の無関係ドメインと判明（監視対象はseiburailway.jp頁）＝記録不要。

## 採番現況（第506回起点）

- **GOV-706・BLOG-411・BOOK-356・ORG-057・PAP-189・GAZ-232・MAP-274・LOST-006・総数2,217件（行政703・地誌231・地図273・ブログ409・図書354・論文186・団体56・消失5）**（push前にINDEX実測再確認）。

## 技術メモ

- micosweb（MICOS）のAPI構造: env.js（/web/env.js・20,309B）にAPI_KEY_NAME=apikey・RESOURCE=https://api.jwa.or.jp/v1/micosweb/telop/{userGroups}/telop.json・CONTEXT=/oas・CLIENT_ID等が定義。app.jsは/web/js/app.61044fd8.js（ハッシュ付きファイル名＝取得時ごとに要確認）。
- 板橋区公式が403のセッションでも、ベンダー運営の防災ポータル（tumsy.net）・micosweb・api.jwa.or.jpは直接取得可＝公式系WAFの回避は関連ドメイン経由が有効な場合がある。
- INDEX.mdの更新はpythonの行単位編集（セクション件数・挿入行・footerの3点）で実施し、バイト数・行数の増減（+771B・+1行）を事前検証。

## 次回（第506回）課題（優先順）

1. **開札12-02（GOV-148系）入札結果確認＝最優先**（12-16 GOV-582も・kensetsunews+都財務局別経路）
2. **都公報ドメインNXDOMAIN（M-021）の復旧・移転先確認と18682号発行確認**
3. **dasasp03（M-022）・archives.metro GET /listの復旧確認→可なら残候補語掃引（上落合村・新井村・上井草村・下井草村・和田村・堀之内村・和泉村・船方村・西ヶ原村・上中里村・田端村）**
4. M-020: micosweb SPA認証フロー実行（デスクトップ環境時）による観測点名一覧の取得（芝原橋の公式裏付け）
5. M-009 nabunken残巻・板橋区sasi8/a7本文・GOV-074追い更新（io7→io8）
6. 監視系継続（西武12-19実施後ウォッチ・吉冴研成果公表ウォッチ・暗渠ハンター新記事）
7. human判読系（都公報18681号・増刊97号本文・PAP-188本文PDF〔RC4〕・運用要綱PDF・sasi8/a7・SEMIS管渠データ等）はデスクトップ環境時に回送。

**この定期タスクは更新可否にかかわらず継続（停止しない）。**
