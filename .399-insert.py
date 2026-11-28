#!/usr/bin/env python3
# 第399回ヘルパー（第397回テンプレートをGOV/PAP両挿入へ拡張）
# -*- coding: utf-8 -*-
"""第399回: READMEに実行記録bulletを挿入し、INDEXにPAP-139〜141とGOV-645の4行を挿入・計数更新するヘルパー。
使い方: python3 .399-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第398回:' 行の直後に .399-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [PAP-138]' 行の直後に PAP-139〜PAP-141 の3行・'- [GOV-644]' 行の直後に GOV-645 の1行を挿入し、
  '## 論文・研究報告・データ（136件）'→'（139件）'・'## 行政・公的機関（642件）'→'（643件）'、
  '資料ファイル総数: 2011件'→'資料ファイル総数: 2015件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.399-bullet.txt')

LINES = {}
LINES['PAP-139'] = '- [PAP-139](papers/PAP-139.md) — 大松騏一「第五十一回定例研究会 絵解き・神田上水」『下水文化研究』第23号 pp.15-37（日本下水文化研究会運営委員会・2012-03・NDL書誌ID 023631023・CiNii crid 1520854804976978560）（2026-11-28・第399回・cir.nii OpenSearch RSS書誌確認・repo grep「絵解き・神田上水」0件＝repo初出）— 大松騏一（BOOK-066『千川上水三百年の謎を追う』・BOOK-103『関口大砲製造所』）による神田上水の絵解き（図面を見せながらの講演）の定例研究会記録23頁＝大松の千川上水・神田上水研究の講演体テキスト候補（絵解きに用いた図面群・結論は本文未見のため断定しない・並走第398回未採録分） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-140'] = '- [PAP-140](papers/PAP-140.md) — 小泉智和「ぶらり散歩(1)神田上水(1)」『水道公論』37巻4号 pp.94-96（2001-04・NDL書誌ID 5733415・crid 1520291855883280128）＋「ぶらり散歩-2-神田上水(2)」（crid 1520854804877321600）＋「ぶらり散歩(3)神田上水(3)」（crid 1522543654746961536）の3回シリーズ（2026-11-28・第399回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 水道公論（PAP-084/134/135と同誌）の2001年神田上水現地散歩連載3回＝業界誌レベルの神田上水遺構・流路の定点観察記録候補（第2・3回の巻号頁は未確認・対象区間は本文未見） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-141'] = '- [PAP-141](papers/PAP-141.md) — 坂本正行「水紀行=神田上水を訪ねて」『水』47巻10号 pp.52-55（月刊「水」発行所・2005・NDL書誌ID 7419066・CiNii crid 1521699230049851904）（2026-11-28・第399回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 月刊『水』の2005年神田上水紀行＝業界誌レベルの現地ルポ候補（対象区間・観察対象は本文未見のため断定しない・並走第398回未採録分） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['GOV-645'] = '- [GOV-645](gov/GOV-645.md) — 東京都公文書館クロス検索「分水口」60件の初クロス掃引で新規特定した白堀・王子・関口の3件（2026-11-28・第399回・repo grep 0件＝repo初出）— ①**655032（1873・図1葉）＝小石川御門外造兵司内の神田上水白堀通り分水口の場所替の回答案伺**＝白堀通りの分水口が1873年時点で造兵司敷地内に実在し官署の敷地事情で位置変更が行政案件化した一次文言・GOV-037（1875年・音羽花水橋〜造兵司邸地修繕費貸与）の組み合わせの先行記録②**830713（1875）＝紙幣権頭より王子村分水口回答伺按**＝千川用水王子分水（1865反射炉転用→BLOG-101→GOV-072王子方面用水存続）×抄紙部（BLOG-095分配堰碑83坪4合）の接続候補（比定は本文未見のため断定せず）③**481585（1877）＝関口町総代杉山三之助の関口村分水口差塞上申**＝渇水時通水制限運用系譜（1877→1878〔GOV-641⑧〕→1881〔GOV-638①〕→1883〔GOV-639①〕）の1877年側先行datapoint。千川系8レコードはGOV-588/591/639既収録の陽性確認・「悪水堀」23件初掃引陰性・**GOV-644の「換地確定図pkey 000458213全コレクション不存在」を訂正（cls=collection_13で詳細200取得可＝GOV-633記載どおり）** ／ 旧番号: — ／ 目録詳細確認（詳細頁表項目直接取得・本文・図面未見）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第399回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第399回:' in readme:
        print('README: 第399回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第398回:')]
        assert len(hits) == 1, 'README anchor 第398回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-139]' in index:
        print('INDEX: PAP-139 already present; skip')
    else:
        assert '## 論文・研究報告・データ（136件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2011件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-138]')]
        assert len(phits) == 1, 'INDEX anchor PAP-138 found %d' % len(phits)
        for k, key in enumerate(['PAP-139', 'PAP-140', 'PAP-141']):
            lines.insert(phits[0] + 1 + k, LINES[key])
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-644]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-644 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINES['GOV-645'])
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（136件）', '## 論文・研究報告・データ（139件）')
        index = index.replace('## 行政・公的機関（642件）', '## 行政・公的機関（643件）')
        index = index.replace('資料ファイル総数: 2011件', '資料ファイル総数: 2015件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-139〜141・GOV-645 inserted; counts updated')


if __name__ == '__main__':
    main()
