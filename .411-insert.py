#!/usr/bin/env python3
# 第411回ヘルパー（第410回テンプレートをPAP-147〜153の7行挿入へ適用）
# -*- coding: utf-8 -*-
"""第411回: READMEに実行記録bulletを挿入し、INDEXにPAP-147〜153の7行を挿入・計数更新するヘルパー。
使い方: python3 .411-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第410回:' 行の直後に .411-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [PAP-146]' 行の直後に PAP-147〜153 を挿入、
  '## 論文・研究報告・データ（144件）'→'（151件）'・
  '資料ファイル総数: 2039件'→'資料ファイル総数: 2046件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.411-bullet.txt')

LINES_PAP = [
    '- [PAP-147](papers/PAP-147.md) — 岡崎武志「昨日も今日も古本さんぽ(第19回)これが野方給水塔か! 江古田「銀のさじ」」『日本古書通信』77巻5号（通号994）pp.28-29（日本古書通信社・2012年5月・ISSN 03875938・NDL R000000004-I023622389・CiNii crid 1520854805771685632）（2026-11-29・第411回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 野方給水塔（荒玉水道の野方配水塔＝PAP-031・GOV-648の当該塔）を江古田の書物『銀のさじ』に見出す古書コラム＝一般書誌媒体で野方給水塔が言及された2012年定点の所在記録（本文未見のため言及文言・同定根拠は断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-148](papers/PAP-148.md) — 真板道夫「荒玉水道物語」『水道協会雑誌 = Journal of Japan Water Works Association』65巻7号 pp.35-54（日本水道協会・1996年7月・ISSN 03710785・NDL NAID 4003134・CiNii crid 1520009409525444480）（2026-11-29・第411回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 荒玉水道（大正14年設立の公営水道組合・千川上水・谷端川流域が給水圏）を「物語」と題して約20頁で扱う1996年の水道業界誌記事＝GOV-648（1940構造図）・PAP-149〜153（2015-18年研究群）に先行する中間総括的位置づけ（本文未見のため千川上水との関係文言の有無は断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-149](papers/PAP-149.md) — 田中和幸「「荒玉水道」の当初設計図となる『荒玉水道図』について」『日本建築学会技術報告集』22巻50号 pp.345-350（一般社団法人日本建築学会・2016年・ISSN 13419463・NDL R000000004-I027124398・CiNii crid 1390282680150907776〔同一論文の重複レコード crid 1570854178091986816〕）（2026-11-29・第411回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 荒玉水道の当初設計図『荒玉水道図』の実在と内容を扱う建築史論文＝MAP-060（千川上水路図明治17年）・GOV-648（配水塔構造図1940）に対する荒玉水道側の設計図レーン（『荒玉水道図』の作成年・所蔵先は本文未見のため断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-150](papers/PAP-150.md) — 田中和幸「9041 「荒玉水道」における野方・大谷口配水塔について(建築歴史・意匠)」『日本建築学会関東支部研究報告集』85号 pp.661-664（日本建築学会・2015年3月・CiNii crid 1573387452711864704）（2026-11-29・第411回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 荒玉水道の野方（現存・中野区平和史跡）・大谷口（2005年取り壊し→2011年模倣ポンプ棟）両配水塔の建築史研究＝PAP-031（土木史研究・2006）と対をなす建築史側の学術研究（本報告の新知見・図面の有無は本文未見） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-151](papers/PAP-151.md) — 田中和幸「9034 荒玉水道と水戸市水道の水道事業に従事した技手・木島繁について」『日本建築学会関東支部研究報告集』88号 pp.655-658（日本建築学会・2018年3月・CiNii crid 1570291228148988544）（2026-11-29・第411回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 荒玉水道と水戸市水道の双方に従事した技手・木島繁の人物研究＝PAP-031（中島洋吉）・PAP-153（西大條覚）と併置する荒玉水道の技師系譜レーン（木島繁の職務内容・時期は本文未見） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-152](papers/PAP-152.md) — 齋藤健次郎「或る水道人の生涯(その3)荒玉水道」『水道公論』51巻1号 pp.69-72（日本水道新聞社・2015年1月・ISSN 13436007・NDL R000000004-I026024113・CiNii crid 1521136280826938624）（2026-11-29・第411回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 水道業界誌『水道公論』の回顧連載「或る水道人の生涯」第3回＝荒玉水道回（対象の「水道人」の氏名・職務は本文未見のため断定しない。同連載(その1)(その2)の主題は未確認） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
    '- [PAP-153](papers/PAP-153.md) — 山田弘「東京の水道道路を歩く(その4)荒玉水道道路を歩く 西大條覚を尋ねる」『水道公論』52巻10号 pp.76-81（日本水道新聞社・2016年10月・ISSN 13436007・NDL R000000004-I027693971・CiNii crid 1523106605246877440）（2026-11-29・第411回・CiNii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 荒玉水道沿いの道路（中野・杉並の「水道道路」）の業界誌紀行＝「水道道路」通称の荒玉水道起原を扱う数少ない記事の所在記録で千川上水・谷端川流域の近代的土地利用の検討資料（歩行区間・西大條覚への言及内容は本文未見） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）',
]


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第411回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第411回:' in readme:
        print('README: 第411回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第410回:')]
        assert len(hits) == 1, 'README anchor 第410回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [PAP-147]' in index:
        print('INDEX: PAP-147 already present; skip')
    else:
        assert '## 論文・研究報告・データ（144件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2039件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-146]')]
        assert len(phits) == 1, 'INDEX anchor PAP-146 found %d' % len(phits)
        for off, ln in enumerate(LINES_PAP, start=1):
            lines.insert(phits[0] + off, ln)
        index = '\n'.join(lines)
        index = index.replace('## 論文・研究報告・データ（144件）', '## 論文・研究報告・データ（151件）')
        index = index.replace('資料ファイル総数: 2039件', '資料ファイル総数: 2046件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: PAP-147~153 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [PAP-153]' in idx
    assert '## 論文・研究報告・データ（151件）' in idx
    assert '資料ファイル総数: 2046件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
