#!/usr/bin/env python3
# retrigger: 394 (paths filter firing)
# -*- coding: utf-8 -*-
"""第394回: READMEに実行記録bulletを挿入し、INDEXにPAP-127の1行を挿入・計数更新するヘルパー。
使い方: python3 .394-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第393回:' 行の直後に .394-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [PAP-126]' 行の直後に PAP-127 の1行を挿入し、
  '## 論文・研究報告・データ（124件）'→'（125件）'、
  '資料ファイル総数: 1996件'→'1997件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.394-bullet.txt')

LINES = {}
LINES['PAP-127'] = '- [PAP-127](papers/PAP-127.md) — 桜井徳太郎「川の民俗」『板橋区立郷土資料館紀要』第4号 pp.1-9（板橋区教育委員会・1985-03・NCID AN10129259・nabunken総覧127112）（2026-11-28・第394回・nabunken巻別ページ所収論文目録で確認・repo grep 0件＝repo初出）— 板橋区紀要シリーズ（PAP-030第10号・PAP-043第11号・PAP-044第5号）の未収録巻の通巻掃引（第4〜6・14・15・17・20号）で検出した唯一の水系関連タイトル＝民俗学（学問種別=民俗学）の論文で、第24回課題「板橋区郷土資料館紀要目録の確認」を解消（第6号1987=千川関連なし・全取得巻に四河川文言なし〔目録レベル〕）・桜井徳太郎（民俗学者）の板橋区紀要執筆例として本文取得が次の一手（対象河川・言及有無は本文未見のため断定せず・第1〜3号・第7〜10号・第12・13号・16号・第18号以降の巻別ページは未走査） ／ 旧番号: — ／ 所在のみ（nabunken所収論文目録・本文未取得）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第394回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第394回:' in readme:
        print('README: 第394回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第393回:')]
        assert len(hits) == 1, 'README anchor 第393回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-127]' in index:
        print('INDEX: PAP-127 already present; skip')
    else:
        assert '## 論文・研究報告・データ（124件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 1996件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-126]')]
        assert len(phits) == 1, 'INDEX anchor PAP-126 found %d' % len(phits)
        lines.insert(phits[0] + 1, LINES['PAP-127'])
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（124件）', '## 論文・研究報告・データ（125件）')
        index = index.replace('資料ファイル総数: 1996件', '資料ファイル総数: 1997件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-127 inserted; counts updated')


if __name__ == '__main__':
    main()
