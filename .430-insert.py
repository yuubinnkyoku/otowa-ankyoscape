#!/usr/bin/env python3
# 第430回ヘルパー（第429回版を踏襲: README第429回アンカー直後にbullet挿入・INDEX PAP-169/170行置換＋PAP-173行直後にPAP-174/175挿入＋計数更新）
# -*- coding: utf-8 -*-
"""第430回: READMEに実行記録bulletを挿入し、INDEXにPAP-174/175新規行を追加・PAP-169/170行を著者名格上げ版に置換・計数を171→173件・2091→2093件に更新するヘルパー。
使い方: python3 .430-insert.py [base_dir]  （既定 base_dir='.'）
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.430-bullet.txt')

IDX_PAP_169_NEW = '- [PAP-169](papers/PAP-169.md) — 小坂克信「野火止用水と東村山の水車」『東村山市史研究』第27号 pp.1-29（2018年）＝野火止用水沿いの東村山水車の論文〔repo初出〕 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ＋NDL OpenSearch著者名確認（小坂克信）・2026-11-30・本文未取得）（ai）'
IDX_PAP_170_NEW = '- [PAP-170](papers/PAP-170.md) — 鈴木浩三「等高線と赤色立体地図でみる玉川上水と野火止用水」『地理』66巻5号 pp.66-75（2021年5月・古今書院）＝地形読図手法による玉川上水・野火止用水の記事〔repo初出〕 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ＋NDL OpenSearch著者名確認（鈴木浩三）・2026-11-30・本文未取得）（ai）'
IDX_PAP_174_NEW = '- [PAP-174](papers/PAP-174.md) — 井上孝夫「放射35号線問題・その後」『環境社会学研究』第21号 pp.36-45（2014-03）＝放射第35号線街路（田柄川流域・練馬区北町）の計画問題を扱う井上孝夫の記事〔repo初出〕 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
IDX_PAP_175_NEW = '- [PAP-175](papers/PAP-175.md) — 『建築文化』496号（1988-02）濯川蘇生計画特集「武蔵野学園濯川蘇生計画〔設計・内田祥哉+集工舎〕」pp.69-82＋「蘇生技術のディテールと植生の開発」pp.76-79＝濯川（千川上水中新井分水路）蘇生事業の設計者側技術誌報文の書誌確定〔repo初出の書誌レベル〕 ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'

IDX_PAP_169_OLD_STATUS = '所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
IDX_PAP_174_PREFIX = '- [PAP-174]'
IDX_PAP_175_PREFIX = '- [PAP-175]'

IDX_HEADING_OLD = '## 論文・研究報告・データ（171件）'
IDX_HEADING_NEW = '## 論文・研究報告・データ（173件）'
IDX_TOTAL_OLD = '資料ファイル総数: 2091件 / 旧番号対応: 70件'
IDX_TOTAL_NEW = '資料ファイル総数: 2093件 / 旧番号対応: 70件'

def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第430回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第430回:' in readme:
        print('README: 第430回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第429回:')]
        assert len(hits) == 1, 'README anchor 第429回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX（PAP-169/170行置換＋PAP-174/175挿入＋計数更新） ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    changed = False
    if IDX_PAP_174_PREFIX in index:
        print('INDEX: PAP-174 already present; skip')
    else:
        lines = index.split('\n')
        # ① PAP-169/170行を格上げ版に置換
        for prefix, new in (('- [PAP-169]', IDX_PAP_169_NEW), ('- [PAP-170]', IDX_PAP_170_NEW)):
            hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
            assert len(hits) == 1, 'INDEX anchor %s found %d' % (prefix, len(hits))
            assert lines[hits[0]] != new, 'INDEX %s already upgraded unexpectedly' % prefix
            lines[hits[0]] = new
        # ② PAP-173行の直後にPAP-174/175を挿入
        hits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-173]')]
        assert len(hits) == 1, 'INDEX anchor PAP-173 found %d' % len(hits)
        lines[hits[0] + 1:hits[0] + 1] = [IDX_PAP_174_NEW, IDX_PAP_175_NEW]
        # ③ 計数更新
        index = '\n'.join(lines)
        assert index.count(IDX_HEADING_OLD) == 1, 'INDEX 論文 heading mismatch'
        index = index.replace(IDX_HEADING_OLD, IDX_HEADING_NEW)
        assert index.count(IDX_TOTAL_OLD) == 1, 'INDEX 総数 mismatch'
        index = index.replace(IDX_TOTAL_OLD, IDX_TOTAL_NEW)
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        changed = True
        print('INDEX: PAP-169/170 replaced, PAP-174/175 inserted, counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert IDX_PAP_169_NEW in idx and idx.count('- [PAP-169]') == 1
    assert IDX_PAP_170_NEW in idx and idx.count('- [PAP-170]') == 1
    assert idx.count('- [PAP-173]') == 1
    assert idx.count('- [PAP-174]') == 1 and idx.count('- [PAP-175]') == 1
    assert IDX_HEADING_NEW in idx and IDX_HEADING_OLD not in idx
    assert IDX_TOTAL_NEW in idx and IDX_TOTAL_OLD not in idx
    # PAP-173行はremote（既存INDEX）の文言のまま手を加えていないこと
    assert '第7号（1988-03・板橋区教育委員会・nabunken' in idx
    with io.open(README, encoding='utf-8') as f:
        rd = f.read()
    assert '- **第430回:' in rd
    assert '- **第429回:' in rd
    print('verify: OK')

if __name__ == '__main__':
    main()
