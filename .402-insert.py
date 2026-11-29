#!/usr/bin/env python3
# 第402回ヘルパー（第401回テンプレートをGOV 2行挿入＋BLOG-132行更新へ適用）
# -*- coding: utf-8 -*-
"""第402回: READMEに実行記録bulletを挿入し、INDEXにGOV-648・GOV-649の2行を挿入・BLOG-132行の公開年表記を更新・計数更新するヘルパー。
使い方: python3 .402-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第401回:' 行の直後に .402-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-647]' 行の直後に GOV-648・GOV-649 を挿入、
  '- [BLOG-132]' 行の「（2022年・Wayback取得）」→「（2021-02-07公開・Wayback取得・第402回にdatePublished直確認）」に更新、
  '## 行政・公的機関（645件）'→'（647件）'・
  '資料ファイル総数: 2023件'→'資料ファイル総数: 2025件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.402-bullet.txt')

LINE_GOV648 = '- [GOV-648](gov/GOV-648.md) — 東京都公文書館クロス検索「給水塔」3件・「配水塔」18件・「給水所」3件掃引＝荒玉水道給水塔第3号配水塔建図・第4号野方配水塔構造図・第5号大谷口配水塔構造図（いずれも昭和15年1940・河港課・上下水道冊の１〔322.B8.03〕・MF府昭15-049・pkey 1378988/1378989/1378990）（2026-11-29・第402回・repo grep 0件＝repo初出）— **大谷口配水塔（PAP-031: 1931完成・1972使用停止・2005取壊し）の府（都）側一次構造図（縮尺1/100）が目録レベルで特定**＝BLOG-388（大谷口給水所沿革）と整合するが管理移行年次は本文未見で断定しない・昭和7〜9年の河港課配水塔設計図群（1238943配水塔築造工作場1932・1239067配水塔詳細図1934等）は荒玉水道建設期と年代が重なるが比定未解決・「給水所」3件（本郷元町給水所1927/1929・聖ヶ丘給水所パンフレット）は四河川直接文言なし〔陰性〕 ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目・図面未見）（ai）'
LINE_GOV649 = '- [GOV-649](gov/GOV-649.md) — 東京都公文書館クロス検索「水道端」294件全走査（第402回初実施・pkey確認済み実務群は13件）＝小日向水道端町の神田上水私的取水実務群（蘭武成の枝樋修理3件〔612273/646629/646630/646635・1872〕・清水小十郎・小山正成の竹樋伏替願〔998541・1875・図面あり〕・丸家善七の引井取埋受桝落成届〔510763・1877〕・中島栄忠の引井埋立検査願〔1018825・1877〕・田沢元恒の吹井通常井願・出来届〔687919/687920・1878〕・樋水妨害願〔688819・1878〕・樋蓋修繕照会〔370419/370604・1881〕・上水板修繕照会〔999527・1882〕）（2026-11-29・第402回・repo grep 0件＝repo初出）— **白堀（神田上水）沿い・上流側の小日向水道端町での私的取水（枝樋・引井・吹井・竹樋）実務が1872〜82年の一次記録で追える**＝GOV-637〜641・646の関口・大洗堰・下流側レーンへの補完・「枝樋」「引井」「吹井」の施設類型が千川側（GOV-099/323/617）と共通・294件の約280件は地券・墓地等の地名実務で陰性確認済み ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目一部・本文図面未見）（ai）'

OLD_BLOG132 = '- [BLOG-132](blogs/BLOG-132.md) — 地図子「谷端川・小石川を歩く−1 水源からJR板橋駅まで」（2022年・Wayback取得） ／ 旧番号: — ／ 直接確認（ai）'
NEW_BLOG132 = '- [BLOG-132](blogs/BLOG-132.md) — 地図子「谷端川・小石川を歩く−1 水源からJR板橋駅まで」（2021-02-07公開・Wayback取得・第402回にdatePublished直確認＝従来の「2022年11月27日」はWayback採取日起源の誤り） ／ 旧番号: — ／ 直接確認（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第402回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第402回:' in readme:
        print('README: 第402回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第401回:')]
        assert len(hits) == 1, 'README anchor 第401回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-648]' in index:
        print('INDEX: GOV-648 already present; skip')
    else:
        assert '## 行政・公的機関（645件）' in index, 'INDEX 行政 heading mismatch'
        assert '資料ファイル総数: 2023件' in index, 'INDEX 総数 mismatch'
        assert OLD_BLOG132 in index, 'INDEX BLOG-132 old line mismatch'
        lines = index.split('\n')
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-647]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-647 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINE_GOV648)
        lines.insert(ghits[0] + 2, LINE_GOV649)
        index = '\n'.join(lines)
        index = index.replace(OLD_BLOG132, NEW_BLOG132)
        index = index.replace('## 行政・公的機関（645件）', '## 行政・公的機関（647件）')
        index = index.replace('資料ファイル総数: 2023件', '資料ファイル総数: 2025件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: 2 GOV lines inserted; BLOG-132 line updated; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-648]' in idx and '- [GOV-649]' in idx
    assert '（2021-02-07公開・Wayback取得・第402回にdatePublished直確認' in idx
    assert '## 行政・公的機関（647件）' in idx
    assert '資料ファイル総数: 2025件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
