#!/usr/bin/env python3
# 第413回ヘルパー（第412回テンプレートをPAP-161/162＋BLOG-401/402挿入へ適用）
# -*- coding: utf-8 -*-
"""第413回: READMEに実行記録bulletを挿入し、INDEXにPAP-161/162・BLOG-401/402の4行を挿入・計数更新するヘルパー。
使い方: python3 .413-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第412回:' 行の直後に .413-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [PAP-160]' 行の直後に PAP-161/162 を挿入、
  '- [BLOG-400]' 行の直後に BLOG-401/402 を挿入、
  '## 論文・研究報告・データ（158件）'→'（160件）'・
  '## ブログ・個人サイト（399件）'→'（401件）'・
  '資料ファイル総数: 2054件'→'資料ファイル総数: 2058件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.413-bullet.txt')

LINES_PAP = [
    '- [PAP-161](papers/PAP-161.md) — 蓑田倜「江戸上水の原典 『上水記』と『玉川上水起元』」『水道公論』39巻2号 pp.94-98（日本水道新聞社・2003年2月・ISSN 13436007・NAID 40005670818・NDL書誌ID 6452490・CiNii crid 1524232505227246848）（2026-11-29・第413回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— PAP-136著者による江戸上水二大原典（『上水記』石野広通寛政3年・『玉川上水起元』）の解説論文＝PAP-124/156の『上水記』レーンに業界誌側の原典論として接続・恩田政行『上水記考』2003（GOV-565）と同年の書誌的事実（原典評価の具体は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-162](papers/PAP-162.md) — 齋藤博康「江戸の水道 江戸上水の変遷と水文化」『水道公論』54巻9号 pp.82-92（日本水道新聞社・2018年9月・ISSN 13436007・NAID 40021675481・NDL書誌ID 029252871・CiNii crid 1521136279713806720）（2026-11-29・第413回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 江戸上水（神田・玉川系）の変遷と水文化の業界誌概説＝水道公論レーン（PAP-136蓑田・142/143栄森・147〜153荒玉・154/134/135保坂GIS）に2018年の概説所在を追加（千川上水・四河川の直接言及の有無は本文未見で断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
]

LINES_BLOG = [
    '- [BLOG-401](blogs/BLOG-401.md) — xaymaca「茗荷谷坂道散策ついでに足を伸ばして小日向台から水窪川暗渠が走る音羽へ！聖地巡礼でございます。」（SAY SILLY THINGS！・はてなブログ・2023年9月11日・datePublished確認）（2026-11-29・第413回・unified_search検出・curl本文全文取得＝直接確認・repo grep 0件＝repo初出）— 同著者（BLOG-121谷端川2020・BLOG-171水窪川2020）の水窪川再訪記事＝**2020年観察で「並々と注がれていた」音羽の湧水桶が2023年9月には枯れていた〔観察〕（脇の染み出しは継続・「流れの経路が変わった」は筆者推測＝仮説として記録）＝水窪川湧水レーン（BLOG-067千早公園2025・GOV-081湧水0地点）に2023年の補間datapoint**・小日向台南側〜八幡坂〜音羽の谷の地形観察・コロナ明けの解体工事による暗渠道景観変化の記録 ／ 旧番号: — ／ 直接確認（はてなブログ本文全文・第413回）（ai）',
    '- [BLOG-402](blogs/BLOG-402.md) — WANDER×WONDER「【暗渠】夕暮れの水窪川暗渠遡上さんぽ — 池袋に残る“消えた川”をたどる」ツアー頁（2026年6月28日開催済・本田創ガイド・約4.8km・3,500円・定員20名）（2026-11-29・第413回・unified_search検出・curl本文全文取得＝直接確認・repo grep「ankyonight」0件＝repo初出）— 江戸川橋→音羽今宮神社→大塚坂下通り→東池袋→美久仁小路→池袋駅東口五差路の遡行ルート＝**事業者側の水窪川流路読み〔推定〕（音羽今宮神社・大塚坂下通りの明示経由）**・「昭和初期に暗渠化」概括文言の再録（BLOG-089/120の対校群に加算）・美久仁小路＝「かつての水源付近・戦後闇市の記憶」・本田創本人の有償ツアー活動の2026年定点＝BLOG-054と同事業者の別ページ（催行案内頁のため実際の歩行細部は不明・断定しない） ／ 旧番号: — ／ 直接確認（ツアー頁本文全文・第413回）（ai）',
]


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第413回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第413回:' in readme:
        print('README: 第413回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第412回:')]
        assert len(hits) == 1, 'README anchor 第412回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-161]' in index:
        print('INDEX: PAP-161 already present; skip')
    else:
        assert '## 論文・研究報告・データ（158件）' in index, 'INDEX 論文 heading mismatch'
        assert '## ブログ・個人サイト（399件）' in index, 'INDEX ブログ heading mismatch'
        assert '資料ファイル総数: 2054件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-160]')]
        assert len(phits) == 1, 'INDEX anchor PAP-160 found %d' % len(phits)
        for off, ln in enumerate(LINES_PAP, start=1):
            lines.insert(phits[0] + off, ln)
        bhits = [i for i, l in enumerate(lines) if l.startswith('- [BLOG-400]')]
        assert len(bhits) == 1, 'INDEX anchor BLOG-400 found %d' % len(bhits)
        for off, ln in enumerate(LINES_BLOG, start=1):
            lines.insert(bhits[0] + off, ln)
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（158件）', '## 論文・研究報告・データ（160件）')
        index = index.replace('## ブログ・個人サイト（399件）', '## ブログ・個人サイト（401件）')
        index = index.replace('資料ファイル総数: 2054件', '資料ファイル総数: 2058件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-161/162 and BLOG-401/402 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [PAP-162]' in idx
    assert '- [BLOG-402]' in idx
    assert '## 論文・研究報告・データ（160件）' in idx
    assert '## ブログ・個人サイト（401件）' in idx
    assert '資料ファイル総数: 2058件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
