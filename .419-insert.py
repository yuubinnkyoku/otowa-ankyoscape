#!/usr/bin/env python3
# 第419回ヘルパー（第418回テンプレートをGOV-665/666の2行挿入へ適用）
# -*- coding: utf-8 -*-
"""第419回: READMEに実行記録bulletを挿入し、INDEXにGOV-665/666の2行を挿入・計数更新するヘルパー。
使い方: python3 .419-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.419-bullet.txt')

LINE_GOV665 = '- [GOV-665](gov/GOV-665.md) — 東京都公文書館情報検索システム掃引「千川」542件全走査（2026-11-29取得）— 千川上水道書類並図面・第139号追加分（享保7年御書付の千川関連記載・上野公園引用継続条約1880-81・実測図書入依頼1883）・王子紙幣寮抄紙局千川分水引入口見込1869・千川分水減量1883〜閉鎖方申出1902・上板橋宿引用願1882・千川大下水改修用地買収1912・都市計画千川用地買収登記1933（氷川下町71-8）・東上線復線千川溝渠設計図1930・千川排水区枝線第3号工事1937 ／ 旧番号: — ／ 目録文言確認（ai）'
LINE_GOV666 = '- [GOV-666](gov/GOV-666.md) — 東京都公文書館情報検索システム掃引「白堀」116件・「谷端」75件・「弦巻」216件・「水窪」40件（2026-11-29取得）— 音羽白堀小土手群（1874 造兵司構外北野神社下〜音羽町通花水橋 凡積・仕様書・内訳・地所買上の4件一組＝repo初出の工事入費明細）・白堀御普請凡積書1872（開削期）・白堀通21か所高札1873・白堀筋草堰取払1878（中野・上高井戸側村々）・谷端河川敷求積図1941（巣鴨6丁目・補助57号線）／弦巻216件は荏原郡弦巻村（世田谷）＝弦巻川と同名異村の陰性を記録 ／ 旧番号: — ／ 目録文言確認（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第419回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第419回:' in readme:
        print('README: 第419回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第418回:')]
        assert len(hits) == 1, 'README anchor 第418回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-665]' in index:
        print('INDEX: GOV-665 already present; skip')
    else:
        assert '## 行政・公的機関（662件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2070件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        gh = [i for i, l in enumerate(lines) if l.startswith('- [GOV-664]')]
        assert len(gh) == 1, 'INDEX anchor GOV-664 found %d' % len(gh)
        lines.insert(gh[0] + 1, LINE_GOV665)
        lines.insert(gh[0] + 2, LINE_GOV666)
        index = '\n'.join(lines)
        # counts
        index = index.replace('## 行政・公的機関（662件）', '## 行政・公的機関（664件）')
        index = index.replace('資料ファイル総数: 2070件', '資料ファイル総数: 2072件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-665/666 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-665]' in idx, 'missing GOV-665'
    assert '- [GOV-666]' in idx, 'missing GOV-666'
    assert '## 行政・公的機関（664件）' in idx
    assert '資料ファイル総数: 2072件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第419回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
