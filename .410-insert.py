#!/usr/bin/env python3
# 第410回ヘルパー（第409回テンプレートをGOV-660の1行挿入へ適用）
# -*- coding: utf-8 -*-
"""第410回: READMEに実行記録bulletを挿入し、INDEXにGOV-660の1行を挿入・計数更新するヘルパー。
使い方: python3 .410-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第409回:' 行の直後に .410-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-659]' 行の直後に GOV-660 を挿入、
  '## 行政・公的機関（657件）'→'（658件）'・
  '資料ファイル総数: 2038件'→'資料ファイル総数: 2039件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.410-bullet.txt')

LINES_GOV = [
    "- [GOV-660](gov/GOV-660.md) — 東京都公文書館情報検索システム掃引「元樋」「吐樋」「水道樋」「上水樋」「古樋払下」「樋払」「呼井」「元樋口」（2026-11-29取得）— 水税取立規則1871・菖蒲町吐樋呼井戸1872・上水元樋修繕・差塞群1877-82・竜の口営繕局樋枡払触1869・古樋払下願1879-81・田中芳男の俎橋際水溜願1877・徳川茂承邸内分水願1875・小石川水車一件簿冊の国重文指定と画像公開・赤坂区水道樋線図（水道河川橋梁）の実務群〔repo初出〕 ／ 旧番号: — ／ 目録詳細確認（ai）",]


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第410回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第410回:' in readme:
        print('README: 第410回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第409回:')]
        assert len(hits) == 1, 'README anchor 第409回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-660]' in index:
        print('INDEX: GOV-660 already present; skip')
    else:
        assert '## 行政・公的機関（657件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2038件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-659]')]
        assert len(phits) == 1, 'INDEX anchor GOV-659 found %d' % len(phits)
        for off, ln in enumerate(LINES_GOV, start=1):
            lines.insert(phits[0] + off, ln)
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（657件）', '## 行政・公的機関（658件）')
        index = index.replace('資料ファイル総数: 2038件', '資料ファイル総数: 2039件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-660 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-660]' in idx
    assert '## 行政・公的機関（658件）' in idx
    assert '資料ファイル総数: 2039件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
