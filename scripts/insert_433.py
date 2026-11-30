# -*- coding: utf-8 -*-
# 第433回 INDEX挿入・計数更新・更新履歴bullet追記ヘルパー（自己削除式・定期実行bot）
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

if "- [ORG-056]" in s and "**第433回:**" in h:
    # 挿入済み＝ヘルパー自己削除フェーズ
    if os.path.exists("scripts/insert_433.py"):
        os.remove("scripts/insert_433.py")
    if os.path.exists(".github/workflows/insert-433.yml"):
        os.remove(".github/workflows/insert-433.yml")
    run("git", "add", "-A")
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode
    if diff == 0:
        print("nothing to do")
        sys.exit(0)
    run("git", "commit", "-m", "第433回: ヘルパー自己削除（定期実行bot）")
    run("git", "push")
    print("SELF_DELETED")
    sys.exit(0)

assert "- [ORG-056]" not in s, "ORG-056 line already present without hist bullet"

ORG_LINE = "- [ORG-056](org/ORG-056.md) — 東京学芸大学 吉冨友恭研究室「千川上水でのフィールド調査」（2026-05-18投稿・2026-11-30・第433回・ニュース本文・News一覧頁を直接取得＝直接確認・repo grep「吉冨」「yoshitomi」0件＝repo初出）— **「環境DNA調査による魚類相把握の取り組みの一環で千川上水に行きました。蒸留水を入れた水槽を用意して基礎データをとるための採水も行いました」＝環境DNA・採水による千川上水の現役大学研究室フィールド調査の2026年実施記録**〔記事は3文の活動報告で調査区間・成果の記載なし・断定しない〕＝清流復活以降の千川上水が文化的受容（ORG-055西武ウォーキング・ORG-053東洋文庫）と並び自然科学的調査対象ともなっている2026年時点の定点（観察系）・成果公表のウォッチが次回課題 ／ 旧番号: — ／ 直接確認（ai）"

BULLET = """- **第433回:** 千川上水を対象とする現役の大学研究室フィールド調査の実施記録を [ORG-056](docs/sources/org/ORG-056.md) に新規収録: **東京学芸大学 吉冨友恭研究室（川の生きものとその展示設計研究）「千川上水でのフィールド調査」（2026-05-18投稿・News本文・News一覧頁を直接取得＝直接確認・repo grep「吉冨」「yoshitomi」0件＝repo初出）**。「環境DNA調査による魚類相把握の取り組みの一環で千川上水に行きました。蒸留水を入れた水槽を用意して基礎データをとるための採水も行いました」＝**環境DNA・採水による千川上水の科学的調査の2026年実施定点**〔記事は3文の活動報告で調査区間・成果の記載なし・断定しない〕＝清流復活以降の千川上水が文化的受容（ORG-055西武ウォーキング・ORG-053東洋文庫）と並んで自然科学的調査対象ともなっている観察記録・同研究室は岩本川・落合川・多摩川等の首都圏小河川調査系列の中での実施〔観察〕・成果公表（魚類相・環境DNA同定・論文・展示利用）のウォッチが次回課題〔仮説〕。採番はディレクトリ実測（org最大=ORG-055・AGENTS.md規則の最大＋1）に基づきORG-056〔ノート起点表記（ORG-057）との食い違いは実測優先で処理〕。陰性・回送: **開札2026-12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は日付未来で未開札＝第434回（開札後最初の実行）最優先**（12-16 [GOV-582](docs/sources/gov/GOV-582.md)も）・**都公報第18679号・都公文書館・nabunkenは本実行環境からDNS遮断（tokyo-to-koho.jp・records.metro.tokyo.lg.jp・www.tokyo-to-koho.metro.tokyo.lg.jp・nabunken.jpともcurl 000・open_url遮断）＝第434回再走査**・朝日新聞「楽問のススメ」本田創暗渠インタビュー（2026-11-14）はrepo grepでASVCF1TYMVCFOXIE01KM既出を再確認＝重複なし・unified_search四河川系recency21日走査（谷端川・千川上水・弦巻川・水窪川）で新情報なし・『生活と文化』第35号の有無は豊島区005957頁の翻訳遮断で未確認＝回送。監視系: Natrium canal_lot 200・61,979B不変・NDL OpenSearch基準値は429規制で計測不能（変動観察の継続は回送）・西武walkinghiking DNS遮断（12-19水窪川ウォーキングは実施後ウォッチ継続）。human判読系（BOOK-345〜348本文・PAP-169本文・PAP-066/167両PDF判読等）は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。総数2,097→**2,098件**（企業・団体55→56件）。"""

lines = s.split("\n")
pos = [i for i, l in enumerate(lines) if l.startswith("- [ORG-055]")]
assert len(pos) == 1, "ORG-055 line not found"
lines.insert(pos[0] + 1, ORG_LINE)
s = "\n".join(lines)
assert s.count("## 企業・団体の公式発表（55件）") == 1
s = s.replace("## 企業・団体の公式発表（55件）", "## 企業・団体の公式発表（56件）")
assert s.count("資料ファイル総数: 2097件 / 旧番号対応: 70件") == 1
s = s.replace("資料ファイル総数: 2097件 / 旧番号対応: 70件", "資料ファイル総数: 2098件 / 旧番号対応: 70件")
open(idx_path, "w", encoding="utf-8").write(s)

assert "**第433回:**" not in h
h = h.rstrip("\n") + "\n\n" + BULLET
open(hist_path, "w", encoding="utf-8").write(h)

run("git", "add", "-A")
run("git", "commit", "-m", "第433回: INDEX ORG-056新規行追加・計数2097→2098件・更新履歴に第433回bullet追記（定期実行bot）")
run("git", "push")
print("INSERTED")
