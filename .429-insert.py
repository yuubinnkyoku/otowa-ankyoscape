#!/usr/bin/env python3
# 第429回ヘルパー（第428回版を踏襲: README第428回アンカー直後にbullet挿入・INDEX PAP-168行status置換・計数不変）
# -*- coding: utf-8 -*-
"""第429回: READMEに実行記録bulletを挿入し、INDEXのPAP-168行statusを置換するヘルパー（新規sourceなしのため計数不変）。
使い方: python3 .429-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.429-bullet.txt')

IDX_PAP_168_OLD = '所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
IDX_PAP_168_NEW = '所在のみ（CiNii＋ro-da東京都水道歴史館デジタルアーカイブ図書書誌確認・本文未取得）（ai）'

def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第429回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第429回:' in readme:
        print('README: 第429回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第428回:')]
        assert len(hits) == 1, 'README anchor 第428回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX（PAP-168行status置換のみ・計数不変） ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if IDX_PAP_168_NEW in index:
        print('INDEX: PAP-168 status already replaced; skip')
    else:
        lines = index.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-168]')]
        assert len(hits) == 1, 'INDEX anchor PAP-168 found %d' % len(hits)
        assert IDX_PAP_168_OLD in lines[hits[0]], 'INDEX PAP-168 status text mismatch'
        lines[hits[0]] = lines[hits[0]].replace(IDX_PAP_168_OLD, IDX_PAP_168_NEW)
        index = '\n'.join(lines)
        # 計数は不変（新規sourceなし）であることを検証してから書き戻す
        assert '## 論文・研究報告・データ（171件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2091件 / 旧番号対応: 70件' in index, 'INDEX 総数 mismatch'
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-168 status replaced; counts unchanged')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert IDX_PAP_168_NEW in idx
    assert idx.count('- [PAP-168]') == 1
    assert '## 論文・研究報告・データ（171件）' in idx
    assert '資料ファイル総数: 2091件 / 旧番号対応: 70件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第429回:' in rd
    assert '- **第428回:' in rd
    print('verify: OK')

if __name__ == '__main__':
    main()
