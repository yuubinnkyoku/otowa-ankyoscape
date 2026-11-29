#!/usr/bin/env python3
# 第416回ヘルパー（第415回テンプレートをGOV-663/PAP-163挿入へ適用）
# -*- coding: utf-8 -*-
"""第416回: READMEに実行記録bulletを挿入し、INDEXにGOV-663/PAP-163の2行を挿入・計数更新するヘルパー。
使い方: python3 .416-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第415回:' 行の直後に .416-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-662]' 行の直後に GOV-663 を挿入、
  '- [PAP-162]' 行の直後に PAP-163 を挿入、
  '## 行政・公的機関（660件）'→'（661件）'・'## 論文・研究報告・データ（160件）'→'（161件）'・
  '資料ファイル総数: 2062件'→'資料ファイル総数: 2064件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.416-bullet.txt')

LINE_GOV = '- [GOV-663](gov/GOV-663.md) — 東京都公文書館情報検索システム掃引「水税」詳細頁6件＋「賦金」1,910件・「水車」2,798件全走査（2026-11-29取得）— 両上水水番人13名の氏名・勤務地名簿1873（附図面2枚・白堀番3名・GOV-661のNOT_FOUND解消）・水車水料金徴収額令達1882・土木課現員の水賦金支出1885・水道改良事務所取扱水車営業人名簿（明元年〜21年・角筈・高田・関口水道町）・水車要録1894・玉川上水野方分水流末水車（ＦＧ－133・文政5）〔repo初出〕 ／ 旧番号: — ／ 目録詳細確認（ai）'
LINE_PAP = '- [PAP-163](papers/PAP-163.md) — 窪田陽一「土木の風景 大谷口配水塔--ランドマークとしての近代土木」『国づくりと研修』107号 pp.38-（CiNii crid 1521699230408595456）（2026-11-29・第416回・CiNii書誌メタデータ確認・repo grep 0件＝repo初出）— PAP-031第一著者による同主題（大谷口配水塔）の一般誌記事＝学術（PAP-031）・一般（本件）の二本立て確認（dc:date未取得・本文未取得・四河川言及の有無は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（CiNii書誌メタデータ・本文未取得）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第416回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第416回:' in readme:
        print('README: 第416回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第415回:')]
        assert len(hits) == 1, 'README anchor 第415回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-663]' in index:
        print('INDEX: GOV-663 already present; skip')
    else:
        assert '## 行政・公的機関（660件）' in index, 'INDEX 行政 heading mismatch'
        assert '## 論文・研究報告・データ（160件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2062件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-162]')]
        assert len(phits) == 1, 'INDEX anchor PAP-162 found %d' % len(phits)
        lines.insert(phits[0] + 1, LINE_PAP)
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-662]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-662 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINE_GOV)
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（660件）', '## 行政・公的機関（661件）')
        index = index.replace('## 論文・研究報告・データ（160件）', '## 論文・研究報告・データ（161件）')
        index = index.replace('資料ファイル総数: 2062件', '資料ファイル総数: 2064件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-663/PAP-163 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-663]' in idx
    assert '- [PAP-163]' in idx
    assert '## 行政・公的機関（661件）' in idx
    assert '## 論文・研究報告・データ（161件）' in idx
    assert '資料ファイル総数: 2064件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
