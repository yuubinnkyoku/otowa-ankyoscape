#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 第432回ヘルパー（第431回移行後の新運用: README不変・INDEX挿入・更新履歴にbullet追記）
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NL = chr(10)
BULLET_FILE = os.path.join(HERE, '.432-bullet.txt')
INDEX = os.path.join('docs', 'sources', 'INDEX.md')
REKI = os.path.join('docs', '更新履歴', '2026-11', '2026-11-30.md')

IDX_BOOK345 = '- [BOOK-345](books/BOOK-345.md) — 鈴木芳行 編著『近代東京の水車 「水車台帳」の集成』（岩田書院・平成6年〔1994〕9月・538p・ro-da東京都水道歴史館デジタルアーカイブB248・開架書架B・貸出不可）（2026-11-30・第432回・ro-da「水車」掃引28件で検出・repo grep 0件＝repo初出）— 「水車台帳」の集成＝水道改良事務所取扱水車営業人名簿（GOV-663）・水車ニ関スル書類8簿冊群（GOV-670）と同種の行政側台帳系史料を扱う研究書で、近代東京の水車の網羅目録候補（千川上水沿い水車の含有は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（ro-da図書目録書誌確認・本文未取得）（ai）'
IDX_BOOK346 = '- [BOOK-346](books/BOOK-346.md) — 小坂克信『玉川上水の水利用と水車 1 砂川用水を中心に』（とうきゅう環境浄化文化財団・平成12年〔2000〕3月・420p・ro-da B056・開架書架B・貸出不可）（2026-11-30・第432回・ro-da「水車」掃引28件で検出・repo grep 0件＝repo初出）— PAP-169（野火止用水と東村山の水車）・PAP-022（千川上水の教材化研究）と同一著者の主要単著（シリーズ1）＝砂川用水（玉川上水分水）の水利用と水車で、千川上水と同じ台地上開削用水＋沿川水車の構造の兄弟用水比較レーンの中核資料候補（続巻の有無・千川上水言及の有無は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（ro-da図書目録書誌確認・本文未取得）（ai）'
IDX_BOOK347 = '- [BOOK-347](books/BOOK-347.md) — 小坂克信『地域の食生活を支えた水車の技術 野川を中心に』（とうきゅう環境浄化財団・平成21年〔2009〕8月・144p・ro-da B250・開架書架B・貸出不可・CiNii NCID BB30102044）（2026-11-30・第432回・ro-da「水車」掃引28件で検出・repo grep 0件＝repo初出）— 同一著者による野川流域（自然河川）の水車技術＝千川上水・谷端川流域の用水沿い水車との立地・技術の対比材料（ro-daの2009年とCiNii表示の出版年表記差は目録記録として並記・断定しない） ／ 旧番号: — ／ 所在のみ（ro-da図書目録・CiNii図書レコード書誌確認・本文未取得）（ai）'
IDX_BOOK348 = '- [BOOK-348](books/BOOK-348.md) — 伊藤好一『武蔵野と水車屋 江戸近郊製粉事情』（クオリ・昭和59年〔1984〕5月・284p・ro-da B095・開架書架B・貸出可）（2026-11-30・第432回・ro-da「水車」掃引28件で検出・repo grep「武蔵野と水車屋」BLOG-319言及のみ＝source file化は今回が初）— BOOK-091『江戸上水道の歴史』と同一著者による江戸近郊＝武蔵野の製粉水車の実態研究＝千川上水・谷端川流域の水車が属する江戸近郊製粉事情の広域文脈を与える基礎文献候補（千川系水車の含有は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（ro-da図書目録書誌確認・本文未取得）（ai）'
IDX_PAP169_NEW = '- [PAP-169](papers/PAP-169.md) — 小坂克信「野火止用水と東村山の水車」『東村山市史研究』第27号 pp.1-29（2018年）＝野火止用水沿いの東村山水車の論文〔repo初出〕 ／ 旧番号: — ／ 所在のみ（CiNii・NDL書誌＋ro-da東京都水道歴史館デジタルアーカイブB300-27で同誌の所蔵・目次の論文名確認・2026-11-30・本文未取得）（ai）'

IDX_BOOK344_PREFIX = '- [BOOK-344]'
IDX_PAP169_PREFIX = '- [PAP-169]'
IDX_HEADING_OLD = '## 書籍・雑誌・メディア（343件）'
IDX_HEADING_NEW = '## 書籍・雑誌・メディア（347件）'
IDX_TOTAL_OLD = '資料ファイル総数: 2093件'
IDX_TOTAL_NEW = '資料ファイル総数: 2097件'

def main():
    with io.open(BULLET_FILE, encoding='utf-8') as f:
        bullet = f.read().strip()
    assert bullet.startswith('- **第432回:'), 'bullet format check failed'
    assert NL not in bullet, 'bullet must be single line'

    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [BOOK-345]' in index:
        print('INDEX: BOOK-345 already present; skip')
    else:
        lines = index.split(NL)
        hits = [i for i, l in enumerate(lines) if l.startswith(IDX_PAP169_PREFIX)]
        assert len(hits) == 1, 'PAP-169 anchor found %d' % len(hits)
        lines[hits[0]] = IDX_PAP169_NEW
        hits = [i for i, l in enumerate(lines) if l.startswith(IDX_BOOK344_PREFIX)]
        assert len(hits) == 1, 'BOOK-344 anchor found %d' % len(hits)
        for off, row in enumerate((IDX_BOOK345, IDX_BOOK346, IDX_BOOK347, IDX_BOOK348)):
            lines.insert(hits[0] + 1 + off, row)
        index = NL.join(lines)
        assert IDX_HEADING_OLD in index, 'book heading not found'
        index = index.replace(IDX_HEADING_OLD, IDX_HEADING_NEW)
        assert IDX_TOTAL_OLD in index, 'total line not found'
        index = index.replace(IDX_TOTAL_OLD, IDX_TOTAL_NEW)
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: BOOK-345-348 inserted, PAP-169 replaced, counts updated')

    with io.open(REKI, encoding='utf-8') as f:
        reki = f.read()
    if '- **第432回:' in reki:
        print('REKI: bullet already present; skip')
    else:
        if not reki.endswith(NL):
            reki = reki + NL
        reki = reki + NL + bullet + NL
        with io.open(REKI, 'w', encoding='utf-8', newline='') as f:
            f.write(reki)
        print('REKI: bullet appended')

main()
