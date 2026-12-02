# 2026-12-02（第478回）・都公報・dasasp03の新ドメイン発見（tokyoto-koho.metro.tokyo.lg.jp・dasasp03.i-repository.net）と開札12-02結果未掲載確認の記録

## 実施結果

- **完了・全検証PASS。新規sourceなし＝総数2,165件不変・INDEX変更なし。** minor-backlog更新（M-009/M-014/M-016第478回追記・**M-017起票**）＋本ノート＋履歴bulletをmainへ反映。README.md不変（第431回移行後の新運用どおり）。開始HEAD=b44b497d（第477回・push前list_commits再照合で並走なし・JST 2026-12-02 15:50実行・水曜）。
- 本回は四河川の新sourceはなかったが、**第476回以降3回連続で「DNS遮断（curl 000）」と記録されていた都公報（tokyoto-koho.jp）と都公文書館デジタルアーカイブ（dasasp03.archives.metro.tokyo.lg.jp）が、実はドメインごと消失（NXDOMAIN）しており、それぞれ移転先の新ドメインで稼働していることを発見**した〔確認: Google DoH・Cloudflare DoH双方でStatus=3（NXDOMAIN）・新ドメインで200応答〕。

## 成果①: 都公報の新ドメイン特定と18680・18681号の発行確認（回送課題②解消）

- **旧: www.tokyoto-koho.jp はNXDOMAIN**（Google DoH dns.google/resolve・Cloudflare DoHともStatus=3・AuthorityはjpのSOA＝ドメイン自体の消失。第476〜477回の「DNS遮断（000）」の正体はこれ〔確認〕。ただし第472回（JST 12-02 午前）には旧ドメインで200を観測済みのため、消失の時点・意図は特定できず断定しない）。
- **新: `https://www.tokyoto-koho.metro.tokyo.lg.jp/` が200（23,004B）で稼働**〔確認〕。`files/koho/y2026/18680.pdf`（473,189B）が旧来と同一パス・同一バイトサイズで取得可。`search.php`（月目録検索・令和3年9月分〜令和8年8月分）も200。
- **18681号は未発行**（新ドメインのルート頁に「定刊18680号 令和8年12月02日(水)」・`files/koho/y2026/18681.pdf` は404）〔確認〕。18680号PDFは画像系でテキスト層抽出不能（第472回と同型・human判読系回送）。
- **旧ドメインURLからのリダイレクトは存在しない**（NXDOMAINのため到達不能）。ただし**INDEX.md（2,165件）に旧ドメイン `tokyoto-koho` の直接引用は0件**（grep確認）＝既存source本文への影響は軽微と推定されるが、source本文側の全数確認は次回以降（M-017起票）。

## 成果②: 都公文書館デジタルアーカイブの新ホスト dasasp03.i-repository.net の発見

- **旧: dasasp03.archives.metro.tokyo.lg.jp はNXDOMAIN**（DoH双方でStatus=3・Authorityはplala.or.jpのSOA）〔確認〕。第466回まで稼働していた掃引レシピの前提が失われた。
- **新: `https://dasasp03.i-repository.net/il/meta_pub/G0000002tokyoarchv00` が200（52,969B）**で「東京都公文書館デジタルアーカイブトップページ」が稼働〔確認〕。**DB入力頁 G0000002tokyoarchv01（江戸明治期史料トップ）等も200**、ルート頁から v01/v03/v04/v07/v13/v16/v17 のリンクと検索フォーム（form action=`sresult`・`IS_KEY_S1`キーワード・`IS_CHK_OR_S2`でDB複数選択）を確認。
- ただし**POST検索（sresult）は仮パラメタ構成ではエラー画面**（「トップページエラー画面」20,262B）＝**検索レシピの再構築が次回の一手**。本サイト側 www.archives.metro.tokyo.lg.jp は本セッションも403（WAF）。
- **M-016（高田村残約874件・江戸各郷村図・府内沿革図書絵図残図幅）は新ホストでのレシピ再構築後に実施可能になった**＝次回最優先課題群の一つ。

