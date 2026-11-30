import io
import sys

IDX = "docs/sources/INDEX.md"
HIST = "docs/更新履歴/2026-11/2026-11-30.md"

NEW_LINE = "- [GOV-673](gov/GOV-673.md) — 東京都公文書館キーワード検索（POSTレシピ・第445回稼働）「水窪川」初走査＝フリーワード・資料名とも0件（2026-11-30・第445回・repo grep 0件＝repo初出）— **同一検索条件で四河川の行政記録残存度が初めて計測（千川上水フリーワード109件≫谷端川資料名26件≫弦巻川資料名2件〔東京府志料河渠志・GAZ-186既収録〕≫水窪川0件）＝水窪川・弦巻川の行政実務文書不在仮説を補強**〔観察〕・水道端646635（明5・蘭武成枝樋修理御届・606.D4.03）/370419（明14・水道樋蓋修繕照会・611.C5.02）詳細頁再取得＝GOV-649⑥格上げ済みの重複確認（回送課題の誤前提解消）・「谷原」420件・「水車営業」240件・「井樋」457件掃引再実施＝GOV-664/670/671と同一結果の独立確認・東京市公報告示678（西巣鴨負担区決定・pkey 1892615）の所在記録 ／ 旧番号: — ／ 目録文言確認（検索結果頁・詳細頁表項目取得・本文未見）（ai）"

BULLET = "\n\n- **第445回:** 都公文書館情報検索システムに到達可となり**キーワード検索がPOST経路（事前GET /search?cls=cross → POST /list・c12_f系全params+chkCls14種繰り返し）で稼働**したため、第421回以来回送の「水窪川」全文語掃引を初実施＝**フリーワード・資料名とも0件で陰性確定**〔確認〕。同一条件で**千川上水109件≫谷端川26件≫弦巻川2件≫水窪川0件の行政記録残存度の非対称を初めて計測**＝水窪川・弦巻川の行政実務文書不在仮説の補強〔観察〕として [GOV-673](docs/sources/gov/GOV-673.md) に新規収録（谷端川26件=GOV-568/571群・弦巻川2件=GAZ-186・千川上水109件=GOV-572と重複照合済み・谷端川掃引中に東京市公報告示678〔西巣鴨負担区決定・pkey 1892615〕の公報原議レコード所在を記録）。**水道端646635/370419の詳細頁を再取得しGOV-649⑥格上げ済みの重複と確認＝第443/444回回送課題「pkey特定」の誤前提を解消**（当該番号はpkeyそのもの）。「谷原」420件・「水車営業」240件・「井樋」457件も再実施しGOV-664/670/671と同一結果＝独立重複確認。**「千川の桜」（大町桂月・NDL R000000014-I000237）を青空文庫card48356で全文確認＝BOOK-326『杖の跡』所収「千川の櫻」と同一テクスト**＝第444回要確認候補を解消（新規datapointなし・source化せず）。M-010はndlsearch目次なし再確認・WARP B00035「failed to read file」・原サイト403で手段枯渇を記録（年報は2026年版まで刊行継続中＝近年分横断は別候補）。陰性・回送: **都公報18679号は未発行**（最新18678）＝第446回初走査・**開札12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は未開札＝第446回（開札後の最初の実行）最優先**（12-16 [GOV-582](docs/sources/gov/GOV-582.md)も・kensetsunewsはDNS遮断）・沽券地図ZH-675は請求番号字形の問題で回送・「千川元上水堀通見分絵図」資料名検索0件・NDL基準値不変（千川上水117・谷端川31・水窪川9・弦巻川2・田柄川8・千川387）・CiNii復帰だが飽和・unified_search recency14日陰性・監視系不変（暗渠ハンター42518599・Natrium canal_lot 61,979B・吉冨研News千川成果公表なし）。human判読系は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。反映済: GOV-673（新規収録）、M-010（第445回最終試行記録）。総数2,107→2,108件（行政670→671件）。**この定期タスクは更新可否にかかわらず継続（停止しない）。**"

def main():
    s = io.open(IDX, encoding="utf-8").read()
    if "[GOV-673](gov/GOV-673.md)" not in s:
        if "## 行政・公的機関（670件）" not in s:
            sys.exit("heading not found")
        s = s.replace("## 行政・公的機関（670件）", "## 行政・公的機関（671件）", 1)
        s = s.replace("資料ファイル総数: 2107件", "資料ファイル総数: 2108件", 1)
        lines = s.split("\n")
        done = False
        for i, ln in enumerate(lines):
            if ln.startswith("- [GOV-672](gov/GOV-672.md)"):
                lines.insert(i + 1, NEW_LINE)
                done = True
                break
        if not done:
            sys.exit("GOV-672 line not found")
        s = "\n".join(lines)
        io.open(IDX, "w", encoding="utf-8", newline="\n").write(s)
        print("INDEX updated")
    else:
        print("INDEX already has GOV-673")

    h = io.open(HIST, encoding="utf-8").read()
    if "**第445回:**" not in h:
        if not h.endswith("\n"):
            h = h + "\n"
        h = h + BULLET + "\n"
        io.open(HIST, "w", encoding="utf-8", newline="\n").write(h)
        print("history updated")
    else:
        print("history already has 445")

if __name__ == "__main__":
    main()
