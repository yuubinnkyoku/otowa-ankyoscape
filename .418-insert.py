#!/usr/bin/env python3
# 第418回ヘルパー（第417回テンプレートをGOV-664単独挿入へ適用）
# -*- coding: utf-8 -*-
"""第418回: READMEに実行記録bulletを挿入し、INDEXにGOV-664の1行を挿入・計数更新するヘルパー。
使い方: python3 .418-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.418-bullet.txt')

LINE_GOV664 = '- [GOV-664](gov/GOV-664.md) — 東京都公文書館情報検索システム掃引「井樋」457件・「水車営業」240件・「樋替」2件（2026-11-29取得）— 小日向水道町斎藤盛徳井樋取設願1877（repo初出・四河川直接はこの1件のみ）・「水車要録」簿冊目録レコード（1894）・「水道改良事務所取扱水車営業人名簿」簿冊目録凡例文言の直接確認（GOV-663要約の原文言格上げ） ／ 旧番号: — ／ 目録文言確認（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第418回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第418回:' in readme:
        print('README: 第418回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第417回:')]
        assert len(hits) == 1, 'README anchor 第417回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-664]' in index:
        print('INDEX: GOV-664 already present; skip')
    else:
        assert '## 行政・公的機関（661件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2069件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        gh = [i for i, l in enumerate(lines) if l.startswith('- [GOV-663]')]
        assert len(gh) == 1, 'INDEX anchor GOV-663 found %d' % len(gh)
        lines.insert(gh[0] + 1, LINE_GOV664)
        index = '\n'.join(lines)
        # counts
        index = index.replace('## 行政・公的機関（661件）', '## 行政・公的機関（662件）')
        index = index.replace('資料ファイル総数: 2069件', '資料ファイル総数: 2070件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-664 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-664]' in idx, 'missing GOV-664'
    assert '## 行政・公的機関（662件）' in idx
    assert '資料ファイル総数: 2070件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第418回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
