#!/usr/bin/env python3
# retrigger: 392 (paths filter firing)
# -*- coding: utf-8 -*-
"""第392回: READMEに実行記録bulletを挿入し、INDEXにGOV-641の1行を挿入・計数更新するヘルパー。
使い方: python3 .392-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第391回:' 行の直後に .392-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-640]' 行の直後に GOV-641 の1行を挿入し、
  '## 行政・公的機関（638件）'→'（639件）'、
  '資料ファイル総数: 1993件'→'1994件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.392-bullet.txt')

LINES = {}
LINES['GOV-641'] = '- [GOV-641](gov/GOV-641.md) — 東京都公文書館クロス検索「水番」掃引の全300件走査（第2・3頁＝第389回未走査分を解消・2026-11-28・第392回・詳細頁表項目直接取得＝目録詳細確認・repo grep 0件＝repo初出）— 新規9件（11レコード）: ①**明和度（1764〜72）以来の関口村水番人代替其外共一件（江戸明治期史料・ＦＧ－１３８・MF0309-0380）＝水番人職の江戸期からの連続性を示す目録記録〔repo初出〕**②**関口大洗堰脇水番屋の絵図面往復群（1871年5月・608333/608334/608337・605.C5.02・608334に〔図面〕表記）＝大洗堰周辺の絵図面の実在候補（弦巻川・白堀系頭部施設の図面史料候補）**③**大請堰の差塞揚下げに用いる御道具の預かり品書（1872・椙山喜三郎）**④杉山喜三郎の水勢利通の伺（1876）⑤**戸塚村の神田上水堀内溺死届（1877）＝白堀戸塚村区間の通水実態の傍証**（GOV-638渡辺一敏の所属村と同村名）⑥**駒塚橋の溺死流掛り届（1873・杉山喜三郎の上水見廻り経路上）＝GAZ-097『江戸志』の駒塚橋起源譚の明治期行政側datapoint**⑦白堀筋の出水届（1878）⑧**干魃に付関口水道町樋口差塞の水番人への達（1878）＝1878→1881（GOV-638①）→1883（GOV-639①）の渇水時通水制限運用の系譜が3点に**＋同簿冊の中堤板柵崩込届⑨杉山喜三郎の水増の儀届（1882）＝**杉山喜三郎の実務系列が1873〜1882の10年分のレコードで確認できるようになった点が今回の最大の進展** ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目直接取得・ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第392回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第392回:' in readme:
        print('README: 第392回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第391回:')]
        assert len(hits) == 1, 'README anchor 第391回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-641]' in index:
        print('INDEX: GOV-641 already present; skip')
    else:
        assert '## 行政・公的機関（638件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 1993件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-640]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-640 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINES['GOV-641'])
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（638件）', '## 行政・公的機関（639件）')
        index = index.replace('資料ファイル総数: 1993件', '資料ファイル総数: 1994件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-641 inserted; counts updated')


if __name__ == '__main__':
    main()
