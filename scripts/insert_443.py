# -*- coding: utf-8 -*-
# 第443回 INDEX挿入・計数更新・更新履歴bullet追記ヘルパー（自己削除式・定期実行bot）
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

if "- [MAP-246]" in s and "**第443回:**" in h:
    # 挿入済み＝ヘルパー自己削除フェーズ
    if os.path.exists("scripts/insert_443.py"):
        os.remove("scripts/insert_443.py")
    if os.path.exists(".github/workflows/insert-443.yml"):
        os.remove(".github/workflows/insert-443.yml")
    run("git", "add", "-A")
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode
    if diff == 0:
        print("nothing to do")
        sys.exit(0)
    run("git", "commit", "-m", "ヘルパー自己削除（scripts）")
    run("git", "push")
    print("SELF_DELETED")
    sys.exit(0)

assert "- [MAP-246]" not in s, "MAP-246 line already present without hist bullet"
assert "**第443回:**" not in h, "hist bullet already present without INDEX line"

MAP246_LINE = "- [MAP-246](maps/MAP-246.md) — 東京府地券課『第四大区沽券地図（朱引外）』明治6年（1873）の5図幅（ZH-674十小区〔巣鴨仲町・原町〕・ZH-676十二小区〔上中里村・中里村・田端村・堀之内村・船方村〕・ZH-677十三小区〔巣鴨一〜四丁目・染井・上駒込村・西ヶ原村・滝野川村〕・ZH-678十四小区〔小石川大塚各町・雑司谷旭ノ出町・小石川村新田・巣鴨村・新田堀之内村・池袋村・雑司谷村〕・ZH-679十五小区〔雑司谷村・高田若葉町〜関口町・高田村〕）（2026-11-30・第443回・都公文書館情報検索システムの到達可変化を受け地図コレクション一覧掃引で検出・repo grep 0件＝シート単位所在は九小区〔MAP-024〕のみだったため5図幅ともrepo初出・全図幅デジタルアーカイブ公開〔dasasp03.i-repository.net〕）— **ZH-678は池袋村・雑司谷村・巣鴨村・新田堀之内村を同一図面に含み、弦巻川・水窪川・谷端川上流の三河川域の村が明治6年の地券地番レベルで一枚に載る読図候補**・ZH-679は弦巻川流域・ZH-676は谷端川下流（田端・堀之内・船方）〜石神井川合流点周辺・ZH-677は谷端川中流〜千川上水下流〔いずれも図面未閲覧のため水路描写の有無は断定しない・読図はデジタルアーカイブ（CC-BY）でhuman判読系としてデスクトップ環境時に回送〕 ／ 旧番号: — ／ 所在のみ（詳細頁目録確認・図面未閲覧）（ai）"

BULLET = """- **第443回:** 都公文書館情報検索システム（www.archives.metro.tokyo.lg.jp）が本実行環境から到達可に変化したことを受け、地図コレクション一覧掃引（全95件）と江戸明治期史料資料名横断掃引（全1,341件）を実施: **東京府地券課『第四大区沽券地図（朱引外）』明治6年（1873）の5図幅（ZH-674・ZH-676・ZH-677・ZH-678・ZH-679）の所在を確認し [MAP-246](docs/sources/maps/MAP-246.md) として新規収録**（いずれも詳細頁直接確認・repo grep 0件＝シート単位所在は九小区〔MAP-024〕のみだったため5図幅ともrepo初出・全図幅デジタルアーカイブ公開〔dasasp03〕・読図はデスクトップ環境時に回送）。**ZH-678（十四小区）は池袋村・雑司谷村・巣鴨村・新田堀之内村を同一図面に含み、弦巻川・水窪川・谷端川上流の三河川域が明治6年の地券地番レベルで一枚に載る読図候補**〔観察〕・ZH-679は弦巻川流域（雑司谷村〜高田村〜関口町）・ZH-676は谷端川下流（上中里・田端・堀之内・船方）・ZH-677は谷端川中流〜千川下流（巣鴨・染井・西ヶ原・滝野川村）〔水路描写は図面未閲覧のため断定しない〕。技術メモ: 詳細頁・一覧頁（ブラウズ）は直接閲覧可だが**キーワード検索の実行はセッション必須で302**＝「水窪川」全文語・620.B4.05/06・646635/370419の掃引は引き続き回送。陰性: **江戸明治期史料1,341件で四河川名の資料名直接記載0件**・御府内備考の公文書館蔵本（DG-206/DG-215）はGAZ-033/GAZ-105で内容既収録・都公報18679号未発行・開札12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は日付未来で未開札＝第444回最優先。監視系: **Natrium canal_lot 200復帰**（第441回404は一時的）・ORG-056成果公表なし・human判読系（5図幅読図等）は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。詳細は[第443回ノート](../2026-11-30（第443回）・沽券地図5図幅の所在確認と都公文書館情報検索システム到達可変化の記録.md)。総数2,105→**2,106件**（地図245→246件）。"""

lines = s.split("\n")
pos = [i for i, l in enumerate(lines) if l.startswith("- [MAP-245]")]
assert len(pos) == 1, "MAP-245 line not found"
lines.insert(pos[0] + 1, MAP246_LINE)
s = "\n".join(lines)
assert s.count("## 地図・絵図（245件）") == 1
s = s.replace("## 地図・絵図（245件）", "## 地図・絵図（246件）")
assert s.count("資料ファイル総数: 2105件 / 旧番号対応: 70件") == 1
s = s.replace("資料ファイル総数: 2105件 / 旧番号対応: 70件", "資料ファイル総数: 2106件 / 旧番号対応: 70件")
open(idx_path, "w", encoding="utf-8").write(s)

assert "**第443回:**" not in h
h = h.rstrip("\n") + "\n\n" + BULLET
open(hist_path, "w", encoding="utf-8").write(h)

run("git", "add", "-A")
run("git", "commit", "-m", "第443回: INDEX MAP-246新規行追加・計数2105→2106件・更新履歴に第443回bullet追記（定期実行bot）")
run("git", "push")
print("INSERTED")
