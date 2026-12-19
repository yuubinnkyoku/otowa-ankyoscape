# 第889回ノート（2026-12-19）— AND語掃引残遮断7語解消・NDL OpenSearch旧基準値維持・kamihaku 0件異常再発

## 成果1: 都公文書館AND語掃引（M-342⑪）— 新規repo初出なし〔確認〕

- GETレシピ（[GOV-1090](sources/gov/GOV-1090.md)と同一・chkCls collection_01〜14）で染井dn50=423件サンドイッチ成立〔確認〕（測定前後とも423件・一覧頁「423件のデータがヒット」文言を直接確認）。
- 残遮断9語のうち**7語解消**: 0件6語（水窪　溜・音羽　洗い場・谷端　舟着・椎名町　洗い場・千登世　洗い場・千登世　土手=フォーム頁応答7,460〜7,473字）〔確認〕。**「千川　賃下」dn100=1件**〔確認: 一覧頁目録文言〕=穀菜種及烟草共進会出品人取調其外千川筋水車堰検査出張員にて持夫雇上ヶ賃下渡伺（明治14年6月2日・北豊島郡下板橋宿丸屋吉左衛門・相原喜八・収録先=金銭受払証書・本庁経費・甲 明治14年6月分・６１１．Ｃ３．０１,(*077)・公開）。「持夫雇上ヶ」「(\*077)」「丸屋吉左衛門」いずれもrepo grepで[GOV-1073](sources/gov/GOV-1073.md)既収録の再検出＝新規sourceなし。残り2語（椎名町　谷頭・雑司ヶ谷　土手）は653字遮断で回送→[M-343](../../open-questions/minor-backlog.md)⑪。
- 新規AND語8語（quoted事前確認repo grep 0件のみ実施）: **0件5語**（音羽　舟着・巣鴨　洗い場・目白　舟着・板橋　舟着・椎名町　舟着）〔確認〕・653遮断3語（弦巻　舟着・高田　洗い場・池袋　洗い場）→[M-343](../../open-questions/minor-backlog.md)⑪。
- 事前quoted確認で既言及と判明し実施を見送った語: 千川　洗濯（2件）・谷端　洗い場（1件）・水窪　洗い場（2件）・千川　土揚敷（1件）・谷端　土揚敷（3件）・水窪　土手（2件）・千川　溜（7件）・谷端　溜池（1件）〔確認: search_code quoted〕。
- **新規repo初出なし＝GOV-1091該当なし**。舟着・洗い場語群の公文書館目録上の直接言及は今回のAND語形では確認できない〔確認〕。

## 成果2: NDL OpenSearch旧基準値維持・lab facets増加値維持（M-342⑥）〔確認〕

- NDL OpenSearch: 千川上水117・谷端川31・水窪川9・弦巻川2・田柄川8=旧基準値どおりで**急増再発なし**〔確認〕。any=千川上水223不変〔確認〕。第887回の急増（223/52/27/10）が一時的だった可能性を補強。
- lab facets（keyword= API・hit値）: 千川上水496〔371+112〕・谷端川133・水窪川380〔367+1〕・弦巻川54〔47+6〕・田柄川87〔83〕・雑司が谷99〔88+7〕=第887回以降の増加値を維持〔確認〕。OpenSearch（117系）とlab facets（496系）の乖離は継続で、lab側増分の新規個別資料特定は次回へ回送→[M-343](../../open-questions/minor-backlog.md)⑥。

## 成果3: 昭和館showakan GET全語基準値一致・kamihaku list.html 0件異常再発（M-342⑧）〔確認/観察〕

- search.showakan.go.jp freeword GET（/search?freeword=）で全語基準値一致: 千川上水15+映像1+雑誌目録1／谷端9+雑誌4／水窪川0／弦巻川2／白堀1／田柄8／千登世4+雑誌2〔確認〕=増分なし。
- **jmapps.ne.jp/kamihaku/list.html?keywords=千川上水・谷端川が「0件ヒット」応答**（274字・第859〜862回の「全語0件異常」と同型）〔観察〕。ただし「千川」単独=1件ヒットは正常応答で、list.html検索後端の部分的異常と観察〔断定しない〕。基準値計測はshowakan GET形式を正とし、kamihaku list.htmlの異常の切り分けは次回→[M-343](../../open-questions/minor-backlog.md)⑥。

## 監視系測定（すべて記録済み）

