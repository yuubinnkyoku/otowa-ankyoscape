#!/usr/bin/env python3
# 第420回ヘルパー（第419回テンプレートをGOV-667/668・MAP-245・GAZ-198の4行挿入へ適用）
# -*- coding: utf-8 -*-
"""第420回: READMEに実行記録bulletを挿入し、INDEXにGOV-667/668・MAP-245・GAZ-198の4行を挿入・計数更新するヘルパー。
使い方: python3 .420-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.420-bullet.txt')

LINE_GOV667 = '- [GOV-667](gov/GOV-667.md) — 東京都公文書館情報検索システム掃引「雑司ヶ谷」702件全走査（2026-11-29取得）— 鶴巻川沿線公図写・新旧水路敷実測丈量図・下水道設計図1932（字威光546〜鶴巻414＝弦巻川の新設下水と旧溝渠の新旧実測図・repo初出の川名つき実務図面群・国有地籍永代借地冊61）・川口品川間鉄道（山手線）敷地買上達1884（滝野川→池袋→雑司ヶ谷→高田の谷筋横断）・橋々銘書 戸塚村より雑司ヶ谷村之分末1871（GOV-606同簿冊の81橋分・dasasp03画像公開）・雑司ヶ谷経由1部幹線下水道実測図1932-41（大塚坂下→雑司ヶ谷→護国寺前→小石川富坂下）・字池谷戸浅井原土地交換図面1916・池袋・高田村第二耕地整理1923（道路・溝渠編入）・見行島耕地整理1928・1等大路3類12号路線補償1928-43 ／ 旧番号: — ／ 目録文言確認（ai）'
LINE_GOV668 = '- [GOV-668](gov/GOV-668.md) — 東京都公文書館情報検索システム掃引「蟹ヶ窪」8件のうち地籍系5件（2026-11-29取得）— 池袋字蟹ヶ窪の番地つき用例1913（山手線池袋停車場拡張・字原/蟹ヶ窪634-12）・1915（官有地無代下付・字上1158/蟹ヶ窪815等）・1931（雑種財産引受・蟹ヶ窪652-5等）・1932（蟹ヶ窪634-14）・1943（道路敷地買収・字下谷22-2/蟹ヶ窪672＝GOV-605の672番地と同番地）＝GOV-605/370の字蟹窪地番系列の通時的拡張・字上（BLOG-051）の実務側用例 ／ 旧番号: — ／ 目録文言確認（ai）'
LINE_MAP245 = '- [MAP-245](maps/MAP-245.md) — 『府内沿革図書絵図 嘉永七寅年十月調』（1854・東京都公文書館ZH-777〔利・桜木町音羽町〜下高田村一円〕/ZH-778〔貞上・雑司ヶ谷・高田・長崎・池袋・金井窪等一円〕/ZH-818〔東京市写図〕）（2026-11-29・第420回・「雑司ヶ谷」掃引で検出・repo grep 0件＝repo初出の村絵図蔵本所在）— ZH-778は弦巻川・水窪川・谷端川上流の村域を一枚に含む読図候補（図面未閲覧・水路描写の有無は断定しない）＋併記: 東京実測図明治18年2レコード・改正雑司ヶ谷音羽辺図（嘉永4年改・ZG-064）・寛政年中江戸切絵図 高田目白台関口雑司ヶ谷迄之図（ZH-368）の所在 ／ 旧番号: — ／ 所在のみ（詳細頁目録確認・図面未閲覧）（ai）'
LINE_GAZ198 = '- [GAZ-198](gazetteers/GAZ-198.md) — 『江戸名所調覧』十三・十四（東京都公文書館・請求番号DC-136・資料ID 000106531・小日向・関口・目白・高田・雑司ヶ谷・駒込・千駄木・染井・西ヶ原・田畑・平塚を一冊に束ねた地誌）（2026-11-29・第420回・「雑司ヶ谷」掃引で検出・repo grep 0件＝repo初出書誌・作成年記載なし・地誌解題総集編p110）— 水窪川・弦巻川流域（関口・目白・高田・雑司ヶ谷）と谷端川下流側（小日向・駒込・染井）の両区域を含む冊子構成（本文未見・内容は断定しない） ／ 旧番号: — ／ 所在のみ（詳細頁目録確認）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第420回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第420回:' in readme:
        print('README: 第420回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第419回:')]
        assert len(hits) == 1, 'README anchor 第419回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-667]' in index:
        print('INDEX: GOV-667 already present; skip')
    else:
        assert '## 行政・公的機関（664件）' in index, 'INDEX 行政 heading mismatch'
        assert '## 地図・絵図（244件）' in index, 'INDEX 地図 heading mismatch'
        assert '## 地誌・行政史料（197件）' in index, 'INDEX 地誌 heading mismatch'
        assert '資料ファイル総数: 2072件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        # GOV-667/668 after GOV-666
        gh = [i for i, l in enumerate(lines) if l.startswith('- [GOV-666]')]
        assert len(gh) == 1, 'INDEX anchor GOV-666 found %d' % len(gh)
        lines.insert(gh[0] + 1, LINE_GOV667)
        lines.insert(gh[0] + 2, LINE_GOV668)
        # MAP-245 after MAP-244
        mh = [i for i, l in enumerate(lines) if l.startswith('- [MAP-244]')]
        assert len(mh) == 1, 'INDEX anchor MAP-244 found %d' % len(mh)
        lines.insert(mh[0] + 1, LINE_MAP245)
        # GAZ-198 after GAZ-197
        zh = [i for i, l in enumerate(lines) if l.startswith('- [GAZ-197]')]
        assert len(zh) == 1, 'INDEX anchor GAZ-197 found %d' % len(zh)
        lines.insert(zh[0] + 1, LINE_GAZ198)
        index = '\n'.join(lines)
        # counts
        index = index.replace('## 行政・公的機関（664件）', '## 行政・公的機関（666件）')
        index = index.replace('## 地図・絵図（244件）', '## 地図・絵図（245件）')
        index = index.replace('## 地誌・行政史料（197件）', '## 地誌・行政史料（198件）')
        index = index.replace('資料ファイル総数: 2072件', '資料ファイル総数: 2076件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-667/668・MAP-245・GAZ-198 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [GOV-667]' in idx, 'missing GOV-667'
    assert '- [GOV-668]' in idx, 'missing GOV-668'
    assert '- [MAP-245]' in idx, 'missing MAP-245'
    assert '- [GAZ-198]' in idx, 'missing GAZ-198'
    assert '## 行政・公的機関（666件）' in idx
    assert '## 地図・絵図（245件）' in idx
    assert '## 地誌・行政史料（198件）' in idx
    assert '資料ファイル総数: 2076件' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第420回:' in rd
    print('verify: OK')


if __name__ == '__main__':
    main()
