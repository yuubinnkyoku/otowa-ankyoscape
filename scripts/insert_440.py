# -*- coding: utf-8 -*-
# 第440回 INDEX挿入・計数更新・更新履歴bullet追記ヘルパー（自己削除式・定期実行bot）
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

if "- [PAP-179]" in s and "**第440回:**" in h:
    # 挿入済み＝ヘルパー自己削除フェーズ
    if os.path.exists("scripts/insert_440.py"):
        os.remove("scripts/insert_440.py")
    if os.path.exists(".github/workflows/insert-440.yml"):
        os.remove(".github/workflows/insert-440.yml")
    run("git", "add", "-A")
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode
    if diff == 0:
        print("nothing to do")
        sys.exit(0)
    run("git", "commit", "-m", "第440回: ヘルパー自己削除（定期実行bot）")
    run("git", "push")
    print("SELF_DELETED")
    sys.exit(0)

assert "- [PAP-179]" not in s, "PAP-179 line already present without hist bullet"
assert "**第440回:**" not in h, "hist bullet already present without INDEX line"

PAP179_LINE = "- [PAP-179](papers/PAP-179.md) — 山崎正夫・津久井公昭「河川の富栄養化に関する研究(その2) : 神田川水系AGP測定結果」『東京都環境科学研究所年報』1992年（NDLデジタルコレクション [pid/11654391](https://dl.ndl.go.jp/pid/11654391)・WARP収蔵・本文PDF187,190B入手〔画像のみ・判読回送〕）＝神田川（弦巻川・水窪川・谷端川の受け皿河川）水系のAGP（藻類増殖潜在能力）測定の都環境研1992年報告〔repo初出〕（2026-11-30・第440回・NDLサーチレコード確認・repo grep「富栄養化」「AGP」0件・著者はレコード表記「山崎正夫・津久井公昭ほか」） ／ 旧番号: — ／ 所在確認＋本文PDF入手（画像のみ・判読回送）（ai）"

PAP180_LINE = "- [PAP-180](papers/PAP-180.md) — 「神田川における水生植物の植生状況」『東京都環境科学研究所年報』1992年（NDLデジタルコレクション [pid/11654393](https://dl.ndl.go.jp/pid/11654393)・WARP収蔵・本文PDF288,489B入手〔画像のみ・判読回送〕）＝神田川の水生植物植生の都環境研1992年報告〔repo初出〕（2026-11-30・第440回・NDLサーチレコード確認・repo grep 0件・著者表記の確定は本文判読時に回送〔レコード頁に山崎正夫・津久井公昭の氏名が現れるが断定せず〕） ／ 旧番号: — ／ 所在確認＋本文PDF入手（画像のみ・判読回送）（ai）"

BULLET = """- **第440回:** 都環境研年報のWARP収蔵を発見し、[PAP-086](docs/sources/papers/PAP-086.md)の本文PDFを一括取得・[PAP-179](docs/sources/papers/PAP-179.md)/[PAP-180](docs/sources/papers/PAP-180.md)を新規収録: NDLデジタルコレクションのWARP収蔵（コレクションB00035・旧都環境研サイト report-before1996 のアーカイブ）に**千川上水生物復元シリーズ①〜④の本文PDFが収蔵されていることを確認**し、「玉川上水,野火止用水,千川上水の底生動物相」(pid/11654409)・「自然環境復元の試み その1〜その3」(pid/11654493/11654536/11654649)を取得（計6本・いずれも全頁CCITT画像で判読はデスクトップ環境時回送・**取得レシピ: dl.ndl.go.jp/view/prepareDownload?itemId=info:ndljp/pid/<pid> の直接GET**）＝PAP-086の「本文未取得」制限を解消。**PAP-179〔repo初出〕=「河川の富栄養化に関する研究(その2) : 神田川水系AGP測定結果」・PAP-180〔repo初出〕=「神田川における水生植物の植生状況」**（ともに都環境科学研究所年報1992年報水質編・repo grep 0件）＝1992年時点で神田川水系（AGP・植生）と千川上水（底生動物・生物復元）が同年報で並行調査されていた水系横断的研究基盤の全体像が資料レベルで初めて接続〔観察〕。陰性・回送: **開札12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は日付未来で未開札＝第441回（開札後の最初の実行）最優先**（12-16 [GOV-582](docs/sources/gov/GOV-582.md)も）・**都公報第18679号は未発行**（18679.pdf=404・トップ最新18678）・**都公文書館はwww含め403遮断継続**＝回送分掃引は第441回・nabunkenは429レート制限（M-009回送）・Wayback 005957不達（回送）・CiNii OpenSearch復帰（谷端川10件・千川上水21件とも全ヒット既収録＝飽和再確認・土木研究所資料1026号の別表記レコードと底生動物相はPAP-003/PAP-086既出とdedupe済み）・NDL title=千川上水117（117系基準値維持）・監視系不変（暗渠ハンター42518599・Natrium canal_lot 61,979B・mark60/wanjin/tokopan 302先404・ORG-056吉冨研News成果公表なし・unified_search四河川系recency20日陰性）・human判読系（PAP-086①〜④・PAP-179/180本文PDF判読・PAP-066/167両PDF等）は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。詳細は[第440回ノート](../2026-11-30（第440回）・PAP-086本文PDFの所在確定と神田川水系2論文の新規収録の記録.md)。総数2,101→**2,103件**（論文176→178件）。"""

lines = s.split("\n")
pos = [i for i, l in enumerate(lines) if l.startswith("- [PAP-178]")]
assert len(pos) == 1, "PAP-178 line not found"
lines.insert(pos[0] + 1, PAP179_LINE)
lines.insert(pos[0] + 2, PAP180_LINE)
s = "\n".join(lines)
assert s.count("## 論文・研究報告・データ（176件）") == 1
s = s.replace("## 論文・研究報告・データ（176件）", "## 論文・研究報告・データ（178件）")
assert s.count("資料ファイル総数: 2101件 / 旧番号対応: 70件") == 1
s = s.replace("資料ファイル総数: 2101件 / 旧番号対応: 70件", "資料ファイル総数: 2103件 / 旧番号対応: 70件")
old_pap086_status = "— 千川上水の生物相・自然環境復元の公的研究の一次文献群（CiNii書誌確認・本文未取得） ／ 旧番号: — ／ 所在のみ（CiNii書誌確認・本文未取得）（ai）"
new_pap086_status = "— 千川上水の生物相・自然環境復元の公的研究の一次文献群（第440回・2026-11-30: NDLデジタルコレクションWARP収蔵（B00035）で①〜④本文PDF入手〔画像のみ・判読回送〕・その1〜その3のdl pid 11654493/11654536/11654649・底生動物相 pid 11654409・その2副題「水生生物調査結果」確認・古明地哲人表記確認） ／ 旧番号: — ／ 本文PDF入手済み（①〜④・画像のみ・判読回送）（ai）"
assert s.count(old_pap086_status) == 1, "PAP-086 status not found"
s = s.replace(old_pap086_status, new_pap086_status)
open(idx_path, "w", encoding="utf-8").write(s)

assert "**第440回:**" not in h
h = h.rstrip("\n") + "\n\n" + BULLET
open(hist_path, "w", encoding="utf-8").write(h)

run("git", "add", "-A")
run("git", "commit", "-m", "第440回: INDEX PAP-179/180新規行追加・PAP-086行status更新・計数2101→2103件・更新履歴に第440回bullet追記（定期実行bot）")
run("git", "push")
print("INSERTED")
