# 第806回（2026-12-15実行）: 監視系一式の不変確認（NDL any=値が第714回計測値と完全一致）・都公文書館クロス検索5語再試行も全遮断・新規候補群の全件deduche（ToMuCo・jmapps・昭和館・adeacほか）

調査日：2026-12-15。開始HEAD=7db733cc（第805回・後追い着地・push前にlist_commitsで並走なし確認済み）。前半は都公文書館クロス検索GETレシピによるM-259③遮断語の再試行、中盤はNDL OpenSearch（any=形式）の全件計測と監視系一式の確認、後半はミュージアムコレクションAPI系（ToMuCo・jmapps・ro-da・昭和館・adeac）とweb検索新規候補の掃引・deduche。**新規sourceなし・README.md（docs/現時点で重要なこと.md）は昇格ゲート3条件未達につき更新なし**。

## 成果1: 都公文書館クロス検索・遮断AND語5語の再試行〔陰性: 653字フォーム頁応答〕

- GETレシピ（https://www.archives.metro.tokyo.lg.jp/list?cls=cross&secIdx=0&c12_a=1&c12_l=1&dispnum=100&sort=1&order=1&ANDOR=0 + chkCls=collection_01,03,04,05,06,07,09,10,11,12,13,15,16,17×14種 + c12_f=URLエンコード語&pn=1）で「千川上水」「谷端　放水路」「音羽　湧水」「千川　灌漑」「目白　池」の5語を再試行〔確認: 応答文字数〕。**いずれも653字フォーム頁応答＝全遮断**。M-259③残16語は状況不変のまま回送（本回の再試行は上記5語のみ）。

## 成果2: NDL OpenSearch（any=形式）の計測＝第714回値と完全一致〔確認〕

- NDL OpenSearch（https://ndlsearch.ndl.go.jp/api/opensearch?any=語&cnt=20）のany=形式で計測（1回timeout後の再試行で成功）: **千川上水223・谷端川52・水窪川27・弦巻川10・田柄川18**〔確認: totalResults〕。**第714回（2026-12-11）のany=値（223/52/27/10）と完全一致＝不変**。最近の記録にある「117/31/9/8/2」は別計測形式（タイトル検索）の基準値で、any=全件計測とは別系統〔観察: 計測形式の取り違え注意〕。
- 谷端川52件・千川上水・田柄川の全タイトル抽出→**全件既収録**〔deduche〕: まち歩きアルバム・旧谷端川の橋の跡を探る・第二田柄川幹線DO-Jet 2編（[PAP-130](../sources/papers/PAP-130.md)/[PAP-131](../sources/papers/PAP-131.md)）・臼田捷治2026『池袋木賃アパート生活5年のあとさき』（第76回bullet既網羅）ほか。

## 成果3: ミュージアムコレクションAPI系の掃引〔全件deduche・陰性〕

- **ToMuCo API（museumcollection.tokyo・開通）**: 雑司ヶ谷/高田/音羽/護国寺/目白/池袋/千早/神田川/江戸川橋で掃引〔確認: API応答〕。東京実測図第八号＝[MAP-278](../sources/maps/MAP-278.md)、目白地図十九号ノ四＝[MAP-279](../sources/maps/MAP-279.md)、墓所水路・池袋旧公園・おとめ山湧水スライド＝[GOV-789](../sources/gov/GOV-789.md)、駒塚橋slide＝[GOV-799](../sources/gov/GOV-799.md)で**全て既収録**。「水窪」は駿東郡水窪村（管外ノイズ）、「弦巻」は弦巻小学校（世田谷・ノイズ）、「谷端」は0件〔確認〕。
- **jmapps gateway（開通）**: 「谷端川」1件＝入間市博物館蔵『生活と文化』第24号（[PAP-026](../sources/papers/PAP-026.md)/[PAP-115](../sources/papers/PAP-115.md)既収録の別所蔵）、「水窪川」＝東京人2020年10月号№430（第49回ノート既網羅）、「千川上水」390件＝既掃引済みレーン〔deduche〕。
- **ro-da水道歴史館API**: SrBook count=4,128＝不変〔確認〕。
- **昭和館デジタルアーカイブ（search.showakan.go.jp）**: GET keyword検索は絞り込み無効（全件応答）＝本レーンでは検索不可〔確認〕。新着は2026-10-25石川光陽写真359点公開だが検索手段なし→M-260⑮へ。
- **adeac toshima-history**: 最新NEWS 2026.3.31（約363点追加）＝既掃引済み・新規なし〔確認〕。

## 成果4: web検索新規候補の全件deduche〔陰性〕

