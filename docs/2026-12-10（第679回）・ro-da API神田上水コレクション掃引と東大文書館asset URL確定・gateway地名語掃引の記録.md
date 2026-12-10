# 第679回（2026-12-10）: ro-da API神田上水コレクション掃引と東大文書館asset URL確定・gateway地名語掃引の記録

## 監視系（すべて陰性・不変）

- NDL OpenSearch: any=千川上水223・title=117・any=谷端川52・any=水窪川27・any=弦巻川10（第678回と不変）。
- Natrium root「(11/11 updated)」不変／暗渠ハンター2026-11-28不変／suidorekishi短応答（12-08遮断維持と推定）／都公報18687号（12-11発行分）は遮断・未発行／gesui 12-14・GOV-582開札12-16・西武12-19=未到来／unified_search recency21日×4語はノイズのみ。
- 遮断継続（do-not-retry確認済み）: nerima-archives column/2063・2079・1096（M-122残り）・今昭choumei-h.html・ipahm/fukushima jmapps・nabunken（/ja/・/en/両方）・CiNii opensearch・J-STAGE・ADEAC検索インターフェース。

## ro-da API（水道歴史資料デジタルアーカイブ）の技術知見

- エンドポイント: https://api.ro-da.jp/v2/suidorekishida/SRMap?Limit=20&Offset=N&q={URLエンコード語}。q=のみ絞り込み有効（Keyword/FreeWord/Regionは無効）。Limit=100は32KB打ち切りでJSON.parse失敗するためLimit=20で分割取得。応答にCR/LF改行が混ざるためparse前に除去。コレクション合計366点・q=神田上水で96点。
- 個別レコードは https://api.ro-da.jp/v2/suidorekishida/SRMap/K0266 形式で直接取得可。画像（contentUrl・IIIF infoUrl）の取得・判読は未実施（M-134②）。

## 東大文書館デジタルアーカイブの技術知見

- NDL OpenSearchレコードのseeAlsoにDA asset URL（https://da.dl.itc.u-tokyo.ac.jp/portal/assets/{uuid}）が入る。GOV-871の8件全asset URLを確定した。
- asset頁は直接開ける（泥浚ノ件で確認: 差出=文部省會計課・受取=東京開成学校・IIIF manifest https://uta.u-tokyo.ac.jp/uta/iiif/16026/manifest・ライセンスPDM/CC0表記）。
- gateway.jmapps.ne.jp/search?q= のみ有効（既知の再確認）。NDL OpenSearchはtitle=・any=とも本セッション安定。

## 本回の採録・追記

- 新規6件: GOV-875（gateway地名語掃引の新規候補・陰性記録）・BOOK-385（『神田上水』1988.3＝BOOK-381の前段報告）・MAP-309（K0266神田上水源井之頭絵図面）・MAP-310（K0267神田上水助水路妙正寺池流見取図）・MAP-311（樋線之図第5種の神田区・日本橋区系K0142〜K0197＋K0269麹町配管図の所在一括記録）・PAP-250（大橋欣治「江戸・東京の水利探訪（その5）」水土の知8・2007）。
- 追記4件: GOV-871（全8件asset URL確定＋泥浚ノ件asset頁直接確認）・GOV-873（巣鴨町報告書群・目白大学紀要シリーズの拡大・雑司が谷３〜８の所在）・GOV-874（「鎌倉橋から見た神田上水」のADEAC目録確認＝杉並区広報課・下高井戸で関口想定を訂正・鎌倉橋上遺跡の存在記録）・MAP-005（福島県立博物館所蔵「音羽・目白・雑司ケ谷辺絵図」＝第10所在候補）。

## M-134起票（backlogへ反映済み）

①GOV-875発掘報告書群の現物確認・nabunken再試行②MAP-309/310/311画像判読（ro-da API contentUrl・IIIF infoUrl）③K0267助水路見取図の本紙文言・流路判読＝妙正寺池→神田上水助水路の新規調査テーマ④水利探訪その5主題確認（J-STAGE復旧時）⑤gateway残り語（大塚・「用水」「暗渠」「湧水」等）⑥樋線之図個別図葉の確認判断。
