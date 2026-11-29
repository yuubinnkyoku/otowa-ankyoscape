#!/usr/bin/env python3
# 第414回ヘルパー（第413回テンプレートをGOV-661/662挿入へ適用）
# -*- coding: utf-8 -*-
"""第414回: READMEに実行記録bulletを挿入し、INDEXにGOV-661/662の2行を挿入・計数更新するヘルパー。
使い方: python3 .414-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第413回:' 行の直後に .414-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-660]' 行の直後に GOV-661/662 を挿入、
  '## 行政・公的機関（658件）'→'（660件）'・
  '資料ファイル総数: 2058件'→'資料ファイル総数: 2060件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.414-bullet.txt')

LINES_GOV = [
    '- [GOV-661](gov/GOV-661.md) — 東京都公文書館情報検索システム掃引「水税」69件全走査（2026-11-29取得）— 水税規則本体の明治4年5月3日達（1637898）・規則6ヶ条1871・1874年聞小間法転換達（635932）・官省樋枡修繕分担1873・明治5年営繕掛水税調群・白堀木樋崩筒取調1873・水番人給料の水税定額金支給1873・田用水懸り高調査（入間県・新座郡野火止村書上帳9冊）・高田村流水税願1877＝水税から賦金への制度移行（1871-77）の実務群〔repo初出〕 ／ 旧番号: — ／ 目録詳細確認（ai）',
    '- [GOV-662](gov/GOV-662.md) — 東京都公文書館情報検索システム掃引「樋管」13件・「樋蓋」8件全走査（2026-11-29取得）— 神田玉川千川３上水路樋管改造修繕の水功回答1882（検疫局）・北豊島郡長の道路樋管埋設願処分方照会1901・橋梁樋管木石鉄物払下代上納方達1875・下谷黒門町上水樋蓋1881・四谷区水車樋蓋修繕1894（「水車ニ関スル書類」簿冊の実在）＝三上水樋管・樋管系実務群〔repo初出〕 ／ 旧番号: — ／ 目録詳細確認（ai）',
]

def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第414回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第414回:' in readme:
        print('README: 第414回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第413回:')]
        assert len(hits) == 1, 'README anchor 第413回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-661]' in index:
        print('INDEX: GOV-661 already present; skip')
    else:
        assert '## 行政・公的機関（658件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2058件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-660]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-660 found %d' % len(ghits)
        for off, ln in enumerate(LINES_GOV, start=1):
            lines.insert(ghits[0] + off, ln)
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（658件）', '## 行政・公的機関（660件）')
        index = index.replace('資料ファイル総数: 2058件', '資料ファイル総数: 2060件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-661/662 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-662]' in idx
    assert '## 行政・公的機関（660件）' in idx
    assert '資料ファイル総数: 2060件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
