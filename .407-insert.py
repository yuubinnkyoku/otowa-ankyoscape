#!/usr/bin/env python3
# 第407回ヘルパー（第405回テンプレートをGOV-655〜657の3行挿入へ適用）
# -*- coding: utf-8 -*-
"""第407回: READMEに実行記録bulletを挿入し、INDEXにGOV-655〜657の3行を挿入・計数更新するヘルパー。
使い方: python3 .407-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第406回:' 行の直後に .407-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-654]' 行の直後に GOV-655〜657 を挿入、
  '## 行政・公的機関（652件）'→'（655件）'・
  '資料ファイル総数: 2032件'→'資料ファイル総数: 2035件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.407-bullet.txt')

LINES_GOV = [
    "- [GOV-655](gov/GOV-655.md) — 東京都下水道局「工事情報詳細（板橋区）」ページ（2026-11-29取得）— 田柄川幹線再構築その６工事（桜川一丁目・東新町二丁目・8.7〜9.8・足立建設工業）＝田柄川幹線の現行再構築実務〔repo初出〕・下赤塚幹線その6/7・第二成増幹線・谷端川流域枝線群・仲宿界隈の送泥管その4 ／ 旧番号: — ／ 直接確認（ai）",
    "- [GOV-656](gov/GOV-656.md) — 東京都下水道局「工事情報詳細（練馬区）」ページ（2026-11-29取得）— 放射第35号線街路築造に伴う北町六丁目枝線工事（8.7〜9.2）＝田柄川緑道分断路線の行政側実装〔repo初出〕・大泉中幹線立坑設置工事（幹線名repo初出）・人孔浮上抑制対策 ／ 旧番号: — ／ 直接確認（ai）",
    "- [GOV-657](gov/GOV-657.md) — 東京都下水道局「工事情報詳細（文京区）」ページ（2026-11-29取得）— 後楽ポンプ所受変電設備再構築工事（5.12〜9.3）＝神田川4吐口の一つの設備更新〔repo初出〕・関口一丁目再構築その2（大洗堰界隈）・湯島×池之端再構築（白堀筋末端）＝明治期白堀レーン区域の2026年度実務 ／ 旧番号: — ／ 直接確認（ai）",
]


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第407回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第407回:' in readme:
        print('README: 第407回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第406回:')]
        assert len(hits) == 1, 'README anchor 第404回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-655]' in index:
        print('INDEX: GOV-655 already present; skip')
    else:
        assert '## 行政・公的機関（652件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2032件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-654]')]
        assert len(phits) == 1, 'INDEX anchor GOV-650 found %d' % len(phits)
        for off, ln in enumerate(LINES_GOV, start=1):
            lines.insert(phits[0] + off, ln)
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（652件）', '## 行政・公的機関（655件）')
        index = index.replace('資料ファイル総数: 2032件', '資料ファイル総数: 2035件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-655..657 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    for i in ('655', '656', '657'):
        assert ('- [GOV-' + i + ']') in idx
    assert '## 行政・公的機関（655件）' in idx
    assert '資料ファイル総数: 2035件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
