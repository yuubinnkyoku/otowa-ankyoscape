#!/usr/bin/env python3
# 第412回ヘルパー（第411回テンプレートをPAP-154〜160の7行＋BLOG-400の1行挿入へ適用）
# -*- coding: utf-8 -*-
"""第412回: READMEに実行記録bulletを挿入し、INDEXにPAP-154〜160・BLOG-400の8行を挿入・計数更新するヘルパー。
使い方: python3 .412-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第411回:' 行の直後に .412-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [PAP-153]' 行の直後に PAP-154〜160 を挿入、
  '- [BLOG-399]' 行の直後に BLOG-400 を挿入、
  '## 論文・研究報告・データ（151件）'→'（158件）'・
  '## ブログ・個人サイト（398件）'→'（399件）'・
  '資料ファイル総数: 2046件'→'資料ファイル総数: 2054件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.412-bullet.txt')

LINES_PAP = [
    '- [PAP-154](papers/PAP-154.md) — 保坂幸尚「玉川上水の分水物語 : GISで青山・三田両上水の樋筋を描く」『水道公論』61巻9号 pp.26-33（日本水道新聞社・2025年9月・ISSN 13436007・NDL R000000004-I034353974・CiNii crid 1520024478559552640）（2026-11-29・第412回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 保坂GISシリーズの第2回（PAP-084=61-7千川・PAP-134=61-11神田・PAP-135=62-1小石川で4編が揃った）＝青山三田両所上水（GAZ-103御府内備考【上水在絕記】引用・BOOK-157享保7年差止文言群）の樋筋GIS（樋筋の描き方・結論は本文未見） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-155](papers/PAP-155.md) — 神吉和夫「暗渠水道の起源について」『日本土木史研究発表会論文集』7巻 pp.171-178（土木学会・1987年・ISSN 0913-4107・CiNii crid 1390001204326931968）（2026-11-29・第412回・CiNii OpenSearch RSS書誌・抄録確認・repo grep 0件＝repo初出）— 中国西安1465年暗渠給水（『菽園雑記』1494）と神田上水等の構造比較・配水域三分類（開渠/開渠の暗渠化/当初から暗渠）＝PAP-124（2014）著者の確認できた最早回で1987→1988/89（PAP-156/157）→1993→2014の系譜の起点（本文未取得） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・抄録確認・本文未取得）（ai）',
    '- [PAP-156](papers/PAP-156.md) — 神吉和夫・渡部恒雄「江戸水道の基礎的研究 その1」『日本土木史研究発表会論文集』8巻 pp.274-281（土木学会・1988年・ISSN 0913-4107・CiNii crid 1390282679303910784）（2026-11-29・第412回・CiNii OpenSearch RSS書誌・抄録確認・repo grep 0件＝repo初出）— **石野遠江守広通「上水記」（寛政3年1791完成）記載の神田・玉川両上水江戸市中暗渠配管の基礎資料化**＝樋筋・石樋（万年石樋）と木樋の区別で**神田上水の石樋区間は水戸屋敷→お茶ノ水懸樋→常盤橋**・**桝142ヶ所（神田）・454ヶ所（玉川）**・流量計算を試みる＝GOV-646①のＦＧ－１３１享保3年水戸殿屋敷内掛樋幕府簿冊と『上水記』技術記録の二層が揃い・桝・水見桝の構造概念はGOV-649/652/658の元樋・樋桝実務群に接続するPAP-124の直接の前史（本文未取得） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・抄録確認・本文未取得）（ai）',
    '- [PAP-157](papers/PAP-157.md) — 神吉和夫「江戸水道の基礎的研究 その2」『日本土木史研究発表会論文集』9巻 pp.147-153（土木学会・1989年・ISSN 0913-4107・CiNii crid 1390001204327276672）（2026-11-29・第412回・CiNii OpenSearch RSS書誌・抄録確認・repo grep 0件＝repo初出）— 大名屋敷内の江戸水道給水形態の考察（彦根藩上屋敷の樋管・溜桝約40ヶ所・内玉門繋樋筋絵図の寸法記載・岡山藩江戸屋敷・長州藩上屋敷）＝水戸邸内掛樋の終焉群（GOV-646④）・屋敷内分水の後日譚（GOV-660⑥浜町徳川邸内分水竹樋願）と対照できる屋敷内配水の技術的背景資料（本文未取得） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・抄録確認・本文未取得）（ai）',
    '- [PAP-158](papers/PAP-158.md) — 鳥越多工摩「江戸における木製樋管(木樋)の構造規格と樋筋の管理主体 : 國學院大學博物館所蔵資料の検討から」『國學院大學博物館研究報告』36巻 pp.57-68（2020年2月・ISSN 24240117・NDL R000000004-I030334700・NAID 40022199014・CiNii crid 1520853833858115328）（2026-11-29・第412回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 江戸の木樋の構造規格と樋筋の管理主体（幕府・水道組合等）の類型論＝白堀・神田上水沿いの私的取水樋実務群（GOV-649/652/658/660の枝樋・竹樋・潜樋・井樋）に管理主体別の構造類型という分析枠を与える基礎論文（本文未取得） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-159](papers/PAP-159.md) — 鳥越多工摩「水道組合管理系樋筋の木製樋管(木樋) : 東京都港区No.199遺跡における構造規格の変化とその背景」『國學院大學博物館研究報告』40巻 pp.67-86（2024年2月・ISSN 24240117・NDL R000000004-I033389053・CiNii crid 1520299616454118400）（2026-11-29・第412回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 「水道組合管理系樋筋」の発掘実例（構造規格の変化とその背景）＝小日向水道端町・小石川水道町等の私的取水樋群（GOV-649/652）と直接接する管理主体カテゴリの考古学的事例（結論は本文未見） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-160](papers/PAP-160.md) — 鳥越多工摩「仕様注文から見た19世紀木樋の特徴とそのはじまり : 幕府管理系樋筋の寄木式を中心に」『江戸遺跡研究』12号 pp.21-40（江戸遺跡研究会・2025年・ISSN 21894086・NDL R000000004-I034172384・CiNii crid 1520304792188874240）（2026-11-29・第412回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 19世紀の木樋仕様注文・幕府管理系樋筋の寄木式＝幕末千川用水拡張工事（PAP-096/122）・樋替/樋伏替実務群（GOV-646②田村半兵衛掛替届1872・GOV-658龍閑橋潜樋）に仕様面から接続する考古学・文献折衷研究で鳥越3部作（PAP-158/159）の最新回（寄木式の開始年代の結論は本文未見） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
]

LINE_BLOG = '- [BLOG-400](blogs/BLOG-400.md) — 「弦巻川暗渠を遡る。江戸川橋〜池袋。 令和6年3月3日(日)」（お出かけ＆ライブのブログ o-emperor・ameblo・2024年3月3日）（2026-11-29・第412回・unified_search検出・curl本文全文取得＝直接確認・repo grep 0件＝repo初出）— 弦巻川全流路（江戸川橋→池袋丸池跡）の2024年実走観察＝**合流点がかつての合流点より下流側（江戸川橋下流側）に移っている〔観察〕**（BLOG-076江戸川橋合流点観察・GOV-657関口一丁目再構築と対照）・BOOK-001引用の「昭和7年位」暗渠化の二次記録（BLOG-034「昭和4年」・BLOG-089/120「昭和8年頃」の対校群に加算）・首都高速下の崖下空き地＝下水道局管理の暗渠道観察・**清立院道向かいの石橋供養塔〔観察〕**（ORG-054の清立院崖＝弦巻川微地形記述と同じ寺の碑の位置対照候補）・大鳥神社境内「弦巻川暗渠化記念碑」観察（GOV-056の1931年下水道施設記念碑との同定は断定せず）・雑司が谷かるたの弦巻川・丸池絵（山手線西側壁）・**丸池跡＝ホテルメトロポリタン北側道向かいの小公園〔観察〕**（BLOG-063の元池袋史跡公園＝別地点論と対照すべき位置観察）・碑面の正式名称・銘は写真判読未了（human判読系） ／ 旧番号: — ／ 直接確認（ameblo本文全文・第412回）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第412回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第412回:' in readme:
        print('README: 第412回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第411回:')]
        assert len(hits) == 1, 'README anchor 第411回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-154]' in index:
        print('INDEX: PAP-154 already present; skip')
    else:
        assert '## 論文・研究報告・データ（151件）' in index, 'INDEX 論文 heading mismatch'
        assert '## ブログ・個人サイト（398件）' in index, 'INDEX ブログ heading mismatch'
        assert '資料ファイル総数: 2046件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-153]')]
        assert len(phits) == 1, 'INDEX anchor PAP-153 found %d' % len(phits)
        for off, ln in enumerate(LINES_PAP, start=1):
            lines.insert(phits[0] + off, ln)
        bhits = [i for i, l in enumerate(lines) if l.startswith('- [BLOG-399]')]
        assert len(bhits) == 1, 'INDEX anchor BLOG-399 found %d' % len(bhits)
        lines.insert(bhits[0] + 1, LINE_BLOG)
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（151件）', '## 論文・研究報告・データ（158件）')
        index = index.replace('## ブログ・個人サイト（398件）', '## ブログ・個人サイト（399件）')
        index = index.replace('資料ファイル総数: 2046件', '資料ファイル総数: 2054件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-154~160 and BLOG-400 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [PAP-160]' in idx
    assert '- [BLOG-400]' in idx
    assert '## 論文・研究報告・データ（158件）' in idx
    assert '## ブログ・個人サイト（399件）' in idx
    assert '資料ファイル総数: 2054件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
