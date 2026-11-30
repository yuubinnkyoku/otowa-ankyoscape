#!/usr/bin/env python3
# 第425回ヘルパー（第424回テンプレートをBLOG-406の1行挿入版へ縮小）
# -*- coding: utf-8 -*-
"""第425回: READMEに実行記録bulletを挿入し、INDEXにBLOG-406の1行を挿入・計数更新するヘルパー。
使い方: python3 .425-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.425-bullet.txt')

BLOG_406 = '- [BLOG-406](blogs/BLOG-406.md) — FRIDAYデジタル「『暗渠が関係か？』なぜ渋谷区の住宅街に湧き水が…現場取材でわかった意外な“歴史的背景”」（講談社・2026-09-19）＝水窪川・弦巻川の合流先宇田川の源流部（初台）の道路湧水の現場取材（2026-11-30・第425回・unified_search検出・friday.kodansha.co.jp本文全文取得＝直接確認・repo grep 0件＝repo初出）— 渋谷区土木部道路課の2018年ごろ発生記録・原因調査中・工事否定文言〔確認: 記事転記〕・白玉稲荷大明神（代々木八幡宮管理・1947年崖崩落で遷座）の由緒と現役手押しポンプ〔確認〕・先代宮司伝聞の河骨川支流説（童謡『春の小川』の河骨川＝GOV-136の都側説と併置）と代々木郵便局向かいの川跡小道〔伝聞〕・山手トンネル湧水量変化の噂〔伝聞〕・昭和34年9月竣功「初台橋」親柱・欄干現存〔観察・repo初出〕・山内侯爵邸湧水池伝承〔伝聞〕 ／ 旧番号: — ／ 直接確認（friday.kodansha.co.jp本文全文・curl+NEXT_DATA抽出・第425回）（ai）'

BLOG_IDS = ['BLOG-406']
LINES = {'BLOG-406': BLOG_406}


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第425回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第425回:' in readme:
        print('README: 第425回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第424回:')]
        assert len(hits) == 1, 'README anchor 第424回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [BLOG-406]' in index:
        print('INDEX: entries already present; skip')
    else:
        for pid in BLOG_IDS:
            assert '- [%s]' % pid not in index, 'partial insert state %s' % pid
        assert '## ブログ・個人サイト（404件）' in index, 'INDEX ブログ heading mismatch'
        assert '資料ファイル総数: 2087件' in index, 'INDEX 総数 mismatch'
        anchor = '- [BLOG-405]'
        lines = index.split('\n')
        ph = [i for i, l in enumerate(lines) if l.startswith(anchor)]
        assert len(ph) == 1, 'INDEX anchor BLOG-405 found %d' % len(ph)
        pos = ph[0] + 1
        for pid in BLOG_IDS:
            lines.insert(pos, LINES[pid])
            pos += 1
        index = '\n'.join(lines)
        index = index.replace('## ブログ・個人サイト（404件）', '## ブログ・個人サイト（405件）')
        index = index.replace('資料ファイル総数: 2087件', '資料ファイル総数: 2088件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: BLOG-406 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    for pid in BLOG_IDS:
        assert '- [%s]' % pid in idx, 'missing %s' % pid
    assert '## ブログ・個人サイト（405件）' in idx
    assert '資料ファイル総数: 2088件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第425回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
