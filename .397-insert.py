#!/usr/bin/env python3
# retrigger: 397 (paths filter firing, retry 1)
# -*- coding: utf-8 -*-
"""第397回: READMEに実行記録bulletを挿入し、INDEXにPAP-128〜133の6行を挿入・計数更新するヘルパー。
使い方: python3 .397-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第396回:' 行の直後に .397-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [PAP-127]' 行の直後に PAP-128〜PAP-133 の6行を挿入し、
  '## 論文・研究報告・データ（125件）'→'（131件）'、
  '資料ファイル総数: 1999件'→'資料ファイル総数: 2005件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.397-bullet.txt')

LINES = {}
LINES['PAP-128'] = '- [PAP-128](papers/PAP-128.md) — 井上孝夫「田柄川と田柄用水」『環境社会学研究』第20号 pp.40-47（千葉大学教育学部社会学研究室・2013-03・NCID 13414143・NDL R000000004-I024521192・CiNii crid 1520572357061471488）（2026-11-28・第397回・cir.nii OpenSearch RSS書誌確認・repo grep「環境社会学研究」0件＝repo初出）— PAP-093「田柄川流域開発史」（千葉大紀要62巻Ⅱ・2014-03・本文取得済み）と同著者・同主題で1年先行する書誌＝井上孝夫の田柄川研究が2013年時点で同研究室誌上に存在していたことの初確認（PAP-093との内容関係は本文未見のため断定せず・第21号の続編がPAP-129・田柄用水開削年次3説への言及は本文確認待ち） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-129'] = '- [PAP-129](papers/PAP-129.md) — 井上孝夫「続・田柄川と田柄用水」『環境社会学研究』第21号 pp.20-28（千葉大学教育学部社会学研究室・2014-03・NCID 13414143・NDL R000000004-I025331299・CiNii crid 1520572357872841088）（2026-11-28・第397回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— PAP-128（第20号・2013）の続編（タイトル冒頭「続・」で連載明示）でPAP-093と同年同月刊行＝2013→2014に研究室誌＋紀要の二系統で田柄川研究が展開していたことの書誌チェーン（PAP-093との内容関係・田柄用水開削年次3説への記述は本文未見のため断定せず） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-130'] = '- [PAP-130](papers/PAP-130.md) — 入出巧・田中和幸・真弓隆太郎・江村哲也「DO-Jet工法による既設構造物防護および支障物撤去 : 第二田柄川幹線工事」『施工体験発表会』第85回配布資料 pp.9-16（日本トンネル技術協会・2019-06-26・NDL R000000004-I030154960・CiNii crid 1522262180744689280）（2026-11-28・第397回・cir.nii OpenSearch RSS書誌確認・repo grep「第二田柄川幹線」0件＝repo初出）— 「第二田柄川幹線」の書誌レベル初出＝ORG-051/GOV-640の田柄川幹線（第一・昭和46年9月着工）に対する第二幹線の実在材料（特殊泥土圧シールドでのDO-Jet工法適用・既設構造物近接・支障物撤去。工事区間・着工年・事業主体は本文未見のため断定せず） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-131'] = '- [PAP-131](papers/PAP-131.md) — 入出巧・前田卓男・真弓隆太郎・江村哲也「施工 DO-Jet工法で既設構造物に近接した地中障害物を探査・切断除去 : 東京下水道 第二田柄川幹線」『トンネルと地下』51巻6号 pp.485-492+474（土木工学社・2020-06・ISSN 0285-631X・NDL R000000004-I030505504・CiNii crid 1520573329992779520）（2026-11-28・第397回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— PAP-130（2019体験発表）の技術誌版＝同一工事の二段階公表チェーン・千川増強幹線技術誌群（PAP-058〜060）と同型で田柄川水系側幹線工事記録はrepo初（第二幹線のルート・着工・竣工年次は本文確認待ち） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-132'] = '- [PAP-132](papers/PAP-132.md) — 野本禎司「展示批評 練馬区郷土資料室特別展 千川上水展--上水の流れと人々のくらし」『地方史研究』56巻6号 pp.60-62（地方史研究協議会・2006-12・NDL R000000004-I8602362・CiNii crid 1520853833798104064）（2026-11-28・第397回・cir.nii OpenSearch RSS書誌確認・repo grep「展示批評」0件＝repo初出）— 平成18年（2006）練馬区郷土資料室千川上水特別展の同時代の第三者展示批評＝BOOK-072（平成8・18年図録）の18年側に対応する受容史・展示史の定点資料候補（批評内容は本文未見のため断定せず・PAP-106〔1954〕に続く『地方史研究』の千川書誌） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-133'] = '- [PAP-133](papers/PAP-133.md) — 武井弘一「〔新刊紹介〕大石学監修・東京学芸大学近世史研究会編『千川上水・用水と江戸・武蔵野〜管理体制と流域社会』」『東京学芸大学研究紀要』第32集 pp.93-96（東京学芸大学・2007-12・ISSN 0288-4100・NDL 110007027338・CiNii crid 1571135652571203328）（2026-11-28・第397回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— BOOK-060（名著出版・2006年刊）の編集主体と同じ東京学芸大学の紀要に掲載された新刊紹介＝同大学内での受容・周知の書誌的記録（紹介文の内容は本文未見のため断定せず・受容史の補遺） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第397回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第397回:' in readme:
        print('README: 第397回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第396回:')]
        assert len(hits) == 1, 'README anchor 第396回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-128]' in index:
        print('INDEX: PAP-128 already present; skip')
    else:
        assert '## 論文・研究報告・データ（125件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 1999件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-127]')]
        assert len(phits) == 1, 'INDEX anchor PAP-127 found %d' % len(phits)
        for k, key in enumerate(['PAP-128', 'PAP-129', 'PAP-130', 'PAP-131', 'PAP-132', 'PAP-133']):
            lines.insert(phits[0] + 1 + k, LINES[key])
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（125件）', '## 論文・研究報告・データ（131件）')
        index = index.replace('資料ファイル総数: 1999件', '資料ファイル総数: 2005件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-128〜133 inserted; counts updated')


if __name__ == '__main__':
    main()
