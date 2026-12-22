# 第964回（2026-12-22）定期調査の記録

## 概要

- 新規sourceなし。昇格ゲート3条件（OQ解決／同時代一次史料の直接確認による通説更新／複数文書波及）未達でREADME.md・ストック正本は更新せず。
- 開始HEAD 44990155（第963回完了・2026-12-22T21:04:57Z）。反映直前にlist_commitsでHEAD再確認し不変（並走なし）〔確認〕。
- 本回の進展: ①都公文書館クロス検索AND語3語が0件陰性確定（M-413回送項の部分解消） ②読売OYTNT50076のWaybackスナップショット存在をavailability APIで確認（timestamp特定） ③国立公文書館API・CiNii opensearchが本セッション開通し基準値一致 ④nikoukei落札金額は会員制でデジタル手段枯渇と整理。

## 成果1: 都公文書館クロス検索AND語掃引 — 3語陰性確定・8語回送

- GETレシピ: https://www.archives.metro.tokyo.lg.jp/list?secIdx=0&cls=cross&pn=1&c12_a=1&c12_l=1&c16_l=2&c18_l=2&c22_l=2&dispnum=100&c12_f=「URLエンコード語」&chkCls=collection_01〜17（14区分）で検索結果頁を直接GET〔確認〕。陽性対照「千川　樋」=67件でレシピの正常性を確認。0件時はフォーム頁（約7,460字）が返るため0件サインとして識別。
- **0件陰性確定3語**〔確認〕: 「谷端　水車」「水窪　開渠」「谷端　谷頭」＝いずれも0件。
- 「池袋　用水」=3件＝「防火用水利施設（貯水槽）ニ関スル件」（昭和14年・３２１．Ｆ６．１４,(3)）で、[GOV-1028](sources/gov/GOV-1028.md)成果②・GOV-1020成果④-1と同一記録の再確認＝新規なし〔確認〕。
- 653遮断で回送8語: 「水窪　取水」「谷端　開渠」「谷端　分水」「千川　分水」「千川　水車」「谷端　用水」「千川　井戸」「水窪　井戸」→M-414へ。

## 成果2: M-413回送項処理 — 読売スナップショット存在確認・nikoukei会員制で手段枯渇

- **読売OYTNT50076（2025-02-17・雑司ヶ谷幹線立坑工事記事）**: archive.org/wayback/available APIで**スナップショット存在確認**（timestamp 20250217202106・status200・URL: http://web.archive.org/web/20250217202106/https://www.yomiuri.co.jp/local/tokyo23/news/20250217-OYTNT50076/）〔確認〕。本文取得はweb.archive.org直接頁（https形式・id_形式とも）がnetwork failureで不通。次回の一手: id_形式再試行→M-414へ。
- **nikoukei 013804766（雑司ヶ谷幹線再構築その11落札）**: 落札金額は「ログインまたはHP会員登録(無料)」表示で会員制＝デジタル手段枯渇〔確認〕。ORG-012に落札者（北立建設工業）・工事場所（雑司が谷3丁目・南池袋3丁目）は既に直接確認済み。残る金額のみ→現物待ち相当と整理。
- 島野2025本文PDF: https://www.jstage.jst.go.jp/article/jagh/67/447/_pdf および /_pdf/-char/ja とも404＝通算207回不通（URL形式再特定の余地あり）。
- PAP-370本文PDF（http://ud.t.u-tokyo.ac.jp/research/thesis/assets/masato_ito_summary.pdf）不通＝通算168回〜。
- その他の回送項: J-STAGE webapi=404不通・kanda_125=network failure・kensetsu文書000066846=653・都公報増刊101part01=network failure・18695-01=404（未発行扱い）・gesui edasen 20261223=653／20261224=404・Wayback CDX kawawalk=不通・adeac iwasebunko catalog「極楽水」=0件。
- 隆慶橋M-402: 第六建設頁不変・go2senkyo松平投稿=[BLOG-671](sources/blogs/BLOG-671.md)既知・公式確認未達のまま。

## 国立公文書館API・CiNii opensearch開通 — 基準値一致

- 国立公文書館API: 千川上水1件・谷端川9件・弦巻川0件・水窪川25件（全て静岡天竜川水系）＝[GOV-135](sources/gov/GOV-135.md)の計測値と完全一致・増分なし〔確認〕。
- CiNii opensearch: 谷端川9・千川上水30＝基準値一致・増分なし〔確認〕。CiNii「千川」全件646件の主要構成はクロヒョウGIS（PAP-084/134系）・千川増強幹線（PAP-059系）で既収録。

