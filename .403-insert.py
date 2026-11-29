#!/usr/bin/env python3
# 第403回ヘルパー（第402回テンプレートをPAP 2行挿入へ適用）
# -*- coding: utf-8 -*-
"""第403回: READMEに実行記録bulletを挿入し、INDEXにPAP-145・PAP-146の2行を挿入・計数更新するヘルパー。
使い方: python3 .403-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第402回:' 行の直後に .403-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [PAP-144]' 行の直後に PAP-145・PAP-146 を挿入、
  '## 論文・研究報告・データ（142件）'→'（144件）'・
  '資料ファイル総数: 2025件'→'資料ファイル総数: 2027件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.403-bullet.txt')

LINE_PAP145 = '- [PAP-145](papers/PAP-145.md) — 澁川泰彦「再現!江戸名所図会(6)目白下大洗堰」『歴史読本』50巻6号 pp.20–23（KADOKAWA・2005年6月・NDL書誌ID 7330687・NAID 40006732369・CiNii crid 1522262180594974720）（2026-11-29・第403回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 『江戸名所図会』の目白下大洗堰場面を「再現」して解説する歴史誌記事＝江戸名所図会の大洗堰図の視覚史料系レーン（GOV-236の巡視路文言・GOV-244の石垣急破普請・GOV-646③の大洗堰実務群の前提施設）＝本文未見のため掲載図の内容は断定しない・同連載「再現!江戸名所図会」他回の四河川関連場面の有無は未確認 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINE_PAP146 = '- [PAP-146](papers/PAP-146.md) — 納富「水窪川の中流に頒布する蠻岩」『地学雑誌』33巻4号 p.227（東京地学協会・1921年4月20日発行・DOI 10.5026/jgeography.33.227・J-STAGE無料公開PDF・NDL R100000136-I1390282679211994112）（2026-11-29・第403回・NDL OpenSearch・CiNii OpenSearch RSS書誌確認＝第401回課題⑦の書誌特定部分を解消）— 「水窪川」名の1921年地学雑誌短報＝対象河川は東京・音羽の水窪川か静岡県水窪川〔みさくぼがわ〕か本文判読前にて未判別（断定しない）・J-STAGE本文PDF（1頁）はCCITTFaxDecode画像のみでテキスト層なし＝human判読系に回送・題名の「頒布」「蠻岩」は書誌表記ママでOCR起原の誤表記（分布→頒布・斑岩/礫岩→蠻岩）の可能性を判読後に判断 ／ 旧番号: — ／ 所在のみ（J-STAGE記事頁・NDL OpenSearch・CiNii書誌確認・本文PDFは画像ベースで判読回送）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第403回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第403回:' in readme:
        print('README: 第403回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第402回:')]
        assert len(hits) == 1, 'README anchor 第402回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-145]' in index:
        print('INDEX: PAP-145 already present; skip')
    else:
        assert '## 論文・研究報告・データ（142件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2025件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-144]')]
        assert len(phits) == 1, 'INDEX anchor PAP-144 found %d' % len(phits)
        lines.insert(phits[0] + 1, LINE_PAP145)
        lines.insert(phits[0] + 2, LINE_PAP146)
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（142件）', '## 論文・研究報告・データ（144件）')
        index = index.replace('資料ファイル総数: 2025件', '資料ファイル総数: 2027件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: 2 PAP lines inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [PAP-145]' in idx and '- [PAP-146]' in idx
    assert '## 論文・研究報告・データ（144件）' in idx
    assert '資料ファイル総数: 2027件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
