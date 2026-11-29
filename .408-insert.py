#!/usr/bin/env python3
# 第408回ヘルパー（第407回テンプレートをGOV-658の1行挿入へ適用）
# -*- coding: utf-8 -*-
"""第408回: READMEに実行記録bulletを挿入し、INDEXにGOV-658の1行を挿入・計数更新するヘルパー。
使い方: python3 .408-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第407回:' 行の直後に .408-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-657]' 行の直後に GOV-658 を挿入、
  '## 行政・公的機関（655件）'→'（656件）'・
  '資料ファイル総数: 2035件'→'資料ファイル総数: 2036件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.408-bullet.txt')

LINES_GOV = [
    "- [GOV-658](gov/GOV-658.md) — 東京都公文書館情報検索システム掃引「潜樋」「井樋」「樋替」「水賦金」「見廻」「普請入用」（2026-11-29取得）— ＦＧ－１２６天保10年（1839）神田上水箱崎町川内潜樋普請簿冊〔repo初出〕・龍閑橋潜樋修繕1878・造兵司邸内見廻1871-72・両上水給料改正1873・関口井樋新設1876-77の実務群 ／ 旧番号: — ／ 目録詳細確認（ai）",
]


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第408回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第408回:' in readme:
        print('README: 第408回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第407回:')]
        assert len(hits) == 1, 'README anchor 第407回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-658]' in index:
        print('INDEX: GOV-658 already present; skip')
    else:
        assert '## 行政・公的機関（655件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2035件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-657]')]
        assert len(phits) == 1, 'INDEX anchor GOV-657 found %d' % len(phits)
        for off, ln in enumerate(LINES_GOV, start=1):
            lines.insert(phits[0] + off, ln)
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（655件）', '## 行政・公的機関（656件）')
        index = index.replace('資料ファイル総数: 2035件', '資料ファイル総数: 2036件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-658 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-658]' in idx
    assert '## 行政・公的機関（656件）' in idx
    assert '資料ファイル総数: 2036件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
