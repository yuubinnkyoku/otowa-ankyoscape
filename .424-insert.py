#!/usr/bin/env python3
# 第424回ヘルパー（第423回テンプレートをPAP-167〜172の6行挿入版へ拡張）
# -*- coding: utf-8 -*-
"""第424回: READMEに実行記録bulletを挿入し、INDEXにPAP-167〜172の6行を挿入・計数更新するヘルパー。
使い方: python3 .424-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.424-bullet.txt')

PAP_167 = '- [PAP-167](papers/PAP-167.md) — 大橋欣治「水利遺産探訪 江戸・東京の水利探訪（その14）―野火止用水―」『農業農村工学会誌』76巻5号 pp.465-466（2008年5月）＝PAP-066（その13千川上水）と同一シリーズの隣接号〔repo初出〕 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
PAP_168 = '- [PAP-168](papers/PAP-168.md) — 角田清美「野火止用水の開削と水利用」『羽村市郷土博物館紀要』第36号（2022年3月31日）＝BOOK-296（同一号）の巻頭論文・千川上水を扱う角田清美（BOOK-312）の野火止側論文〔repo初出〕 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
PAP_169 = '- [PAP-169](papers/PAP-169.md) — 「野火止用水と東村山の水車」『東村山市史研究』第27号 pp.1-29（2018年）＝野火止用水沿いの東村山水車の論文〔repo初出〕 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
PAP_170 = '- [PAP-170](papers/PAP-170.md) — 「等高線と赤色立体地図でみる玉川上水と野火止用水」『地理』66巻5号 pp.66-75（2021年5月・古今書院）＝地形読図手法による玉川上水・野火止用水の記事〔repo初出〕 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
PAP_171 = '- [PAP-171](papers/PAP-171.md) — 名古屋貢「東京砲兵工廠岩鼻火薬製造所に付いて 東京砲兵工廠板橋火薬製造所の系譜」『板橋区立郷土資料館紀要』第19号 pp.1-38（2013年3月15日）＝板橋火薬製造所（明治6年着手）と岩鼻火薬製造所の系譜・明治43年洪水で千川水路木樋約十間破壊の王子製紙「社事要録」引用〔repo初出・本文全文抽出〕 ／ 旧番号: — ／ 直接確認（本文PDF全文抽出・新潟大学リポジトリで本文公開）（ai）'
PAP_172 = '- [PAP-172](papers/PAP-172.md) — 名古屋貢「陸軍砲兵工廠板橋火薬製造所の全容 『肥田文書』東京第二造兵廠構内図を中心に」『板橋区立郷土資料館紀要』第18号 pp.93-127（2011年3月13日）＝板橋火薬製造所（谷端川下流域）の構内図・貯水池・水槽塔・千川上水引込給水の記録〔repo初出・本文全文抽出〕 ／ 旧番号: — ／ 直接確認（本文PDF全文抽出・新潟大学リポジトリで本文公開）（ai）'

PAP_IDS = ['PAP-167', 'PAP-168', 'PAP-169', 'PAP-170', 'PAP-171', 'PAP-172']
LINES = {'PAP-167': PAP_167, 'PAP-168': PAP_168, 'PAP-169': PAP_169, 'PAP-170': PAP_170, 'PAP-171': PAP_171, 'PAP-172': PAP_172}


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第424回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第424回:' in readme:
        print('README: 第424回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第423回:')]
        assert len(hits) == 1, 'README anchor 第423回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-172]' in index:
        print('INDEX: entries already present; skip')
    else:
        for pid in PAP_IDS:
            assert '- [%s]' % pid not in index, 'partial insert state %s' % pid
        assert '## 論文・研究報告・データ（164件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2081件' in index, 'INDEX 総数 mismatch'
        anchor = '- [PAP-166]'
        lines = index.split('\n')
        ph = [i for i, l in enumerate(lines) if l.startswith(anchor)]
        assert len(ph) == 1, 'INDEX anchor PAP-166 found %d' % len(ph)
        pos = ph[0] + 1
        for pid in PAP_IDS:
            lines.insert(pos, LINES[pid])
            pos += 1
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（164件）', '## 論文・研究報告・データ（170件）')
        index = index.replace('資料ファイル総数: 2081件', '資料ファイル総数: 2087件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-167..172 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    for pid in PAP_IDS:
        assert '- [%s]' % pid in idx, 'missing %s' % pid
    assert '## 論文・研究報告・データ（170件）' in idx
    assert '資料ファイル総数: 2087件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第424回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
