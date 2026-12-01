# -*- coding: utf-8 -*-
# 第450回 INDEX挿入・計数更新ヘルパー（自己削除式・定期実行bot）
import os, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)

def run(*args, **kw):
    return subprocess.run(list(args), check=True, **kw)

run("git", "config", "user.name", "github-actions[bot]")
run("git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
run("git", "pull", "--rebase", "--autostash")

idx_path = "docs/sources/INDEX.md"
hist_path = "docs/更新履歴/2026-12/2026-12-01.md"
s = open(idx_path, encoding="utf-8").read()
h = open(hist_path, encoding="utf-8").read()

if "- [GOV-676]" in s and "**第450回:**" in h:
    # 挿入済み＝ヘルパー自己削除フェーズ
    if os.path.exists("scripts/insert_450.py"):
        os.remove("scripts/insert_450.py")
    if os.path.exists(".github/workflows/insert-450.yml"):
        os.remove(".github/workflows/insert-450.yml")
    run("git", "add", "-A")
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode
    if diff == 0:
        print("nothing to do")
        sys.exit(0)
    run("git", "commit", "-m", "第450回: ヘルパー自己削除（定期実行bot）")
    run("git", "push")
    print("SELF_DELETED")
    sys.exit(0)

assert "- [GOV-676]" not in s, "GOV-676 line already present without hist bullet"
assert "**第450回:**" in h, "hist bullet for round 450 missing (push1 incomplete?)"

L676 = "- [GOV-676](gov/GOV-676.md) — 東京都公文書館 字名掃引「西谷戸・亀原・中谷戸・池谷戸・鼠ヶ谷」（2026-12-01・第450回・POSTレシピ・ヒット50件・いずれも目録文言・詳細頁表項目レベル・本文・図面は未見）— **字西谷戸（西ヶ原村・滝野川町西ヶ原）がrepo初出**: 明治17-18年神社合併跡地組替（西ヶ原村字西谷戸熊野神社・同村字谷戸稲荷神社・回議録地理〈庶務課〉）＋昭和の雑種財産引受群（字西谷戸591〜773等・土地物件冊の6・国有地籍永代借地冊の61・鉄道軌道索道自動車道路冊の36・東京税務監督局）＝谷端川中流域（西ヶ原）の字名・地番datapoint〔観察〕・字前谷戸（新旧道路敷相互管理換・446等の番地列挙）も初出・**雑司ヶ谷村字亀原の明治20年（1887）廃道敷払下訓令**（第7344号・長島三次郎・東京府知事→北豊島郡役所）＝亀原の最古級個別記録・**「道路費・溝渠費 冊の11」の側溝新設並修繕工事**（雑司ケ谷亀原54-45先・雑司ケ谷旭出40・柳沢八十吉）＝簿冊名・側溝工事ともrepo初出・**武蔵野鉄道の土地収用公告〔高田村大字雑司ヶ谷字池谷戸浅井原1001-1外〕**（雑件冊の6・寅土甲）＝西武池袋線前身の池袋起点側用地収用記録候補〔観察・起案年未確認〕・鼠ヶ谷はPOST 302の技術的陰性（GOV-604の0件と整合）・**GOV-675付帯5件の詳細頁表項目取得（M-012解消）**: 1080352（大正6年12月19日起案・官有地冊の5・302.D5.04・MF府大06-026コマ0006-0581）・1084656（昭和7年4月5日起案・**公開件名「字西山」／内容注記「字下り谷」の二重表記**・永代借地冊の60・315.F4.14）・1079809（大正4年8月6日起案・字上1158・官有地冊の9）・1204683（起案大正13年10月22日・文書年度昭和18年の長期案件・土地収用補償1.3第13号西巣鴨町冊の147）・1080300（御堂杉755・大正6年7月18日起案・官有地冊の4）＝雑司ヶ谷・池袋系ヒットの大部分はGOV-604④・GOV-667・GOV-675既収録範囲＝重複をsource本文に明記〔確認: INDEX grep〕 ／ 旧番号: — ／ 目録文言確認（詳細頁表項目取得・本文・図面は未見）（ai）"

lines = s.split("\n")
pos = [i for i, l in enumerate(lines) if l.startswith("- [GOV-675]")]
assert len(pos) == 1, "GOV-675 line not found"
lines.insert(pos[0] + 1, L676)
s = "\n".join(lines)
assert s.count("## 行政・公的機関（673件）") == 1
s = s.replace("## 行政・公的機関（673件）", "## 行政・公的機関（674件）")
assert s.count("資料ファイル総数: 2110件 / 旧番号対応: 70件") == 1
s = s.replace("資料ファイル総数: 2110件 / 旧番号対応: 70件", "資料ファイル総数: 2111件 / 旧番号対応: 70件")
open(idx_path, "w", encoding="utf-8").write(s)

run("git", "add", "-A")
run("git", "commit", "-m", "第450回: INDEX GOV-676新規行追加・計数2110→2111件（定期実行bot）")
run("git", "push")
print("INSERTED")
