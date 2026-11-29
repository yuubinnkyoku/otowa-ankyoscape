#!/usr/bin/env python3
# 第421回ヘルパー（第420回テンプレートをGOV-669の1行挿入へ簡素化）
# -*- coding: utf-8 -*-
"""第421回: READMEに実行記録bulletを挿入し、INDEXにGOV-669の1行を挿入・計数更新するヘルパー。
使い方: python3 .421-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.421-bullet.txt')

LINE_GOV669 = '- [GOV-669](gov/GOV-669.md) — 東京都公文書館情報検索システム「水車年期継続願 第八大区七小区谷原村110番地水車営業人田中又兵衛・岩堀義作 明治8年5月15日」＝千川上水道書類並図面・第139号 *014（1875年付・601.A8.14・MF市明Ⅰ明18-001 コマ0006-0500）（2026-11-29・第421回・「水車営業」掃引p2で検出・repo grep 0件＝repo初出）— 「谷原」掃引の行政記録群で谷原村＝石神井村大字谷原（現・練馬区谷原）の比定を提示＝千川上水の水車レーンに練馬区側datapointを追加（比定は目録レベル・座標比定は断定せず）・「鶴巻川」全文語掃引は1084702（GOV-667）のみの陰性 ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目取得・本文未見）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第421回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第421回:' in readme:
        print('README: 第421回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第420回:')]
        assert len(hits) == 1, 'README anchor 第420回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-669]' in index:
        print('INDEX: GOV-669 already present; skip')
    else:
        assert '## 行政・公的機関（666件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2076件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        # GOV-669 after GOV-668
        gh = [i for i, l in enumerate(lines) if l.startswith('- [GOV-668]')]
        assert len(gh) == 1, 'INDEX anchor GOV-668 found %d' % len(gh)
        lines.insert(gh[0] + 1, LINE_GOV669)
        index = '\n'.join(lines)
        # counts
        index = index.replace('## 行政・公的機関（666件）', '## 行政・公的機関（667件）')
        index = index.replace('資料ファイル総数: 2076件', '資料ファイル総数: 2077件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-669 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-669]' in idx, 'missing GOV-669'
    assert '## 行政・公的機関（667件）' in idx
    assert '資料ファイル総数: 2077件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第421回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
