import io
import sys

IDX = "docs/sources/INDEX.md"
HIST = "docs/更新履歴/2026-11/2026-11-30.md"

NEW_LINE = "- [GOV-674](gov/GOV-674.md) — 東京都公文書館「雑種財産引受【図面１２】」〔南葛飾郡西巣鴨大字池袋字雲雀ヶ谷戸２２８１　２２６０－１　２２５６　２２５８－１　２２８１　２２８２　２２８４〕《東京税務監督局》（昭和7年9月15日起案・東京府土木庶務課・文書記号午経・国有地籍 永代借地 冊の34・請求315.F4.06・資料ID 000137225・MF府昭07-031コマ0006-0521・公開・複写可）（2026-11-30・第447回・フリーワード「雲雀ヶ谷戸」掃引1件・repo grep 0件＝repo初出）— **字名「雲雀ヶ谷戸」が行政実務文書の目録文言に現れる初確認＋地番2256〜2284の列挙**＝BLOG-054（まち歩き観察）の字名を国有地籍レベルで補強・GOV-604①（水久保新田）・GOV-668（蟹ヶ窪）・GOV-667（鶴巻川）と同型の国有地籍簿冊系列で池袋・雑司ヶ谷谷頭域の字名・地番・水路敷の残存を補強〔観察〕・起案1932年9月は西巣鴨東京市編入直前〔推定〕・字域と各河川流路の位置関係は図面未閲覧のため断定しない ／ 旧番号: — ／ 目録文言確認（詳細頁表項目取得・本文・図面は未見）（ai）"

BULLET = "\n\n- **第447回:** 都公文書館キーワード検索（POSTレシピ）が本セッションも稼働し、第446回回送課題の**字名・谷地名の新語掃引（指ヶ谷・雲雀ヶ谷戸・鼠ヶ谷）を初実施、「雲雀ヶ谷戸」で1件ヒット＝[GOV-674](docs/sources/gov/GOV-674.md) を新規収録（総数2,108→2,109件・行政671→672件）**〔確認: 検索結果頁・詳細頁・INDEX grep 0件〕。「雑種財産引受【図面12】」〔南葛飾郡西巣鴨大字池袋字雲雀ヶ谷戸2281ほか地番列挙〕《東京税務監督局》（昭和7年9月15日起案・東京府土木庶務課・国有地籍 永代借地 冊の34・請求315.F4.06・MF府昭07-031・pkey 1084479）＝**字名雲雀ヶ谷戸の行政実務文書レベル初確認**でBLOG-054のまち歩き観察を国有地籍レベルで補強〔観察・字域と弦巻川・水窪川・谷端川の位置関係は図面未閲覧のため断定しない〕。「指ヶ谷」100件は小石川区指ヶ谷町系の管内記録でGAZ-083・GOV-208・GOV-475等で先行収録＝新規datapointなし〔確認〕・「鼠ヶ谷」「鼠ケ谷」はPOST 302で技術的陰性（GOV-604の0件と整合）。陰性・回送: **都公報18679号は未発行**（18679.pdf=404・最新18678・公報ポータルの月次一覧・号別PDFのURL形式=files/koho/y2026/<号>.pdfを今回特定）＝第448回初走査・**開札12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は日付未来で未開札＝第448回最優先**（12-16 [GOV-582](docs/sources/gov/GOV-582.md)も・kensetsunews DNS遮断）・**M-010（都環境研年報1993/1996目次）はndlsearch再確認でも目次セクションなし＝手段枯渇で打ち切り**（近年分横断は別候補）・M-009（nabunken）は本セッション遮断で回送・NDL title=基準値不変（117・31・9・2・8・387）・監視系不変（暗渠ハンター42518599・74,822B・2026-11-28・Natrium canal_lot 61,979B・吉冨研News千川成果公表なし）・search_codeは本セッション機能不全（dedupeはraw INDEX grepで代替）。human判読系（GOV-674の図面〔MF府昭07-031コマ0006-0521〕・MAP-246 6図幅・PAP-086①〜⑤本文PDF等）は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。反映済: GOV-674（新規収録）、M-010（打ち切り）、M-009（遮断記録）。総数2,108→2,109件（行政671→672件）。**この定期タスクは更新可否にかかわらず継続（停止しない）。**"

def main():
    s = io.open(IDX, encoding="utf-8").read()
    if "[GOV-674](gov/GOV-674.md)" not in s:
        if "## 行政・公的機関（671件）" not in s:
            sys.exit("heading not found")
        s = s.replace("## 行政・公的機関（671件）", "## 行政・公的機関（672件）", 1)
        s = s.replace("資料ファイル総数: 2108件", "資料ファイル総数: 2109件", 1)
        lines = s.split("\n")
        done = False
        for i, ln in enumerate(lines):
            if ln.startswith("- [GOV-673](gov/GOV-673.md)"):
                lines.insert(i + 1, NEW_LINE)
                done = True
                break
        if not done:
            sys.exit("GOV-673 line not found")
        s = "\n".join(lines)
        io.open(IDX, "w", encoding="utf-8", newline="\n").write(s)
        print("INDEX updated")
    else:
        print("INDEX already has GOV-674")

    h = io.open(HIST, encoding="utf-8").read()
    if "**第447回:**" not in h:
        if not h.endswith("\n"):
            h = h + "\n"
        h = h + BULLET + "\n"
        io.open(HIST, "w", encoding="utf-8", newline="\n").write(h)
        print("history updated")
    else:
        print("history already has 447")

if __name__ == "__main__":
    main()