- 都公報: root・18693号PDF=network failure×2（18693号は12-22月曜発行予定で正常）→[M-343](../../open-questions/minor-backlog.md)①。
- 島野2025本文PDF: network failure×2→通算127回不通。PAP-370: network failure×2→通算90回不通→[M-343](../../open-questions/minor-backlog.md)③④。
- gesui edasen: 20261219=404・20261221=653遮断・20261226=404・20261228=653遮断の揺らぎ継続→内容確認できず→[M-343](../../open-questions/minor-backlog.md)⑤。
- CiNii JSON=30不変〔確認〕。Commons=11ファイル不変〔確認〕。jpsearch=653遮断継続（132/45/7/70維持記録）。ro-da=366/4128/3680/120不変〔確認〕。
- search_code: 白堀global=42件incomplete=true（第888回68から減・索引揺らぎ継続〔観察〕）・repo限定=412件incomplete=false（409から+3・第888回push分の自己増分と推定〔観察〕）・千川上水global=2608不変・音羽馬車鉄道=36不変。
- gateway.jmapps: 基準6語（千川820・千川上水390・千川用水4・谷端川1・水窪川2・弦巻川0）+「千川 暗渠」19件+「音羽 湧水」1件すべて一致不変〔確認〕。
- Natrium: diary最新2026.12.19不変（ニデック冷蔵庫BPA問題=管外）・update.html=404継続。canal_lot=5,015字不変。
- 都建設局river頁=更新2026-12-04不変〔確認〕。kentoiinkai 1_haifushiryo=653遮断に逆戻り〔観察〕（第888回は開通・更新2026-03-30不変）。
- kokyokoji=落札結果573,545件最新12-18不変・/tokyo=18,668件最新11-11不変〔確認〕。
- 環七: decn ?s=環状七号線=9件不変・?s=神田川=12件不変（[GOV-1074](sources/gov/GOV-1074.md)が最新）・kensetsunews 1313470=公告のまま・パシコンnews=最新2026.12.17 EBPM不変（環七・神田川文言なし〔確認〕）・GOV-1085個別記事URL(?p=)はweb検索2系統でも特定不可→[M-343](../../open-questions/minor-backlog.md)⑬。
- senkawa.jp=476字thin不変。bunji-yosui=12.10不変。shibukugi=12-17議会系ノイズのみ不変。かんさつ会?m=202612=404化〔観察〕（第888回653遮断から変化）。暗渠ハンター=最新2026-12-13投稿不変〔確認〕。ゆる歴史散歩会=621字SPA抽出不能。長谷川良信記念館（daijo.shukutoku.ac.jp/hasegawa_museum/）=network failure継続。
- 一般検索約16系統すべてノイズ/既知/管外（種子屋街道シンポ報告要旨依然未公開・水道歴史館100万人突破産経記事=[ORG-096](sources/org/ORG-096.md)系既知・元池袋公園・丸池=既知・「治水・排水の教科書」=一般解説記事）。

## 技術メモ

- minor-backlog.md再構成（M-342⑭）: 5211aac基準版（blob ee351ece・1,047,508バイト・**get_file_contentsのsha指定で直接全文取得可**）+パッチ12枚（cf7c3a6→65dcf3fd→7defa431→25e2030e→7d09f77f→62967a12→05f08d78→7a6a5b23→88169e4e→1d34f826e1→300f7336→564c89c5b・get_commit detail=full_patchのfiles[].patchレーン）でHEAD版1,118,645バイト・blob SHA ef7d0c65完全再現〔確認〕。**全段階中間blob SHAが知識記録の鎖と完全一致**（8aaf4c5b→9d6fe331→78caaf96→b85beb9a→182be3d5→db9e7028→de3cd4f9→f5155e23→4f486d98→ad071087→c532d44a→ef7d0c65）。本環境にgitがないためpython自作パッチ適用器（fuzzy context検索付き）で適用。編集後1,125,316バイト・U+FFFD混入なし。次回はパッチ13枚（564c89c5b＋第889回分）。
- r.jina.ai=wraps_blocked_pageでツール拒否継続。GOV-1070〜1073詳細頁pkey・GOV-1087/1088/1089/1090 repo初出件pkey・GOV-1067残り（５０１－０９．Ａ１－０３．０４詳細頁）は回送→[M-343](../../open-questions/minor-backlog.md)⑩⑫。
- raw.githubusercontent.com経由のminor-backlog直接取得はopen_urlで32,793字打ち切りで不可〔確認〕（get_file_contents sha指定が唯一の全文取得レーン）。

## repo反映

- minor-backlog: M-342進展記録・M-343起票（コミット1）。新規sourceなし（GOV-1091該当なし）。更新履歴2026-12-19へ889 bullet prepend（コミット2）。第888回ノート削除（1世代前慣行・コミット3）。
- README.md・docs/現時点で重要なことは昇格ゲート3条件未達のため更新なし（新規sourceなし・観察レベルの変化のみ）。この定期タスクは更新可否にかかわらず継続。
