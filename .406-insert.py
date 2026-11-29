#!/usr/bin/env python3
# 第406回ヘルパー（第391回型: 陰性回・READMEのみ挿入・INDEX不変assert）
# -*- coding: utf-8 -*-
"""第406回: READMEに実行記録bulletを挿入するヘルパー（INDEXは変更なし）。
使い方: python3 .406-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第405回:' 行の直後に .406-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: 変更しない。既存計数（行政652件・総数2,032件）の存在のみ検証。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.406-bullet.txt')


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第406回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第406回:' in readme:
        print('README: 第406回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第405回:')]
        assert len(hits) == 1, 'README anchor 第405回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX: 不変検証のみ ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '## 行政・公的機関（652件）' in idx, 'INDEX 行政 heading mismatch'
    assert '資料ファイル総数: 2032件' in idx, 'INDEX 総数 mismatch'
    assert '- [GOV-654]' in idx, 'INDEX GOV-654 missing'
    print('INDEX: unchanged; counts verified (652 / 2032)')

    # --- 検証 ---
    with io.open(README, encoding='utf-8') as f:
        r = f.read()
    assert '- **第406回:' in r
    assert '- **第405回:' in r
    print('verify: OK')


if __name__ == '__main__':
    main()
