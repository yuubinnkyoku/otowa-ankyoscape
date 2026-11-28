#!/usr/bin/env python3
# 第400回ヘルパー（第399回テンプレートをGOV単独挿入へ縮小）
# -*- coding: utf-8 -*-
"""第400回: READMEに実行記録bulletを挿入し、INDEXにGOV-646の1行を挿入・計数更新するヘルパー。
使い方: python3 .400-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第398回:' 行の直後に .400-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-645]' 行の直後に GOV-646 の1行を挿入し、
  '## 行政・公的機関（643件）'→'（644件）'・
  '資料ファイル総数: 2015件'→'資料ファイル総数: 2016件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.400-bullet.txt')

LINES = {}
LINES['GOV-646'] = '- [GOV-646](gov/GOV-646.md) — 東京都公文書館クロス検索「掛樋」137件全走査＋「大洗堰」「水戸邸」「水路図」掃引で新規特定した神田上水・千川系の実務20件（2026-11-28・第400回・repo grep 0件＝repo初出）— ①**江戸期の水道河川橋梁簿冊2件＝ＦＧ－１３１「小石川水戸殿屋敷内神田上水掛樋御普請一件 享和三年」（1803）・ＦＧ－１２９「神田上水神田橋御門外…掛樋桝井戸共御修復一件 安政五年」（1858）**＋水戸邸内掛樋の明治2年終焉群（水留達・古樋払下げ触・漏水厳重申渡し）＝水戸邸内区間の享和3年→明治2年工程記録②**関口水車の掛樋群＝田村半兵衛1872年掛替届・完了願→1875年仮樋願（GOV-639③の隣接綴込）→鷹安卯兵衛1878/1881年→田村鈴1883年分水樋流末江戸川架換願＝関口水車通時系列（1776→1864→1872→1875→1881→1883→1912地籍）に1872・1878・1881・1883のdatapoint**③**大洗堰実務群＝1878年白堀筋関口大洗堰→水源井ノ頭池の全線丈量着手通達（沿線16村以上）・1883年官費修繕・1885年吐口取広願指令・昭和2〜3年〓門並びに余水吐堰修繕工事（水道維持費・原水設備費）＝大洗堰が昭和初期まで近代水道の原水設備だった行政記録（BLOG-375の直前の維修実務）**④白堀筋3見守の給金（森山伊兵衛の「水道橋外掛樋見守」所属が初確認）・会計組入改正伺（1873・上水費→一般入費）・関村横切下水掛樋新設費流用（1885）・渡辺惟一の水車設置願（1904・GOV-638渡辺一敏との家関係は断定せず）。「樋札」0件陰性・「水路図」18件はMAP-060/GOV-633⑤以外管外・「給水」2,379件は回送 ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目直接取得・本文・図面未見）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第400回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第400回:' in readme:
        print('README: 第399回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第399回:')]
        assert len(hits) == 1, 'README anchor 第399回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-646]' in index:
        print('INDEX: GOV-646 already present; skip')
    else:
        assert '## 行政・公的機関（643件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2015件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-645]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-645 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINES['GOV-646'])
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（643件）', '## 行政・公的機関（644件）')
        index = index.replace('資料ファイル総数: 2015件', '資料ファイル総数: 2016件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-646 inserted; counts updated')


if __name__ == '__main__':
    main()
