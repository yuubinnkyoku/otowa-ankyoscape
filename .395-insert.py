#!/usr/bin/env python3
# retrigger: 395 (paths filter firing)
# -*- coding: utf-8 -*-
"""第395回: READMEに実行記録bulletを挿入し、INDEXにGOV-643・BLOG-396の2行を挿入・計数更新するヘルパー。
使い方: python3 .395-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第394回:' 行の直後に .395-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-642]' 行の直後に GOV-643、'- [BLOG-395]' 行の直後に BLOG-396 の1行ずつを挿入し、
  '## 行政・公的機関（640件）'→'（641件）'、
  '## ブログ・個人サイト（394件）'→'（395件）'、
  '資料ファイル総数: 1997件'→'1999件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.395-bullet.txt')

LINES = {}
LINES['GOV-643'] = '- [GOV-643](gov/GOV-643.md) — 練馬区立石神井公園ふるさと文化館・分室 所蔵品アーカイブ「くらしの道具」カテゴリ（c=4・全260レコード）の水系関連5レコード（131-0045・139-0034・139-0048・253-0010・253-0014・詳細頁本文取得）（2026-11-28・第395回・repo grep 0件＝repo初出）— **橋銘板10種（竣工年月日記載・うち中之橋・東山下橋・新小橋・道楽橋・糀谷橋・小橋・四の宮宿橋の7橋名はrepo初出）**・**木樋実物2点（139-0034=304×46×48cm・139-0048=41cm）**・水車歯車（253-0014・径23.5cm）・水車用の石臼（253-0010・内径36cm）＝第195回のフィルム・文書・地図走査（GOV-418/419・MAP-197〜204）に続く未走査カテゴリの初走査〔対象河川・出所の記載なし＝画像判読・館側照会待ち・断定しない〕 ／ 旧番号: — ／ 直接確認（目録文言・ai）'
LINES['BLOG-396'] = '- [BLOG-396](blogs/BLOG-396.md) — 村田英之「逃避の散歩 218．田柄川の暗渠」（note.com/hide_murata・2025-10-11）（2026-11-28・第395回・本文全文取得＝直接確認・repo grep 0件＝repo初出）— 田柄川緑道の2025年全区間実走＝**愛宕橋〔repo初出橋名〕・たなはし歩道橋（環八練馬北町陸橋上〔repo初出〕）**・橋名板の車止め流用（円明橋〜今神橋・宮元橋・仲一橋）・「田柄川幹線水位状況」標識3地点分布（東田柄橋・池の上橋追加）・親水施設の無水状態（2025年）・管理起点の独立確認・放射35号線/川越街道による分断・綱吉御殿跡碑・桜川緑道→桜橋合流点＝wanjin2017・ORG-051 2021に続く**第三の通時観察** ／ 旧番号: — ／ 直接確認（本文全文・第395回）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第395回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第395回:' in readme:
        print('README: 第395回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第394回:')]
        assert len(hits) == 1, 'README anchor 第394回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-643]' in index and '- [BLOG-396]' in index:
        print('INDEX: GOV-643/BLOG-396 already present; skip')
    else:
        assert '## 行政・公的機関（640件）' in index, 'INDEX 行政 heading mismatch'
        assert '## ブログ・個人サイト（394件）' in index, 'INDEX ブログ heading mismatch'
        assert '資料ファイル総数: 1997件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-642]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-642 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINES['GOV-643'])
        bhits = [i for i, l in enumerate(lines) if l.startswith('- [BLOG-395]')]
        assert len(bhits) == 1, 'INDEX anchor BLOG-395 found %d' % len(bhits)
        lines.insert(bhits[0] + 1, LINES['BLOG-396'])
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（640件）', '## 行政・公的機関（641件）')
        index = index.replace('## ブログ・個人サイト（394件）', '## ブログ・個人サイト（395件）')
        index = index.replace('資料ファイル総数: 1997件', '資料ファイル総数: 1999件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-643/BLOG-396 inserted; counts updated')


if __name__ == '__main__':
    main()