## 監視系（共通ウォッチ）— 基準値どおり

- NDL title: 千川上水117✓・谷端川31✓・水窪川9✓・弦巻川2✓・田柄川8✓。NDL lab（size=1レシピ）: 千川上水496・谷端川133・水窪川380・弦巻川54・田柄川87・雑司が谷99✓。
- ro-da API q=千川: SrBook31・SRPhoto16・SRMap1・SrDocument1✓・谷端川/水窪川/弦巻川=0✓（q=は事前percent-encode）。kamihaku千川=1件✓・gateway.jmapps=820件✓。昭和館千川上水=図書15+映像1+雑誌1✓。jmapps練馬「千川上水」=378件不変✓・jmapps板橋=HTTP500遮断。
- decn wp-json 最新id 192515（12-23 06:00）＝新着あり: 神田川hit最新は191970（12-18）＝[GOV-1074](sources/gov/GOV-1074.md)既収録・雑司ヶ谷/谷端川/千川=0件✓。kensetsunews=network failure×2→1325832維持扱い。
- Natrium update.html 32,668字✓・canal_lot 5,015字✓・kanzyou7.com 584字（12/18）✓・senkawa.jp/topics 618字✓・bunji-yosui.org 4,852字✓・shibukugi.tokyo 974字（12-21）✓・武蔵学園100nenshi Index 772字✓・かんさつ会17,817字✓・暗渠ハンター9,219字（12-21高円寺・四河川文言なし）✓。
- **第六建設kasen-seibi 5,738字・更新2025-12-26不変**: 隆慶文言＝新隆慶橋〜新白鳥橋護岸整備＋白鳥橋架け替えのみ＝**隆慶橋撤去の公式文言なし（M-402継続）**〔確認〕。
- 653遮断: 環七1_haifushiryo（653字維持扱い）・神田川minutes（653字維持扱い）。
- news_search 6語（谷端川・弦巻川・水窪川・千川上水・雑司ヶ谷幹線・環状七号線地下調節池・recency8日）＝noiseのみ0件✓。

## 陰性・見送り

- **だんじょの水（護国寺）**: repo内grep 0件だったが、調査の結果**京都・山科の護国寺（山科檀林・元禄3年1690年用水工事・地下鉄工事で枯渇→復活）で管外**と判別〔確認〕。ameblo gokokuji5594（2011-11-06）・temple.nichiren.or.jp等すべて京都側の記述で、東京・護国寺の湧水とは別物。
- view.tokyo ?p=77783（環5雑司ヶ谷工区2026-03-15撮影・立杭築造工事の令和8年7月16日迄延期を確認）＝四河川文言なし・BLOG-682/683既拾いで見送り。
- アーバンライフ東京（urbanlife.tokyo/post/21021/・2022-11-07・黒沢永紀・雑司が谷記事）＝「谷」=弦巻川谷戸説・池袋西口の池水源・「昭和の初め暗渠化」のloose claim＝既知事実の再構成で見送り。
- CiNii「千川」646件＝クロヒョウGIS（PAP-084/134系）・千川増強幹線（PAP-059系）既収録。浦島茂世「東京人」=BOOK-080既収録・4travel 12046659=第535回既収録確認・sanpoo谷端川記事=BLOG-414既収録・みちくさ学会井戸記事=BLOG-640既収録・ToMuCo雑司ヶ谷=GOV-789/MAP-005/245/278/283既収録。
- 日本女子大・薬袋研究室の雑司ヶ谷霊園150年講座（2025-02-22・jyukyo.net/news/12922/）＝四河川文言なし見送り。

## 回送（M-414）

- 都公文書館遮断AND語8語（水窪 取水・谷端 開渠・谷端 分水・千川 分水・千川 水車・谷端 用水・千川 井戸・水窪 井戸）
- pkey索引レーン・都公報増刊101part01・18695-01・gesui edasen・kanda_125
- nikoukei金額（現物待ち相当）・kensetsu文書000066846
- Wayback CDX（kawawalk・読売id_形式再試行）・adeac極楽水mp番号
- 島野2025本文PDF通算208回〜・PAP-370通算169回〜
- 隆慶橋M-402・INDEX.md再生成（clone環境限定）・minor-backlog分割（clone環境限定）・共通ウォッチ

## repo操作

- 開始HEAD 44990155（第963回完了）。push前にlist_commitsでHEAD再確認し不変（並走なし）〔確認〕。本ノート＋更新履歴prependを1コミット、第963回ノート削除を別コミット（1世代前慣行）。
