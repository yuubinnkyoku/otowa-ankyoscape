#!/usr/bin/env python3
# retrigger: 398 (paths filter firing, retry 1)
# -*- coding: utf-8 -*-
"""第398回: READMEに実行記録bulletを挿入し、INDEXにPAP-134〜138の5行とGOV-644の1行を挿入・計数更新するヘルパー。
使い方: python3 .398-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第397回:' 行の直後に .398-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [PAP-133]' 行の直後に PAP-134〜PAP-138 の5行、'- [GOV-643]' 行の直後に GOV-644 の1行を挿入し、
  '## 論文・研究報告・データ（131件）'→'（136件）'、
  '## 行政・公的機関（641件）'→'（642件）'、
  '資料ファイル総数: 2005件'→'資料ファイル総数: 2011件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.398-bullet.txt')

LINES = {}
LINES['PAP-134'] = '- [PAP-134](papers/PAP-134.md) — 保坂幸尚「江戸市中の神田上水 : GISで掛樋の特徴を可視化する」『水道公論』61巻11号 pp.26-34（日本水道新聞社・2025-11・ISSN 1343-6007・CiNii crid 1520306440260381440）（2026-11-28・第398回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— PAP-084（同誌61-7・クロヒョウGIS）の同著者・同年の続編＝神田上水（白堀・千川の母体水路）の掛樋をGISで可視化した技術誌記事・repoの掛樋系資料群（GOV-638渡辺一敏の回し堀・PAP-124白堀断面復元・GOV-263/264・MAP-227神田上水絵図）に対するGIS側からの横断分析の候補（可視化の対象範囲・結論は本文未見のため断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-135'] = '- [PAP-135](papers/PAP-135.md) — 保坂幸尚「江戸市中の神田上水 : GISで「小石川上水」を推理する」『水道公論』62巻1号 pp.34-39（日本水道新聞社・2026-01・ISSN 1343-6007・CiNii crid 1520588523265445888）（2026-11-28・第398回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 保坂GISシリーズ第3回・題名の「小石川上水」＝BOOK-059（「東大下水を小石川と呼ぶ文献もある」の典拠）・GAZ-188（「小石川の名これより起る」候補地）・BLOG-119（小石川區史の谷端川/千川境界）でrepoが追う小石川上水呼称問題へのGIS（空間分析）アプローチ（「推理」の結論・呼称の範囲は本文未見のため断定しない・取得後にBOOK-059・BLOG-119との対照が課題） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-136'] = '- [PAP-136](papers/PAP-136.md) — 蓑田倜「神田上水の碑」（上）『水道公論』33巻8号 pp.93-97（1997-08）＋（下）同33巻9号 pp.97-101（1997-09）＋「神田上水の碑(補遺)」同36巻6号 pp.102-105（2000-06）＝いずれも日本水道新聞社・ISSN 1343-6007・CiNii crid 1520854804972453504/1520854805223869440/1523951030453980160）（2026-11-28・第398回・cir.nii OpenSearch RSS書誌確認×3・repo grep「神田上水の碑」0件＝repo初出）— BOOK-244（『多摩のあゆみ』第4号「玉川上水沿いの碑と遺蹟」1976）・PAP-068（第34号「玉川上水「橋物語」」1984）の蓑田倜（CiNii表記「蓑田〔タカシ〕」）が主題を神田上水の碑に広げた1997〜2000年の3回シリーズ＝神田上水碑系資料（GOV-264高札建場所・BLOG-113分配堰碑・BLOG-095碑文採録）への碑研究側の横断書誌（「碑」の対象区間は本文未見・著者同定は碑・遺蹟主題の寄稿の連なりからの候補） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-137'] = '- [PAP-137](papers/PAP-137.md) — 甲賀宜政「神田上水水質分析表付記」『東京化學會誌』第1巻 pp.166-170（東京化學會・1880・ISSN 0371-8409・CiNii crid 1390001205259315072）（2026-11-28・第398回・cir.nii OpenSearch RSS書誌確認・repo grep「甲賀宜政」「水質分析」0件＝repo初出）— 神田上水（白堀）の水質を化学分析した1880年（明治13年）の学会誌報告＝①千川水道会社の設立（GOV-077・PAP-023・ORG-053「再興された千川上水」）と同時期の水質の科学記録、②神田上水廃止後の白堀の実水が明治13年時点で分析対象であった傍証・東京化學會誌創刊巻収録（分析の対象地点・水質値は本文未見のため断定しない・分析表本体の所在も要確認） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-138'] = '- [PAP-138](papers/PAP-138.md) — 「神田上水南方町々普請入用書上」『東京市史稿 産業篇』第32巻 pp.905-913（東京市・1988・CiNii crid 1572261550294898432）（2026-11-28・第398回・cir.nii OpenSearch RSS書誌確認・repo grep「南方町々普請」0件＝repo初出）— 江戸期の神田上水南方町々の普請入用（維持費用）の町方側書上の市史稿採録＝GOV-384（寛政5年「神田上水水銀不差出候町々委細口訳通」・約70か所の未納町リスト・南方惣町の小使仕法・北方町々の直納化）の南方町々賦課系の江戸期書上の別伝本候補（作成年・GOV-384の水銀系書上との前後関係は本文未見のため断定しない・東京市史稿産業篇32の所在確認が次回課題） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['GOV-644'] = '- [GOV-644](gov/GOV-644.md) — 東京都公文書館クロス検索「水番」掃引（第392回300件→337件に増加・全4頁走査・POSTレシピ詳細頁表項目取得）で新規特定した関口町水番人杉山喜三郎の実務3件（2026-11-28・第398回・repo grep 0件＝repo初出）— ①**997941（1874-12-02・図面あり）＝神田上水野方堀見廻りの駒塚橋・下落合村田嶋橋（土橋）・中野村小滝橋（板橋）の3橋大破届**＝杉山の見廻り範囲が野方堀全域（関口〜下落合〜中野）に及ぶことを1件で示す・GOV-641⑥（1873年駒塚橋溺死届）に続く駒塚橋datapoint・田嶋橋・小滝橋の構造種別（土橋・板橋）の一次文言（図面判読はhuman回送）②**997590（1874）＝神田上水藻草苅取候御届書**＝GOV-237（明治2年藻刈）・GOV-639②（1871年藻刈人足負担不要達）と対照する藻刈系維持実務の1874年の届出③**200687（1886・条件付利用）＝水賦金支出水番所詰杉山喜三郎外3人土木課雇入原議**＝杉山の実務系列の1886年（明治19年）延長datapoint。陰性整理: 揚げ堀0件（302で判別）・洗堰17件・余水13件不変・市中取締類集上水番等之部CK-062/063（000108936/937）はNDL版GOV-175/235で既収録の同一シリーズ＝所蔵先差分のみ・**換地確定図pkey 000458213は全コレクションで「対象のデータは存在しません」＝未解決**・増分37件の再評価は次回課題 ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目直接取得・本文・図面未見）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第398回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第398回:' in readme:
        print('README: 第398回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第397回:')]
        assert len(hits) == 1, 'README anchor 第397回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-134]' in index:
        print('INDEX: PAP-134 already present; skip')
    else:
        assert '## 論文・研究報告・データ（131件）' in index, 'INDEX 論文 heading mismatch'
        assert '## 行政・公的機関（641件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2005件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-133]')]
        assert len(phits) == 1, 'INDEX anchor PAP-133 found %d' % len(phits)
        for k, key in enumerate(['PAP-134', 'PAP-135', 'PAP-136', 'PAP-137', 'PAP-138']):
            lines.insert(phits[0] + 1 + k, LINES[key])
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-643]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-643 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINES['GOV-644'])
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（131件）', '## 論文・研究報告・データ（136件）')
        index = index.replace('## 行政・公的機関（641件）', '## 行政・公的機関（642件）')
        index = index.replace('資料ファイル総数: 2005件', '資料ファイル総数: 2011件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-134〜138 + GOV-644 inserted; counts updated')


if __name__ == '__main__':
    main()
