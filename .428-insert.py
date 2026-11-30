#!/usr/bin/env python3
# 第428回ヘルパー（第427回版を踏襲: README第427回アンカー直後にbullet挿入・INDEXにPAP-173挿入＋PAP-163/167行status置換・計数更新）
# -*- coding: utf-8 -*-
"""第428回: READMEに実行記録bulletを挿入し、INDEXにPAP-173を挿入・PAP-163/167行を置換・計数更新するヘルパー。
使い方: python3 .428-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.428-bullet.txt')

PAP_173 = '- [PAP-173](papers/PAP-173.md) — 小林保男「板橋火薬製造所の一考察」『板橋区立郷土資料館紀要』第7号（1988-03・板橋区教育委員会・nabunken article/105738・NCID AN10129259）（2026-11-30・第428回・CiNii誌誌目録＋nabunken文化財論文DB確認・repo grep 0件＝repo初出）— 板橋火薬製造所（谷端川下流域）の1988年先行研究＝PAP-030（同一著者・板橋の水車）・PAP-171/172（名古屋貢）・GOV-618⑥（明治6年着手）レーンの研究史起点側を補完（千川上水引込給水の扱いの有無は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（nabunken・CiNii誌誌目録確認・本文未取得）（ai）'

IDX_PAP_163_OLD = '（dc:date未取得・本文未取得・四河川言及の有無は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（CiNii書誌メタデータ・本文未取得）（ai）'
IDX_PAP_163_NEW = '（NDL R000000004-I7260656・pp.38-41・NDL目録pubDate=2005-03-11〔発行年月候補・断定せず〕・本文未取得・四河川言及の有無は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（NDL書誌確認・本文未取得）（ai）'
IDX_PAP_167_OLD = ' ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
IDX_PAP_167_NEW = ' ／ 旧番号: — ／ 所在のみ（J-STAGE書誌確認・PDF取得済み・本文未抽出〔画像PDF〕）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第428回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第428回:' in readme:
        print('README: 第428回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第427回:')]
        assert len(hits) == 1, 'README anchor 第427回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-173]' in index:
        print('INDEX: entries already present; skip')
    else:
        assert '- [PAP-173]' not in index
        assert '## 論文・研究報告・データ（170件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2090件 / 旧番号対応: 70件' in index, 'INDEX 総数 mismatch'
        anchor = '- [PAP-172]'
        lines = index.split('\n')
        ph = [i for i, l in enumerate(lines) if l.startswith(anchor)]
        assert len(ph) == 1, 'INDEX anchor PAP-172 found %d' % len(ph)
        lines.insert(ph[0] + 1, PAP_173)
        index = '\n'.join(lines)
        # PAP-163/167 行のstatus文言置換（行単位で安全に）
        lines = index.split('\n')
        for i, l in enumerate(lines):
            if l.startswith('- [PAP-163]') and IDX_PAP_163_OLD in l:
                lines[i] = l.replace(IDX_PAP_163_OLD, IDX_PAP_163_NEW)
            if l.startswith('- [PAP-167]') and IDX_PAP_167_OLD in l:
                lines[i] = l.replace(IDX_PAP_167_OLD, IDX_PAP_167_NEW)
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（170件）', '## 論文・研究報告・データ（171件）')
        index = index.replace('資料ファイル総数: 2090件 / 旧番号対応: 70件', '資料ファイル総数: 2091件 / 旧番号対応: 70件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-173 inserted; PAP-163/167 status replaced; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [PAP-173]' in idx, 'missing PAP-173'
    assert '## 論文・研究報告・データ（171件）' in idx
    assert '資料ファイル総数: 2091件 / 旧番号対応: 70件' in idx
    assert idx.count('- [PAP-163]') == 1 and 'R000000004-I7260656' in idx
    assert idx.count('- [PAP-167]') == 1 and 'J-STAGE書誌確認' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第428回:' in rd
    assert '- **第427回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
