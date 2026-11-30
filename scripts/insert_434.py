# -*- coding: utf-8 -*-
# 第434回 INDEX挿入・計数更新・更新履歴bullet追記ヘルパー（自己削除式・定期実行bot）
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

if "- [PAP-178]" in s and "**第434回:**" in h:
    # 挿入済み＝ヘルパー自己削除フェーズ
    if os.path.exists("scripts/insert_434.py"):
        os.remove("scripts/insert_434.py")
    if os.path.exists(".github/workflows/insert-434.yml"):
        os.remove(".github/workflows/insert-434.yml")
    run("git", "add", "-A")
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode
    if diff == 0:
        print("nothing to do")
        sys.exit(0)
    run("git", "commit", "-m", "第434回: ヘルパー自己削除（定期実行bot）")
    run("git", "push")
    print("SELF_DELETED")
    sys.exit(0)

assert "- [PAP-178]" not in s, "PAP-178 line already present without hist bullet"

L176 = "- [PAP-176](papers/PAP-176.md) — 高野雄紀・上村剛史・村上道夫・芳村圭「新宿区おとめ山公園湧水の湧水量の経年変化とその要因の推定」『地下水学会誌』57(2) pp.171-185（2015-05-29・DOI 10.5917/jagh.57.171・crid 1390001205081837824）＝おとめ山公園湧水（三河川湧水の保存条件比較基準点）の2009〜2013年観測とモデル化・不透水性面積率の影響を否定し水道漏水による経年的減少を推定〔repo初出〕（2026-11-30・第434回・CiNii OpenSearch RSS抄録＋J-STAGE citation確認・repo grep 0件）＝OQ-017（音羽湧水の減衰機構）の対校資料 ／ 旧番号: — ／ 所在・抄録確認（本文未取得）（ai）"
L177 = "- [PAP-177](papers/PAP-177.md) — 清水彬光・上村剛史「解析雨量を用いた自然湧水の涵養域に関わる考察―新宿区立おとめ山公園を例にして―」『日本水文科学会誌』48(1) pp.3-16（2018-04-27・DOI 10.4145/jahs.48.3・crid 1390845712965300096）＝湧出量2009.4〜2016.1・地下水面標高2011.9〜2015.5のモニタリングとタンクモデルによる涵養域候補5案の推定〔repo初出〕（2026-11-30・第434回・CiNii OpenSearch RSS抄録＋J-STAGE citation確認・repo grep 0件）＝OQ-017の涵養域検討の手法的事例 ／ 旧番号: — ／ 所在・抄録確認（本文未取得）（ai）"
L178 = "- [PAP-178](papers/PAP-178.md) — 佐藤良介・村上道夫・小熊久美子「新宿区おとめ山公園湧水の実態調査と雨水浸透施設導入による湧水量回復効果の検討」『用水と廃水』55(2) pp.145-152（2013-02・NAID 40019577141・NDL R000000004-I024263428・crid 1523951030496695552）＝雨水浸透施設導入による湧水量回復効果の検討〔repo初出〕（2026-11-30・第434回・CiNii OpenSearch RSSメタデータ・キーワード確認・repo grep 0件）＝湧水保存条件比較の技術面事例 ／ 旧番号: — ／ 所在のみ（抄録なし・本文未取得）（ai）"

