import io
import sys

IDX = "docs/sources/INDEX.md"
HIST = "docs/更新履歴/2026-11/2026-11-30.md"

INSERT_A = "の6図幅（ZH-674十小区"
ZH675 = "ZH-675十一小区〔駒込肴町・同所浅嘉町・同所曙町・同所蓬莱町・同所片町・同所吉祥寺町・同所富士前町・同所千駄木町・同所千駄木坂下町・同所千駄木林町・下駒籠村〕"
ADD_NOTE = "**第446回POST検索で十一小区ZH-675（000364892・大整理番号6437・デジタルアーカイブ公開・重要文化財指定大型絵図＝原図閲覧提供不可）を追加確認＝駒込各町・下駒籠村＝江戸川（神田上水）下流〜小石川低地で千川上水流末・指ヶ谷方面の読図候補〔図面未閲覧〕**"

BULLET = "\n\n- **第446回:** 都公文書館キーワード検索（POSTレシピ）が稼働し、第445回回送課題の**沽券地図十一小区ZH-675をpkey 000364892として所在確認（大整理番号6437・明治6年・東京府地券課・駒込肴町・同所浅嘉町・同所曙町・同所蓬莱町・同所片町・同所吉祥寺町・同所富士前町・同所千駄木町・同所千駄木坂下町・同所千駄木林町・下駒籠村・デジタルアーカイブ公開・重要文化財指定大型絵図＝原図閲覧提供不可）**〔確認: 検索結果頁・詳細頁〕＝[MAP-246](docs/sources/maps/MAP-246.md) を5図幅→6図幅に更新（計数不変）。ZH-675は江戸川（神田上水）下流〜小石川低地＝千川上水流末・指ヶ谷方面の読図候補〔観察・水路描写は図面未閲覧のため断定しない〕。付帯掃引: 資料名「見分絵図」で千川元上水堀通見分絵図（006362・pkey 000106996）にヒット＝GOV-061系既知の重複・「千川用水」52件=第313回GOV-587〜589既走査・「蟹ヶ窪」8件=GOV-668既収録・「谷頭」9件=管外（人名・他地域）＝**新規sourceなし**〔確認〕。陰性・回送: **都公報18679号は未発行**（18679.pdf=404・最新18678）＝第447回初走査・**開札12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は日付未来で未開札＝第447回最優先**（12-16 [GOV-582](docs/sources/gov/GOV-582.md)も・kensetsunews DNS遮断）・NDL title=基準値不変（117・31・9・2・8・千川387）・unified_search recency14日陰性（前橋クマ等ノイズのみ）・監視系不変（暗渠ハンター42518599・Natrium canal_lot 61,979B・wanjin 302先404・吉冨研News千川成果なし）。human判読系（6図幅読図・PAP-086①〜⑤本文PDF等）は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。反映済: MAP-246（6図幅化）。総数2,108件不変。**この定期タスクは更新可否にかかわらず継続（停止しない）。**"

def main():
    s = io.open(IDX, encoding="utf-8").read()
    if "ZH-675十一小区" in s:
        print("INDEX already has ZH-675")
    else:
        lines = s.split("\n")
        done = False
        for i, ln in enumerate(lines):
            if ln.startswith("- [MAP-246](maps/MAP-246.md)"):
                if "の5図幅（ZH-674十小区〔巣鴨仲町・原町〕・" not in ln:
                    sys.exit("MAP-246 line anchor not found")
                ln = ln.replace("の5図幅（ZH-674十小区〔巣鴨仲町・原町〕・", "の6図幅（ZH-674十小区〔巣鴨仲町・原町〕・" + ZH675 + "・", 1)
                if " ／ 旧番号:" not in ln:
                    sys.exit("MAP-246 line tail anchor not found")
                ln = ln.replace(" ／ 旧番号:", "・" + ADD_NOTE + " ／ 旧番号:", 1)
                lines[i] = ln
                done = True
                break
        if not done:
            sys.exit("MAP-246 line not found")
        s = "\n".join(lines)
        io.open(IDX, "w", encoding="utf-8", newline="\n").write(s)
        print("INDEX updated")

    h = io.open(HIST, encoding="utf-8").read()
    if "**第446回:**" not in h:
        if not h.endswith("\n"):
            h = h + "\n"
        h = h + BULLET + "\n"
        io.open(HIST, "w", encoding="utf-8", newline="\n").write(h)
        print("history updated")
    else:
        print("history already has 446")

if __name__ == "__main__":
    main()
