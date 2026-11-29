#!/usr/bin/env python3
# 第417回ヘルパー（第416回テンプレートをBOOK-341〜344/MAP-244挿入＋PAP-031行更新へ適用）
# -*- coding: utf-8 -*-
"""第417回: READMEに実行記録bulletを挿入し、INDEXにBOOK-341〜344・MAP-244の5行を挿入・PAP-031行を更新・計数更新するヘルパー。
使い方: python3 .417-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.417-bullet.txt')

LINE_BOOK341 = '- [BOOK-341](books/BOOK-341.md) — 荒玉水道町村組合『荒玉水道誌 前編』（1931）＋『荒玉水道抄誌』（1931）（NDL R000000001-I04111104007138・R100000136-I1970586434907889739）（2026-11-29・第417回・PAP-031参考文献＋NDL OpenSearch書誌確認・repo grep 0件＝repo初出）— 荒玉水道（1925年組合・千川上水/谷端川流域の近代水道）の組合自身による1931年一次史誌2点＝大谷口・野方両配水塔（PAP-031/150・GOV-648）より早い建設直後の体制記録候補（「前編」の続編有無は未確認・本文未取得） ／ 旧番号: — ／ 所在のみ（PAP-031参考文献・NDL書誌・本文未取得）（ai）'
LINE_BOOK342 = '- [BOOK-342](books/BOOK-342.md) — 東京都水道局・東京水道サービス『大谷口給水所既存配水塔記録保存委託報告書』『同要約版』『同図面集』（2004・3点）（2026-11-29・第417回・PAP-031参考文献12)による実在確認・NDL書誌なし・repo grep 0件＝repo初出）— 大谷口配水塔（1931完成・1972使用停止・2005取壊し）の解体直前2004年に都水道局が実施した記録保存調査の3点セット＝建設時図面（GOV-648・1940構造図）→解体時記録（本件）→後世研究（PAP-031/150）の三層の中核（実物・公開状況は未確認・都水道局/都公文書館/水道歴史館の所蔵確認が次の一手） ／ 旧番号: — ／ 所在のみ（PAP-031参考文献・NDL書誌なし・本文未取得）（ai）'
LINE_BOOK343 = '- [BOOK-343](books/BOOK-343.md) — 中島工学博士記念事業会編『中島工学博士記念日本水道史』（1927）＋『附図』（NDL R000000001-I47111100078808・附図I47111100078812ほか複数レコード）（2026-11-29・第417回・PAP-031参考文献13)＋NDL OpenSearch書誌確認・repo grep 0件＝repo初出）— 明治水道技師中島鋭治の記念事業会による1927年の編纂書（PAP-031の「planned by Eiji Nakajima」中島洋吉＝荒玉水道技師との人物関係の明記有無は本文未見で断定しない）＝江戸三上水（神田・玉川・千川）の大正末〜昭和初期の評価史の定点資料候補（千川上水文言の有無は本文未見） ／ 旧番号: — ／ 所在のみ（PAP-031参考文献・NDL書誌・本文未取得）（ai）'
LINE_BOOK344 = '- [BOOK-344](books/BOOK-344.md) — 東京市役所『大東京水道計画ニ関スル調書』（1931・NDL R000000001-I13111100583481・I13111100583697）＋『隣接五郡に於ける上水道に関する調書』（1932）（2026-11-29・第417回・PAP-031参考文献1)2)＋NDL OpenSearch書誌確認・repo grep 0件＝repo初出）— 1932年隣接五郡82町村編入（GOV-259市域拡張史）直前の東京市水道計画・五郡上水道の公式調書＝荒玉水道（1925組合）給水区域の東京市水道への再編計画過程の記録候補で大谷口・野方両配水塔の建設期（1931-32）と同年（千川上水・谷端川文言の有無は本文未見） ／ 旧番号: — ／ 所在のみ（PAP-031参考文献・NDL書誌・本文未取得）（ai）'
LINE_MAP244 = '- [MAP-244](maps/MAP-244.md) — 『荒玉水道敷設計画一般図 : [荒玉水道抄誌付図]』（NDL R000000001-I25111497452・R100000001-I13111100668548）（2026-11-29・第417回・NDL OpenSearch「荒玉水道」title掃引・repo grep 0件＝repo初出）— 荒玉水道の当初敷設計画の一般図＝BOOK-341『荒玉水道抄誌』の付図で、PAP-149『荒玉水道図』研究の対象図面系と同根の可能性（同一性・縮尺は画像閲覧まで断定しない・画像未閲覧） ／ 旧番号: — ／ 所在のみ（NDL OpenSearch書誌確認・画像未閲覧）（ai）'

PAP031_OLD = '／ 書誌・アブストラクト直接確認（本文PDF未取得）（ai）'
PAP031_NEW = '／ 書誌・アブストラクト直接確認・本文PDF取得（画像ベース・判読未実施）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第417回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第417回:' in readme:
        print('README: 第417回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第416回:')]
        assert len(hits) == 1, 'README anchor 第416回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [BOOK-341]' in index:
        print('INDEX: BOOK-341 already present; skip')
    else:
        assert '## 地図・絵図（243件）' in index, 'INDEX 地図 heading mismatch'
        assert '## 書籍・雑誌・メディア（339件）' in index, 'INDEX 書籍 heading mismatch'
        assert '資料ファイル総数: 2064件' in index, 'INDEX 総数 mismatch'
        assert PAP031_OLD in index, 'INDEX PAP-031 status tail mismatch'
        lines = index.split('\n')
        # MAP-244 after MAP-243
        mh = [i for i, l in enumerate(lines) if l.startswith('- [MAP-243]')]
        assert len(mh) == 1, 'INDEX anchor MAP-243 found %d' % len(mh)
        lines.insert(mh[0] + 1, LINE_MAP244)
        # BOOK-341..344 after BOOK-340
        bh = [i for i, l in enumerate(lines) if l.startswith('- [BOOK-340]')]
        assert len(bh) == 1, 'INDEX anchor BOOK-340 found %d' % len(bh)
        for ln in [LINE_BOOK344, LINE_BOOK343, LINE_BOOK342, LINE_BOOK341]:
            lines.insert(bh[0] + 1, ln)
        index = '\n'.join(lines)
        # PAP-031 status update
        index = index.replace(PAP031_OLD, PAP031_NEW, 1)
        # counts
        index = index.replace('## 地図・絵図（243件）', '## 地図・絵図（244件）')
        index = index.replace('## 書籍・雑誌・メディア（339件）', '## 書籍・雑誌・メディア（343件）')
        index = index.replace('資料ファイル総数: 2064件', '資料ファイル総数: 2069件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: BOOK-341..344/MAP-244 inserted; PAP-031 updated; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    for k in ['- [BOOK-341]', '- [BOOK-342]', '- [BOOK-343]', '- [BOOK-344]', '- [MAP-244]']:
        assert k in idx, 'missing %s' % k
    assert '## 地図・絵図（244件）' in idx
    assert '## 書籍・雑誌・メディア（343件）' in idx
    assert '資料ファイル総数: 2069件' in idx
    assert PAP031_NEW in idx
    assert PAP031_OLD not in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
