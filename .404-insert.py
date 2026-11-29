#!/usr/bin/env python3
# 第404回ヘルパー（第403回テンプレートをGOV行挿入＋GOV-649行更新へ適用）
# -*- coding: utf-8 -*-
"""第404回: READMEに実行記録bulletを挿入し、INDEXにGOV-650の1行を挿入・GOV-649行のstatus文言を更新・計数更新するヘルパー。
使い方: python3 .404-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第403回:' 行の直後に .404-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-649]' 行の直後に GOV-650 を挿入・同行のstatus文言を更新、
  '## 行政・公的機関（647件）'→'（648件）'・
  '資料ファイル総数: 2027件'→'資料ファイル総数: 2028件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.404-bullet.txt')

LINE_GOV650 = '- [GOV-650](gov/GOV-650.md) — 東京都公文書館クロス検索「水賦」279件・「樋枡」481件・「樋筋」469件・「通船」308件・「溜池」904件・「切通」319件・「樋線」77件掃引（全頁走査・2026-11-29・repo grep 0件＝repo初出）＝千川水道樋線実務・1869関口水車・1885三上水賦金令達等の新規6件— ①822464千川水道樋線現場日誌（明治15年7月7日着手・湯島切通坂町〜妻恋坂上・第2種水道＊千川上水道書類並図面・第139号・601.A8.14・MF市明Ⅰ明18-001）＝GOV-588の822436樋枡新設精算書と同一簿冊の工事実施側記録・②276345関口町外2ヶ村水下江戸川通船河原橋際へ民部省にて水車取立一件（1869・605.A7.06・画像公開i-repository）＝関口水車通時系列の最早datapoint・③382138関口鉄次郎分水樋筋修繕願（1882・612.B5.03）・④643113神田上水白堀筋泥溜場所の浚方通達（1873・606.D3.09）＝白堀維持運用・⑤000113773上水賦金及堀浚費徴簿 千歳村役場 明治29年度（1896・東京市編入町村文書・634.D3.20・国重要文化財指定）＝千川分水先村落の賦金徴収簿・⑥1647592麻布区十八年度水道分水賦金（1885-06-11・第496号令達・補助件名「第8章　玉川神田千川三上水　本府達」・第三法令類纂巻之27・632.A3.26）＝三上水章名の法定文言＝BOOK-065「江戸の三上水」の明治18年法令実務側接続 ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目・本文図面未見）（ai）'
GOV649_OLD_STATUS = '目録詳細確認（詳細頁表項目一部・本文図面未見）（ai）'
GOV649_NEW_STATUS = '目録詳細確認（詳細頁表項目取得・本文図面未見）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第404回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第404回:' in readme:
        print('README: 第403回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第403回:')]
        assert len(hits) == 1, 'README anchor 第403回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-650]' in index:
        print('INDEX: GOV-650 already present; skip')
    else:
        assert '## 行政・公的機関（647件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2027件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-649]')]
        assert len(phits) == 1, 'INDEX anchor GOV-649 found %d' % len(phits)
        lines.insert(phits[0] + 1, LINE_GOV650)
        index = '\n'.join(lines)
        assert GOV649_OLD_STATUS in index, 'INDEX GOV-649 status not found'
        index = index.replace(GOV649_OLD_STATUS, GOV649_NEW_STATUS, 1)
        index = index.replace('## 行政・公的機関（647件）', '## 行政・公的機関（648件）')
        index = index.replace('資料ファイル総数: 2027件', '資料ファイル総数: 2028件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-650 inserted; GOV-649 status updated; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-650]' in idx and GOV649_NEW_STATUS in idx
    assert '## 行政・公的機関（648件）' in idx
    assert '資料ファイル総数: 2028件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
# trigger re-push (paths filter first-push lesson, 第404回)
