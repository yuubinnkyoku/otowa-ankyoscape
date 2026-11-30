import io
import sys

IDX = "docs/sources/INDEX.md"
HIST = "docs/更新履歴/2026-11/2026-11-30.md"

NEW_LINE = "- [GOV-672](gov/GOV-672.md) — 豊島区「としまひすとりぃ」ADEAC「平成ぐらふぃっくす（平成報道写真）」の記録写真「千川上水公園で「江戸の花・さくらそうフェア」初開催」（平成19年〔2007〕・撮影掲載日2007-04-28・作者SIPPEL, Patricia・gp2007042801・NDL R100000094-I322298）（2026-11-30・第444回・NDL OpenSearch title=千川掃引387件のうちrepo grep「さくらそう」「桜草」「gp2007042801」0件＝repo初出）— 千川上水公園のイベント史2007（さくらそうフェア初開催）の区報道写真記録・資料群「平成ぐらふぃっくす（平成報道写真）」自体もrepo初出・桜草と千川上水桜堤史観の接続・千川上水公園の所在とBOOK-187同名異公園関係は本文未確認で断定しない ／ 旧番号: — ／ 所在のみ（ADEAC目録・NDLレコード確認・画像判読未実施）（ai）"

BULLET = "\n\n- **第444回:** NDL OpenSearch title=千川の総件数が基準値117から**387件へ増大**（谷端川31・水窪川9・弦巻川2・田柄川8は不変）したため全タイトルをINDEX実測grepで照合し、repo未収録の水系関連1件を [GOV-672](docs/sources/gov/GOV-672.md) に新規収録: **豊島区「としまひすとりぃ」ADEAC「平成ぐらふぃっくす（平成報道写真）」の記録写真「千川上水公園で「江戸の花・さくらそうフェア」初開催」（平成19年=2007年4月28日・gp2007042801・作者SIPPEL, Patricia）＝千川上水公園のイベント史2007の区報道写真記録・資料群「平成ぐらふぃっくす」自体もrepo初出**〔確認: ADEAC目録・NDLレコード〕。画像判読はhuman判読系で回送。387件のdedupe: 千川家文書系個別文書のNDLレコード群（「一札之事」安永6年=I24794・「乍恐以書附奉願上候」明和8年=I24785・「内相仕証文之事」安永4年=I24790）は**小平市立図書館ADEAC「小川家文書」（東京都指定有形文化財）の個別レコード**（[GOV-100](docs/sources/gov/GOV-100.md)既収録・レコード頁からadeac.jp/kodaira-lib/catalog/SZ107280-800110リンクと「東京都指定有形文化財（古文書）」文言を確認）＝重複回避、「千川1号古墳」は広島県安芸高田市＝スコープ外再確認、「千川上水 : 一九四〇年といま」はBOOK-070の別表記、「千川の桜」（大町桂月・平成21年12月刊）は内容未確認の要確認候補。**title=千川の新基準値387を記録**〔観察〕。**都環境研年報1993年版・1996年版のNDLレコード所在を確認**（R100000002-I000000048530-i7231690/-i7231779）したがbooksレコード頁に目次セクションなし＝1992年報（PAP-086群）と1999年報（PAP-181/182）の間の水系記事有無は未確認のまま**M-010を起票**〔確認〕。**Wayback 005957（『生活と文化』第35号）はavailability APIでスナップショット無しを3度確認＝監視打ち切りを決定**（直接頁到達可になった場合のみ確認）。陰性・回送: **都公報第18679号は未発行**（18679.pdf=404・最新18678号）＝第445回初走査・**開札2026-12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は日付未来で未開札＝第445回（開札後最初の実行）最優先**（12-16 [GOV-582](docs/sources/gov/GOV-582.md)も・kensetsunewsは本セッションDNS遮断のため複数経路で）・都公文書館はwww含め403遮断（第443回は到達可だった詳細頁レシピも実行ごとに可否が変動＝646635/370419のpkey特定・沽券地図ZH-675・「千川元上水堀通見分絵図」再探索は第445回回送）・nabunken en/47321（M-009）は429レート制限（sleep後の再試行も429）＝M-009回送・CiNii OpenSearchは遮断（HTML応答）＝新語掃引は次回・unified_search四河川系recency21日は陰性（朝日「楽問のススメ」本田創暗渠インタビュー2026-11-14=第433回既出の同一記事と確認）・監視系: 暗渠ハンター42518599不変（blog.jpミラーhttps再試行200・最新2026-11-28）・Natrium canal_lot 200・61,979B不変（**canal_lot.html直接指定は404・正URLは https://natrium.jp/canal_lot/ ディレクトリ形式＝第441回の404はURL形式の問題と判明**）・ORG-056吉冨研News成果公表なし・toshima-city.com・kensetsunews.jpは本セッションDNS遮断・ro-da（trc-adeac）は応答遅延で掃引未了回送。human判読系は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。反映済: M-010（起票）、M-009（429遮断の記録）。総数2,106→2,107件（行政669→670件）。**この定期タスクは更新可否にかかわらず継続（停止しない）。**"

def main():
    s = io.open(IDX, encoding="utf-8").read()
    if "[GOV-672](gov/GOV-672.md)" not in s:
        if "## 行政・公的機関（669件）" not in s:
            sys.exit("heading not found")
        s = s.replace("## 行政・公的機関（669件）", "## 行政・公的機関（670件）", 1)
        s = s.replace("資料ファイル総数: 2106件", "資料ファイル総数: 2107件", 1)
        lines = s.split("\n")
        done = False
        for i, ln in enumerate(lines):
            if ln.startswith("- [GOV-671](gov/GOV-671.md)"):
                lines.insert(i + 1, NEW_LINE)
                done = True
                break
        if not done:
            sys.exit("GOV-671 line not found")
        s = "\n".join(lines)
        io.open(IDX, "w", encoding="utf-8", newline="\n").write(s)
        print("INDEX updated")
    else:
        print("INDEX already has GOV-672")

    h = io.open(HIST, encoding="utf-8").read()
    if "**第444回:**" not in h:
        if not h.endswith("\n"):
            h = h + "\n"
        h = h + BULLET + "\n"
        io.open(HIST, "w", encoding="utf-8", newline="\n").write(h)
        print("history updated")
    else:
        print("history already has 444")

if __name__ == "__main__":
    main()
