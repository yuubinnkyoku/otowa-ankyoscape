#!/usr/bin/env python3
# 第409回ヘルパー（第408回テンプレートをGOV-659＋MAP-243の2行挿入へ拡張）
# -*- coding: utf-8 -*-
"""第409回: READMEに実行記録bulletを挿入し、INDEXにGOV-659とMAP-243の2行を挿入・計数更新するヘルパー。
使い方: python3 .409-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第408回:' 行の直後に .409-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-658]' 行の直後に GOV-659 を挿入、
  '- [MAP-242]' 行の直後に MAP-243 を挿入、
  '## 地図・絵図（242件）'→'（243件）'・
  '## 行政・公的機関（656件）'→'（657件）'・
  '資料ファイル総数: 2036件'→'資料ファイル総数: 2038件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.409-bullet.txt')

LINES_GOV = [
    "- [GOV-659](gov/GOV-659.md) — 東京都公文書館情報検索システム掃引「樋口」「受樋」「樋桝」「水替」「鑑札」（2026-11-29取得）— ＦＧ－１２７安政4年（1854）神田橋御門外石垣樋桝急破簿冊・「小石川水車一件」簿冊・造兵司白堀通分水樋口1873-74・引取井戸木製鑑札制度1877・関口杉山三之助田用水樋口群1879-83・滝野川村紙漉鑑札1869の実務群〔repo初出〕 ／ 旧番号: — ／ 目録詳細確認（ai）",
]
LINE_MAP = "- [MAP-243](maps/MAP-243.md) — 東京都公文書館「文政十年八月　神田上水組合町々樋桝絵図(二十一号)」（1827・ＺＨ－４４７・江戸図・江戸関係図シリーズ）＝神田上水の組合町々の樋桝を示す江戸期絵図の所在〔repo初出・図面未閲覧〕 ／ 旧番号: — ／ 目録詳細確認（ai）"


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第409回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第409回:' in readme:
        print('README: 第409回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第408回:')]
        assert len(hits) == 1, 'README anchor 第408回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    changed = False
    if '- [GOV-659]' in index and '- [MAP-243]' in index:
        print('INDEX: GOV-659/MAP-243 already present; skip')
    else:
        assert '- [GOV-658]' in index, 'INDEX anchor GOV-658 missing'
        assert '- [MAP-242]' in index, 'INDEX anchor MAP-242 missing'
        assert '## 行政・公的機関（656件）' in index, 'INDEX 行政 heading mismatch'
        assert '## 地図・絵図（242件）' in index, 'INDEX 地図 heading mismatch'
        assert '資料ファイル総数: 2036件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        # GOV insertion
        phits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-658]')]
        assert len(phits) == 1, 'INDEX anchor GOV-658 found %d' % len(phits)
        for off, ln in enumerate(LINES_GOV, start=1):
            lines.insert(phits[0] + off, ln)
        # MAP insertion (after GOV insert; MAP anchor unaffected: earlier in file)
        mhits = [i for i, l in enumerate(lines) if l.startswith('- [MAP-242]')]
        assert len(mhits) == 1, 'INDEX anchor MAP-242 found %d' % len(mhits)
        lines.insert(mhits[0] + 1, LINE_MAP)
        index = '\n'.join(lines)
        index = index.replace('## 地図・絵図（242件）', '## 地図・絵図（243件）')
        index = index.replace('## 行政・公的機関（656件）', '## 行政・公的機関（657件）')
        index = index.replace('資料ファイル総数: 2036件', '資料ファイル総数: 2038件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        changed = True
        print('INDEX: GOV-659 and MAP-243 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-659]' in idx
    assert '- [MAP-243]' in idx
    assert '## 行政・公的機関（657件）' in idx
    assert '## 地図・絵図（243件）' in idx
    assert '資料ファイル総数: 2038件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