BULLET = """- **第434回:** CiNii「おとめ山公園 湧水」初掃引で、**おとめ山公園（新宿区・三河川湧水の保存条件比較基準点）の湧水を扱う学術論文3本**を新規収録（repo grep 0件＝repo初出）: [PAP-176](docs/sources/papers/PAP-176.md)＝高野雄紀・上村剛史・村上道夫・芳村圭「新宿区おとめ山公園湧水の湧水量の経年変化とその要因の推定」『地下水学会誌』57(2) pp.171-185（2015・DOI 10.5917/jagh.57.171・**所在・抄録確認**）＝2009〜2013年の5年間観測とモデル化で**不透水性面積率は1980年代以降ほとんど変化せず湧水量の変化に影響せず、1990年代以降の湧水量は降水パターンで年々変化しつつ水道漏水によって経年的に減少**〔確認: CiNii RSS抄録〕、[PAP-177](docs/sources/papers/PAP-177.md)＝清水彬光・上村剛史「解析雨量を用いた自然湧水の涵養域に関わる考察」『日本水文科学会誌』48(1) pp.3-16（2018・DOI 10.4145/jahs.48.3・**所在・抄録確認**）＝湧出量2009.4〜2016.1・地下水面標高2011.9〜2015.5のモニタリング・タンクモデル（NSE＝0.993）で解析雨量から**涵養域候補5案**を検討、[PAP-178](docs/sources/papers/PAP-178.md)＝佐藤良介・村上道夫・小熊久美子「新宿区おとめ山公園湧水の実態調査と雨水浸透施設導入による湧水量回復効果の検討」『用水と廃水』55(2) pp.145-152（2013・NAID 40019577141・**所在のみ**）＝**雨水浸透施設による湧水量回復**の検討。**[OQ-017](docs/open-questions/OQ-017-音羽湧水の減衰機構.md)（音羽湧水の減衰機構）を進行中化**: PAP-075（氷川神社・品川区: 枯渇は「年々変動」で長期減少の証拠にならず）対PAP-176（おとめ山: 水道漏水による経年的減少）の地点間対校を整理し、同じ都内台地湧水でも減衰要因の候補が地点により異なる＝音羽谷の減衰機構は単一機構で断定できない〔観察〕・状態・索引・次の一手（PAP-176〜178本文取得×音羽谷湧水の水文条件比較）を更新。**ORG-056（吉冨研究室）の成果公表ウォッチは陰性**（Publications 2026-11-30時点で千川上水調査の成果公表なし・落合川研修2026-08-08は系列活動文言と整合）。陰性・回送: **開札2026-12-02（[GOV-148](docs/sources/gov/GOV-148.md)系）は日付未来で未開札＝第435回最優先**（12-16 [GOV-582](docs/sources/gov/GOV-582.md)も）・**都公報第18679号は未発行**（最新18678・第435回初走査）・**都公文書館はwww含め403・digital.archivesホストはDNS解決不能**＝回送分掃引は第435回・**NDL OpenSearchはtitle=5語すべて空応答**（一時不安定・第435回再計測）・『都市公園』誌の公園協会賞2本（青山空弥2021・韓煜明2022）は活動記録部門のためノート記録のみ。監視系: 暗渠ハンター42518599不変・Natrium canal_lot 61,979B不変・mark60 fc2 302先404・wanjin entry-240=200で既収録再確認・tokopan 403・西武walkinghiking・gesui1・chizuchizuko・nabunken・豊島区005957は本環境からDNS不通。human判読系（PAP-176〜178本文・BOOK-345〜348本文・PAP-066/167両PDF判読等）は**ユーザーPC到達不可（定期実行）のためデスクトップ環境時に回送**。総数2,098→**2,101件**（論文173→176件）。"""

lines = s.split("\n")
pos = [i for i, l in enumerate(lines) if l.startswith("- [PAP-175]")]
assert len(pos) == 1, "PAP-175 line not found"
lines.insert(pos[0] + 1, L176)
lines.insert(pos[0] + 2, L177)
lines.insert(pos[0] + 3, L178)
s = "\n".join(lines)
assert s.count("## 論文・研究報告・データ（173件）") == 1
s = s.replace("## 論文・研究報告・データ（173件）", "## 論文・研究報告・データ（176件）")
assert s.count("資料ファイル総数: 2098件 / 旧番号対応: 70件") == 1
s = s.replace("資料ファイル総数: 2098件 / 旧番号対応: 70件", "資料ファイル総数: 2101件 / 旧番号対応: 70件")
open(idx_path, "w", encoding="utf-8").write(s)

assert "**第434回:**" not in h
h = h.rstrip("\n") + "\n\n" + BULLET
open(hist_path, "w", encoding="utf-8").write(h)

run("git", "add", "-A")
run("git", "commit", "-m", "第434回: INDEX PAP-176〜178新規行追加・計数2098→2101件・更新履歴に第434回bullet追記（定期実行bot）")
run("git", "push")
print("INSERTED")
