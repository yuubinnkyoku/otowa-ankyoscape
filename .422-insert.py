#!/usr/bin/env python3
# 第422回ヘルパー（第421回テンプレートをPAP-164・BLOG-405の2行挿入版へ拡張）
# -*- coding: utf-8 -*-
"""第422回: READMEに実行記録bulletを挿入し、INDEXにPAP-164・BLOG-405の2行を挿入・計数更新するヘルパー。
使い方: python3 .422-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.422-bullet.txt')

LINE_PAP164 = '- [PAP-164](papers/PAP-164.md) — 望月裕・平山育男「戦前期公営水道における水道配水塔 : 構造とデザインの関係(計画系)」『日本建築学会北陸支部研究報告集』49号 pp.331-334（2006-07-09・ISSN 03859622・NAID 110006888863・CiNii crid 1570854177253912704）（2026-11-29・第422回・CiNii OpenSearch RSS「配水塔」掃引で検出・repo grep 0件＝repo初出）— 戦前期配水塔全国57基建設・23基現存の基礎集計と造形要因（容積・高さ・工費）の分析＝大谷口配水塔レーン（PAP-031/150/163・GOV-648・BOOK-342）に全国比較の文脈を与える背景文献候補（本文未取得・大谷口の集計含有は断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSS書誌・抄録確認・本文未取得）（ai）'
LINE_BLOG405 = '- [BLOG-405](blogs/BLOG-405.md) — 福ヒット「2026年4月　谷端川の水源から要町まで」（4travel・2026-04-25実走）（2026-11-29・第422回・unified_search検出・open_urlで本文全文取得＝直接確認・repo grep 0件＝repo初出）— 谷端川源流〜椎名町間（緑道未整備・住宅街歩道の現況〔観察〕）・粟島神社弁天池=水源〔伝聞〕の2026年4月の通時補間観察（BLOG-114と同月の別観察者）・椎名町駅南口旧流路読み〔推定〕・宮下橋・霜田橋経由の南緑道実走＝BLOG-069/138の橋名観察群に加算・同一著者の12046659は403/Wayback未収蔵で収蔵監視継続 ／ 旧番号: — ／ 直接確認（4travel本文全文・open_url経路・第422回）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第422回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第422回:' in readme:
        print('README: 第422回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第421回:')]
        assert len(hits) == 1, 'README anchor 第421回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-164]' in index and '- [BLOG-405]' in index:
        print('INDEX: both entries already present; skip')
    else:
        assert '- [PAP-164]' not in index and '- [BLOG-405]' not in index, 'partial insert state'
        assert '## 論文・研究報告・データ（161件）' in index, 'INDEX 論文 heading mismatch'
        assert '## ブログ・個人サイト（403件）' in index, 'INDEX ブログ heading mismatch'
        assert '資料ファイル総数: 2077件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        # PAP-164 after PAP-163
        ph = [i for i, l in enumerate(lines) if l.startswith('- [PAP-163]')]
        assert len(ph) == 1, 'INDEX anchor PAP-163 found %d' % len(ph)
        lines.insert(ph[0] + 1, LINE_PAP164)
        # BLOG-405 after BLOG-404
        bh = [i for i, l in enumerate(lines) if l.startswith('- [BLOG-404]')]
        assert len(bh) == 1, 'INDEX anchor BLOG-404 found %d' % len(bh)
        lines.insert(bh[0] + 1, LINE_BLOG405)
        index = '\n'.join(lines)
        # counts
        index = index.replace('## 論文・研究報告・データ（161件）', '## 論文・研究報告・データ（162件）')
        index = index.replace('## ブログ・個人サイト（403件）', '## ブログ・個人サイト（404件）')
        index = index.replace('資料ファイル総数: 2077件', '資料ファイル総数: 2079件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-164 and BLOG-405 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [PAP-164]' in idx, 'missing PAP-164'
    assert '- [BLOG-405]' in idx, 'missing BLOG-405'
    assert '## 論文・研究報告・データ（162件）' in idx
    assert '## ブログ・個人サイト（404件）' in idx
    assert '資料ファイル総数: 2079件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第422回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
