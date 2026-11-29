#!/usr/bin/env python3
# 第405回ヘルパー（第404回テンプレートをGOV-651〜654の4行挿入へ適用）
# -*- coding: utf-8 -*-
"""第405回: READMEに実行記録bulletを挿入し、INDEXにGOV-651〜654の4行を挿入・計数更新するヘルパー。
使い方: python3 .405-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第404回:' 行の直後に .405-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-650]' 行の直後に GOV-651〜654 を挿入、
  '## 行政・公的機関（648件）'→'（652件）'・
  '資料ファイル総数: 2028件'→'資料ファイル総数: 2032件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.405-bullet.txt')

LINES_GOV = [
    "- [GOV-651](gov/GOV-651.md) — 東京都公文書館クロス検索「堀浚」（253件）・「水留」（241件）掃引（第405回）で特定した神田上水白堀（弦巻川上流系）の藻刈・堀浚・水留・石垣築造の維持運用群（1869〜1887）と江戸川（神田上水堀）堀浚の簿冊ＦＧ－１１１ ／ 旧番号: — ／ 所在のみ（ai）",
    "- [GOV-652](gov/GOV-652.md) — 東京都公文書館クロス検索「樋伏」掃引548件（第405回）で特定した神田上水下流の私的取水樋（私樋・伏樋）の樋伏替実務群（1872〜1883）と官庁分水の樋伏替（1879） ／ 旧番号: — ／ 所在のみ（ai）",
    "- [GOV-653](gov/GOV-653.md) — 東京都公文書館クロス検索「賦金」掃引1,872件（第405回）で特定した玉川・神田・千川三上水の賦金令達群（1876〜1886）と白堀筋水車水料賦金の稟議（1876） ／ 旧番号: — ／ 所在のみ（ai）",
    "- [GOV-654](gov/GOV-654.md) — 東京都公文書館「賦金」掃引（第405回）で特定した印刷局（王子抄紙部）・砲兵本廠の神田上水水賦金実務群（1878〜1882）と紙幣局抄紙部の用水賦金納付（1878） ／ 旧番号: — ／ 所在のみ（ai）",
]


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第405回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第405回:' in readme:
        print('README: 第405回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第404回:')]
        assert len(hits) == 1, 'README anchor 第404回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-651]' in index:
        print('INDEX: GOV-651 already present; skip')
    else:
        assert '## 行政・公的機関（648件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2028件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-650]')]
        assert len(phits) == 1, 'INDEX anchor GOV-650 found %d' % len(phits)
        for off, ln in enumerate(LINES_GOV, start=1):
            lines.insert(phits[0] + off, ln)
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（648件）', '## 行政・公的機関（652件）')
        index = index.replace('資料ファイル総数: 2028件', '資料ファイル総数: 2032件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-651..654 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    for i in ('651', '652', '653', '654'):
        assert ('- [GOV-' + i + ']') in idx
    assert '## 行政・公的機関（652件）' in idx
    assert '資料ファイル総数: 2032件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