- **ankyo.chikyu-kagaku 水窪川part.2**（2023-03-27）＝[BLOG-037](../sources/blogs/BLOG-037.md)にpart.2追記済み（2026-11-12）。護国寺石橋＝水窪川橋移設説も護国寺リサーチセッションで既知〔deduche〕。part.3のURLは検索でも未特定（404）。
- **wanderxwonder ikebukuro-ankyo-walk-20260923**＝[BLOG-054](../sources/blogs/BLOG-054.md)、**bunshun 50033**＝[BOOK-005](../sources/books/BOOK-005.md)/[BOOK-010](../sources/books/BOOK-010.md)、文春88508/88509＝既収録〔deduche〕。
- **建設通信新聞1318055**（2026-12-04・都財務局 調節池広域整備検討その2・日水コン落札・神田川流域含む）＝[GOV-148](../sources/gov/GOV-148.md)に第515回で既収録〔deduche〕。
- 雑司ヶ谷研究4＝[PAP-016](../sources/papers/PAP-016.md)/[PAP-249](../sources/papers/PAP-249.md)既収録・血洗いの池＝[ORG-039](../sources/org/ORG-039.md)・glifeweb＝ORG-039・地図豆9-1＝[BLOG-068](../sources/blogs/BLOG-068.md)・miwa3k坂道探訪＝既収録複数〔deduche〕。
- **river-map.org豊島区頁**＝四河川文言なし〔陰性〕。
- 不通・遮断: **catchball.website**（2025-09-21音羽児童遊園）network failure・**mosumi100.blog.fc2.com**（椿山荘）653遮断・**t-ramsar-k** 404・**kawawalk金井窪村境/金井窪の水路**＝blog.goo.ne.jpセッション全体不通（金久保沢自体は[GOV-687](../sources/gov/GOV-687.md)/[BLOG-411](../sources/blogs/BLOG-411.md)既収録）→M-260⑬へ。
- **blog.goo.ne.jpはセッション全体がnetwork failure**（夢七雑録も不通）〔確認〕。

## 遮断レーンの再試行（M-259①ほか）

- **J-STAGE本文PDF**: 島野2025（jagh.67.447）network failure＝不通継続（M-259①）。
- **Natrium update.html**: 404（自レーン遮断継続・並走レーンとのレーン差は既知）。
- **かんさつ会?cat=20**: 653字遮断。
- **gesui 20261216edasen**: 653遮断（12-16発行前なので未到来扱い）。

## 共通ウォッチ（第806回・詳細はM-259/260）

- 暗渠ハンターmirror（lotus62ankyo.blog.jp）最新2026-12-13「秋以降の地元暗渠イベントふりかえり」不変・bunji-yosui.org最終更新2026.12.10不変・shibukugi.tokyo令和8年12月15日「今後の会議予定を更新」＝既知（第803回記録どおり）・Commons Category:Senkawa waterworks 11ファイル不変・senkawa.jp topics最新2026.05.22（第34回ふるさと千川まつり）不変・gesui news頁最新報道発表2026-11-12（技術開発推進計画2026）不変・都公報18690号（12-16〜）・環七開札12-16結果・西武12-19は未到来。
- **GOV-124監視（神田川流域整備計画決定版）**: kensetsu神田川流域頁（https://www.kensetsu.metro.tokyo.lg.jp/river/seibi/kanda）を開通確認（3,957字）、「変更」「意見募集」「パブリックコメント」「令和8」の文言なし＝変更原案パブコメ進行中の様子なし〔確認〕。検索で検出したmy.metro「河川整備計画（変更原案）についてご意見を募集します」（20260428）の対象河川は未確認のまま→M-260⑯へ。

## 残課題（M-260へ引継ぎ）

①J-STAGE本文PDF（島野2025不通継続・別環境か現物での確認も視野）②GOV-991〜1024詳細頁pkey取得 ③残遮断AND語16語（「谷端　放水路」「音羽　湧水」「千川　灌漑」「目白　池」「音羽　橋」「池袋　池」「池袋　下水」「目白　下水」「谷端　湧水」「池袋　用水」「千川　湧水」「弦巻　放水路」「池袋　放水路」「目白　用水」「目白　橋」「池袋　橋」・653字/フォーム頁応答のまま遮断継続・時間帯差を狙う）④共通ウォッチ（gesui 20261223edasen〜・都公報18690号=12-16以降・環七開札12-16結果〔GOV-582系・最優先〕・西武12-19実施後〔水窪川関連イベント〕・NDL any=値223/52/27/10/18・jpsearch・Natrium・暗渠ハンターmirror・かんさつ会・bunji-yosui.org・shibukugi.tokyo・Commons・senkawa.jpお知らせ頁）⑤かんさつ会?p=パーマリンクID特定（RSSはXML形式で読み取り不可）⑥ORG-089レポート本文URL ⑦BLOG-641画像判読・玉川上水ウォッチ（第5回定例会2027年3月推定）・中村2009 ⑧寅さん歩wpage5144.pdf ⑨M-256〜259残項目の引継ぎ（M-256①「新・豊島風土記」図録現物・②半五郎掲載の東部/西部特定・BOOK-420本文・長谷川良信記念館senkawa2026レポート・配布資料公開の有無）⑩GitHub search_code継続監視（陽性結果はパスのotowa帰属確認必須・再不調時は第794回ノートのdeduche代替レシピ）⑪get_file_contentsの安定性監視（第806回も389KB全文取得可）⑫GOV-1021〜1024新規記録群の詳細頁pkey ⑬kawawalk金井窪村境・金井窪の水路の2頁再試行（blog.goo.ne.jpセッション不通）⑭catchball.website音羽児童遊園頁再試行（network failure）⑮昭和館デジタルアーカイブの絞り込み検索手段（GET keywordは全件応答・石川光陽写真359点の四河川関連有無確認も）⑯my.metro「河川整備計画（変更原案）についてご意見を募集します」（20260428）の対象河川特定（GOV-124関連）。この定期タスクは更新可否にかかわらず継続（停止しない）。