## 陰性・回送（第479回課題・優先順）

1. **開札12-02（GOV-148系・調節池広域整備検討委託その2）入札結果確認＝最優先**（本実行時点JST 15:50で kensetsunews/archives/1307376 はwww付き-L取得でも公告記事のまま「入札結果・落札」語0件・都財務局kekka.htm 403・nikoukei 000・unified_search（web・news）でも結果記事なし。12-16 GOV-582も）。
2. **都公報18681号の発行確認（新ドメイン www.tokyoto-koho.metro.tokyo.lg.jp で実施可能に）・18680号本文（human判読系）**。
3. **dasasp03.i-repository.net のPOST検索レシピ再構築→M-016掃引**（高田村残件・雑司ヶ谷村残件・江戸各郷村図・府内沿革図書絵図残図幅・残り字名水系語）。
4. M-009 nabunken残巻（本セッションはルート頁200だが `/ja/search`・`/en/47321` は404（974B）＝第471回の404形式と同じでレコード頁・検索URL形式の変化〔観察〕。M-013で特定済みのPOST形式（authenticity_token）の再試験を含む）。
5. M-017（本回起票）: 都公報旧ドメイン消失の既存sourceへの影響確認（source本文の旧URL全数確認・Wayback収蔵確認・新ドメインへの置換判断）。
6. 監視系継続: 暗渠ハンター42518599=74,822B・2026-11-28不変・Natrium canal_lot移転先200・61,979B不変（M-014）・西武walkinghiking 200（50,777B）で水窪川文言なし=12-19実施後ウォッチ・吉冴研DNS遮断・ro-daはルート200/264Bのstub継続（第476回観察どおり・catalog/search 404）。
7. human判読系（GAZ-201〜216画像・GOV-675〜689図面・MAP-246〜257・都公報18679/18680号本文・PAP-084〜187本文・M-011/013等）は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。

## 見送り（ノート記録のみ）

- 東京都水道歴史館の累計来館者100万人突破（2026-11-16達成・乃村工藝社PR TIMES 2026-11-24配信・産経pressrelease掲載）＝四河川（千川上水・谷端川・水窪川・弦巻川）への言及なし・既収録の水道歴史館関連（GOV-064〜066・MAP-209〜215等）に影響する新情報もなし＝source化せず〔確認: 本文全文〕。同館の『上水記』所蔵など既知情報の再構成のみ。
- 神田川・環状七号線地下調節池インフラツアー（2027-01-09〜02-28）のtravelspot・entamerush・newscast・anemo各記事＝GOV-684（都建設局プレス・2026-11-02）の内容再構成（バスプランの実施日詳細はあるがGOV-684本文に含まれる情報）＝source化せず。
- 建設通信1313470「環七地下河川整備へ基本検討」＝GOV-582で公告既収録・deltaなし。1316895（上野警察署等4件の落札報道）はGOV-683（妙正寺川取水施設46.1億円）で第473回既収録。

## 技術メモ

- ①「curl 000＝DNS遮断」と記録する前に **DoH（dns.google/resolve・cloudflare-dns.com/dns-query）でStatusを確認**すると、遮断（ローカルDNS不能）とドメイン消失（NXDOMAIN）を区別できる＝本回の2大発見はこの手順による。②NDL title基準値は不変（千川上水117・谷端川31・水窪川9・弦巻川2・田柄川8・千川387・`https://iss.ndl.go.jp/api/opensearch?title=<語>`は-L必須：なしだと303で0バイト〔第477回レシピの補足〕）。③kensetsunews.comはwww付き-Lで取得可（.com直は301）。④都公報新ドメインの目録検索 search.php は令和3年9月〜令和8年8月分の月目録対象＝18680/18681号の検索対象外（本文PDF走査はhuman判読系）。

**この定期タスクは更新可否にかかわらず継続（停止しない）。**
