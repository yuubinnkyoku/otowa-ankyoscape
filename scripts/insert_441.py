# -*- coding: utf-8 -*-
# 第441回 INDEX挿入・計数更新・更新履歴bullet追記ヘルパー（自己削除式・定期実行bot）
import os, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)

def run(*args, **kw):
    return subprocess.run(list(args), check=True, **kw)

run("git", "config", "user.name", "github-actions[bot]")
run("git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
run("git", "pull", "--rebase", "--autostash")

idx_path = "docs/sources/INDEX.md"
hist_path = "docs/更新履歴/2026-11/2026-11-30.md"
s = open(idx_path, encoding="utf-8").read()
h = open(hist_path, encoding="utf-8").read()

if "- [PAP-181]" in s and "**第441回:**" in h:
    # 挿入済み＝ヘルパー自己削除フェーズ
    if os.path.exists("scripts/insert_441.py"):
        os.remove("scripts/insert_441.py")
    if os.path.exists(".github/workflows/insert-441.yml"):
        os.remove(".github/workflows/insert-441.yml")
    run("git", "add", "-A")
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode
    if diff == 0:
        print("nothing to do")
        sys.exit(0)
    run("git", "commit", "-m", "第441回: ヘルパー自己削除（定期実行bot）")
    run("git", "push")
    print("SELF_DELETED")
    sys.exit(0)

assert "- [PAP-181]" not in s, "PAP-181 line already present without hist bullet"
assert "**第441回:**" not in h, "hist bullet already present without INDEX line"

PAP181_LINE = "- [PAP-181](papers/PAP-181.md) — 津久井公昭「神田川に生育する水生植物の保全について」『東京都環境科学研究所年報』1999年版（NDLデジタルコレクション [pid/11654680](https://dl.ndl.go.jp/pid/11654680)・WARP収蔵・本文PDF2,803,676B入手〔画像のみ・判読回送〕・英題レコード表記 Conservation of water plants in the Kanda River）＝神田川の水生植物保全の都環境研1999年報告〔repo初出〕（2026-11-30・第441回・NDLサーチレコード確認・repo grep 0件・著者津久井はPAP-179共著者＝1992年報の7年後の後続研究） ／ 旧番号: — ／ 所在確認＋本文PDF入手（画像のみ・判読回送）（ai）"

PAP182_LINE = "- [PAP-182](papers/PAP-182.md) — 大野正彦・和波一夫「国分寺崖線湧水群の水生生物調査」『東京都環境科学研究所年報』1999年版（NDLデジタルコレクション [pid/11654681](https://dl.ndl.go.jp/pid/11654681)・WARP収蔵・本文PDF272,844B入手〔画像のみ・判読回送〕・英題レコード表記 A survey of aquatic life in Kokubunji cliff springs）＝武蔵野台地崖線湧水群の水生生物調査〔repo初出〕（2026-11-30・第441回・NDLサーチレコード確認・repo grep 0件・大野正彦は千川上水生物復元シリーズ中核著者＝四河川湧水テーマの背景文献候補〔本文未判読のため断定せず〕） ／ 旧番号: — ／ 所在確認＋本文PDF入手（画像のみ・判読回送）（ai）"

BULLET = """- **第441回:** [PAP-086](docs/sources/papers/PAP-086.md)⑤の所在確定と都環境研年報1999年版2論文の新規収録: NDLサーチのレコード頁Nuxt JSONから年報横断の記事目録416レコードを抽出し走査。**⑤「千川上水における生物を豊かにする試み」のdl pidを特定**＝[pid/3362331](https://dl.ndl.go.jp/pid/3362331)（『生活排水』19(7)(217)・**1987年**・大野正彦・**pp.9-15**・公開範囲**国立国会図書館内限定公開＋個人送信対象**＝WARP公開PDFではなくprepareDownload直接GETでは404取得不可・判読はhuman館内/個人送信待ち〔第440回回送課題解消〕）。**PAP-181〔repo初出〕=津久井公昭「神田川に生育する水生植物の保全について」**（都環境研年報1999年版・pid/11654680・本文PDF2,803,676B入手〔画像のみ〕・英題レコード表記 Conservation of water plants in the Kanda River）・**PAP-182〔repo初出〕=大野正彦・和波一夫「国分寺崖線湧水群の水生生物調査」**（同年報1999年版・pid/11654681・本文PDF272,844B入手〔画像のみ〕・英題レコード表記 A survey of aquatic life in Kokubunji cliff springs）＝千川上水生物復元研究（1992-98年報）から1999年報で神田川保全・台地崖線湧水群へ研究対象が広がった年代チェーンがWARP収蔵で一括所在化〔観察〕。陰性・回送: **開札12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は日付未来で未開札＝第442回最優先**（12-16 [GOV-582](docs/sources/gov/GOV-582.md)も）・**都公報・都公文書館は本セッション遮断**（第438回は到達可だった環境差・18679号発行確認と回送分掃引は第442回）・nabunken接続不可（M-009回送）・Wayback 005957はavailability APIでスナップショット無し（CDXタイムアウト・断定せず回送）・NDL title=千川上水117・谷端川31・水窪川9・弦巻川2・田柄川8（基準値不変）・監視系不変（暗渠ハンター2026-11-28・吉冨研News成果公表なし・unified_search recency7日陰性）・**Natrium canal_lot.htmlは本セッション404**（canal_lot/index.htmlは12,845字で到達可・構造変化かは断定せず）・human判読系（PAP-086①〜④・PAP-179〜182本文PDF・PAP-086⑤館内閲覧等）は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。詳細は[第441回ノート](../2026-11-30（第441回）・PAP-086⑤pid特定と都環境研年報1999年版2論文の新規収録の記録.md)。総数2,103→**2,105件**（論文178→180件）。"""

lines = s.split("\n")
pos = [i for i, l in enumerate(lines) if l.startswith("- [PAP-180]")]
assert len(pos) == 1, "PAP-180 line not found"
lines.insert(pos[0] + 1, PAP181_LINE)
lines.insert(pos[0] + 2, PAP182_LINE)
s = "\n".join(lines)
assert s.count("## 論文・研究報告・データ（178件）") == 1
s = s.replace("## 論文・研究報告・データ（178件）", "## 論文・研究報告・データ（180件）")
assert s.count("資料ファイル総数: 2103件 / 旧番号対応: 70件") == 1
s = s.replace("資料ファイル総数: 2103件 / 旧番号対応: 70件", "資料ファイル総数: 2105件 / 旧番号対応: 70件")
old_pap086_status = "・古明地哲人表記確認） ／ 旧番号: — ／ 本文PDF入手済み（①〜④・画像のみ・判読回送）（ai）"
new_pap086_status = "・古明地哲人表記確認・第441回: ⑤のdl pid 3362331特定〔『生活排水』19(7)(217)・1987・大野正彦・pp.9-15・国立国会図書館内限定公開＝WARP公開PDFなし・判読は館内/個人送信待ち〕） ／ 旧番号: — ／ 本文PDF入手済み（①〜④・画像のみ・判読回送）＋⑤所在確定（館内限定公開）（ai）"
assert s.count(old_pap086_status) == 1, "PAP-086 status not found"
s = s.replace(old_pap086_status, new_pap086_status)
open(idx_path, "w", encoding="utf-8").write(s)

assert "**第441回:**" not in h
h = h.rstrip("\n") + "\n\n" + BULLET
open(hist_path, "w", encoding="utf-8").write(h)

run("git", "add", "-A")
run("git", "commit", "-m", "第441回: INDEX PAP-181/182新規行追加・PAP-086行⑤所在確定更新・計数2103→2105件・更新履歴に第441回bullet追記（定期実行bot）")
run("git", "push")
print("INSERTED")
