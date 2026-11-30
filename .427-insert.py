#!/usr/bin/env python3
# 第427回ヘルパー（第425回テンプレートをGOV-670/671の2行挿入版へ改造）
# -*- coding: utf-8 -*-
"""第427回: READMEに実行記録bulletを挿入し、INDEXにGOV-670/671の2行を挿入・計数更新するヘルパー。
使い方: python3 .427-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.427-bullet.txt')

GOV_670 = '- [GOV-670](gov/GOV-670.md) — 東京都公文書館「水車ニ関スル書類」専門簿冊群の全体像（620.B4.05/06・621.A5.12/13・621.C4.11/12・622.D5.01/02＝明治27〜30年・8冊・国重要文化財・紙）＋「水車営業」掃引p3残余（小石川区器械変更1894・宇野伊兵衛不認可1895・渋谷町大字中洗廃業1913・品川用水路水車営業組合1886・地方税免税1899・水車営業願取扱制度1877）（2026-11-30・第427回・GETレシピ復旧分の掃引・repo grep 0件＝repo初出）— 水車営業行政の府内主管変遷（第一課→内務部第二課土木掛→第二課）が簿冊階層で確認できる＝GOV-662②の「所蔵系列ヒント」を実態の簿冊群に格上げ・「水車営業」240件掃引が完走（p1=GOV-618・p2=GOV-663/669・p3=本回） ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目取得・本文未見）（ai）'
GOV_671 = '- [GOV-671](gov/GOV-671.md) — 東京都公文書館「谷原」掃引p2〜p5（420件全走査・第421回回送分）＝谷原村（現・練馬区谷原）の地籍・土地利用3件（延宝2年1674「寅御縄打帳写」・官有不毛地取調書1877・大正5年官民有地交換の字堀北用例1916）（2026-11-30・第427回・repo grep 0件＝repo初出）— 堤塘下草刈取願い1883（715964）＝GOV-588既出・水車再開願1875・川筋浚方請書1877（822371/822385）＝GOV-617既出の重複確認を含む・字堀北は地名対照表に行を新設（堀の字と千川上水堀の関係は断定せず） ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目取得・本文未見）（ai）'

GOV_IDS = ['GOV-670', 'GOV-671']
LINES = {'GOV-670': GOV_670, 'GOV-671': GOV_671}


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第427回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第427回:' in readme:
        print('README: 第427回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第425回:')]
        assert len(hits) == 1, 'README anchor 第425回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-670]' in index:
        print('INDEX: entries already present; skip')
    else:
        for pid in GOV_IDS:
            assert '- [%s]' % pid not in index, 'partial insert state %s' % pid
        assert '## 行政・公的機関（667件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2088件 / 旧番号対応: 70件' in index, 'INDEX 総数 mismatch'
        anchor = '- [GOV-669]'
        lines = index.split('\n')
        ph = [i for i, l in enumerate(lines) if l.startswith(anchor)]
        assert len(ph) == 1, 'INDEX anchor GOV-669 found %d' % len(ph)
        pos = ph[0] + 1
        for pid in GOV_IDS:
            lines.insert(pos, LINES[pid])
            pos += 1
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（667件）', '## 行政・公的機関（669件）')
        index = index.replace('資料ファイル総数: 2088件 / 旧番号対応: 70件', '資料ファイル総数: 2090件 / 旧番号対応: 70件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-670/671 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    for pid in GOV_IDS:
        assert '- [%s]' % pid in idx, 'missing %s' % pid
    assert '## 行政・公的機関（669件）' in idx
    assert '資料ファイル総数: 2090件 / 旧番号対応: 70件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第427回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
