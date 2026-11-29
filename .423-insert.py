#!/usr/bin/env python3
# 第423回ヘルパー（第422回テンプレートをPAP-165・166の2行挿入版へ拡張）
# -*- coding: utf-8 -*-
"""第423回: READMEに実行記録bulletを挿入し、INDEXにPAP-165・PAP-166の2行を挿入・計数更新するヘルパー。
使い方: python3 .423-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.423-bullet.txt')

LINE_PAP165 = '- [PAP-165](papers/PAP-165.md) — 樋口晴彦「事例で学ぶリスクマネジメント(第2回)マニュアル依存が誘発した雑司ヶ谷下水道事故」『日経情報ストラテジー = Nikkei information strategy』18巻1号 pp.144-147（2009-02・ISSN 09175342・NDL R000000004-I9759796・CiNii crid 1520853833939512704）（2026-11-29・第423回・CiNii OpenSearch RSS「雑司ヶ谷」掃引で検出・repo grep 0件＝repo初出）— 2008年8月5日雑司ヶ谷幹線再構築工事増水事故（GOV-025・作業員5人死亡）の経営情報誌での受容＝「マニュアル依存」を誘発要因とするリスクマネジメント分析（本文未取得・事故の特定は題名とGOV-025の一致による観察で断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・NDL雑誌記事索引・本文未取得）（ai）'
LINE_PAP166 = '- [PAP-166](papers/PAP-166.md) — 樋口晴彦「組織構造の研究(11)雑司ヶ谷下水道事故の分析」『捜査研究』59巻8号 pp.75-80（2010-08・ISSN 02868490・NDL R000000004-I10806563・CiNii crid 1521136278462352000）（2026-11-29・第423回・CiNii OpenSearch RSS「雑司ヶ谷」掃引で検出・repo grep 0件＝repo初出）— 雑司ヶ谷幹線事故の捜査研究誌（警察実務誌）での組織構造論的分析＝GOV-025公式調査報告書2008→PAP-165/166受容2009-10の事故受容史レーン（本文未取得・分析内容と旧弦巻川への言及の有無は断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・NDL雑誌記事索引・本文未取得）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第423回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第423回:' in readme:
        print('README: 第423回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第422回:')]
        assert len(hits) == 1, 'README anchor 第422回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-165]' in index and '- [PAP-166]' in index:
        print('INDEX: both entries already present; skip')
    else:
        assert '- [PAP-165]' not in index and '- [PAP-166]' not in index, 'partial insert state'
        assert '## 論文・研究報告・データ（162件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2079件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        ph = [i for i, l in enumerate(lines) if l.startswith('- [PAP-164]')]
        assert len(ph) == 1, 'INDEX anchor PAP-164 found %d' % len(ph)
        lines.insert(ph[0] + 1, LINE_PAP165)
        ph2 = [i for i, l in enumerate(lines) if l.startswith('- [PAP-165]')]
        assert len(ph2) == 1, 'INDEX anchor PAP-165 found %d' % len(ph2)
        lines.insert(ph2[0] + 1, LINE_PAP166)
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（162件）', '## 論文・研究報告・データ（164件）')
        index = index.replace('資料ファイル総数: 2079件', '資料ファイル総数: 2081件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-165 and PAP-166 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [PAP-165]' in idx, 'missing PAP-165'
    assert '- [PAP-166]' in idx, 'missing PAP-166'
    assert '## 論文・研究報告・データ（164件）' in idx
    assert '資料ファイル総数: 2081件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第423回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
