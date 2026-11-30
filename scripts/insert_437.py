# -*- coding: utf-8 -*-
# 第437回 INDEX PAP-030行文言更新・更新履歴bullet追記ヘルパー（自己削除式・定期実行bot）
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

if "nabunken文化財論文DBレコード確認" in s and "**第437回:**" in h:
    # 適用済み＝ヘルパー自己削除フェーズ
    if os.path.exists("scripts/insert_437.py"):
        os.remove("scripts/insert_437.py")
    if os.path.exists(".github/workflows/insert-437.yml"):
        os.remove(".github/workflows/insert-437.yml")
    run("git", "add", "-A")
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode
    if diff == 0:
        print("nothing to do")
        sys.exit(0)
    run("git", "commit", "-m", "第437回: ヘルパー自己削除（定期実行bot）")
    run("git", "push")
    print("SELF_DELETED")
    sys.exit(0)

OLD = "- [PAP-030](papers/PAP-030.md) — 「東京都公文書館収蔵史料に見る板橋の水車 その用水争論をめぐって」『板橋区立郷土資料館紀要』第10号（1994年3月） ／ 旧番号: — ／ 所在のみ（CiNii・全国文化財総覧記事目録確認）（ai）"
NEW = "- [PAP-030](papers/PAP-030.md) — 小林保男「東京都公文書館収蔵史料に見る板橋の水車 その用水争論をめぐって」『板橋区立郷土資料館紀要』第10号 pp.1-18（1994年3月・板橋区教育委員会・NCID AN10129259）— **nabunken文化財論文DBレコード（article/105774・DOI 10.24484/sitereports.127118-105774）でキーワード「水田稲作・上掛け式の水車・田園風景」＝「上掛け式の水車」の水車形式書誌がrepo初出**（第67回の著者・頁数特定に追加・第437回/en/レコード直接確認）・対象河川（千川上水系か石神井川系か）は本文未見で断定しない ／ 旧番号: — ／ 所在のみ（CiNii・全国文化財総覧記事目録・nabunken文化財論文DBレコード確認・本文未取得）（ai）"

assert s.count(OLD) == 1, "PAP-030 old line not found or ambiguous"
s = s.replace(OLD, NEW)
# 計数は不変（新規sourceなし）であることだけ検証
assert s.count("資料ファイル総数: 2101件 / 旧番号対応: 70件") == 1, "total count line unexpected"
open(idx_path, "w", encoding="utf-8").write(s)

BULLET = """- **第437回:** 板橋区立郷土資料館紀要のnabunken /en/ 巻レコード全巻掃引（第1号〔127109・1980-08〕・第3号〔127111〕・第8号〔127116〕・第18号〔127126〕の目録を初取得＝**いずれも四河川・水路文言なし〔目録レベル〕**で第24回課題の残巻をほぼ解消・未走査は第21号のみ）と、[PAP-030](docs/sources/papers/PAP-030.md)の[nabunken文化財論文レコード](https://sitereports.nabunken.go.jp/en/article/105774)直接確認による格上げ（**キーワード「水田稲作・上掛け式の水車・田園風景」＝「上掛け式の水車」の水車形式書誌がrepo初出**・DOI 10.24484/sitereports.127118-105774・対象河川は本文未見で断定せず）を反映。豊島区埋蔵文化財調査報告シリーズ（NCID BA76624743）の所在を確認し minor-backlog に M-008（紀要第21号以降掃引）・M-009（豊島区概報集の水系関与確認）を起票。陰性・回送: **都公報第18679号は未発行**（最新18678）・**都公文書館はwww含め403**（回送分掃引は第438回）・**開札2026-12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は未開札＝第438回（開札後最初の実行）最優先**・NDL基準値title=は全語117系不変（千川117・谷端31・水窪9・弦巻2・田柄8）・CiNii「千川幹線」の第二千川幹線その8は[PAP-070](docs/sources/papers/PAP-070.md)既収録で重複回避・unified_search四河川系recency45日陰性。監視系: 暗渠ハンター42518599不変・Natrium canal_lot 61,979B不変・mark60 fc2・tokopan 404・ORG-056吉冨研Newsは成果公表なし（既知2026-05-18投稿のみ）・西武walkinghiking・kensetsunewsは本環境からDNS遮断。search_codeは本セッションも機能不全＝raw INDEX grepで代替。human判読系は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。詳細は[第437回ノート](../2026-11-30（第437回）・板橋区紀要nabunken英語レコード全巻掃引とPAP-030キーワード格上げの記録.md)。総数**2,101件**（不変）。"""

assert "**第437回:**" not in h
h = h.rstrip("\n") + "\n\n" + BULLET
open(hist_path, "w", encoding="utf-8").write(h)

run("git", "add", "-A")
run("git", "commit", "-m", "第437回: INDEX PAP-030行nabunkenレコード文言更新・更新履歴に第437回bullet追記（定期実行bot）")
run("git", "push")
print("INSERTED")
