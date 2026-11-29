#!/usr/bin/env python3
# 第415回ヘルパー（第414回テンプレートをBLOG-403/404挿入へ適用）
# -*- coding: utf-8 -*-
"""第415回: READMEに実行記録bulletを挿入し、INDEXにBLOG-403/404の2行を挿入・計数更新するヘルパー。
使い方: python3 .415-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第414回:' 行の直後に .415-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [BLOG-402]' 行の直後に BLOG-403/404 を挿入、
  '## ブログ・個人サイト（401件）'→'（403件）'・
  '資料ファイル総数: 2060件'→'資料ファイル総数: 2062件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.415-bullet.txt')

LINES_BLOG = [
    '- [BLOG-403](blogs/BLOG-403.md) — xaymaca「東京暗歩：美久仁の地下から湧き出る水窪川を追って神田川へ【護国寺〜江戸川橋編】」（SAY SILLY THINGS！・はてなブログ・2020年11月23日・datePublished=2020-11-23T18:00:00+09:00直確認）（2026-11-29・第415回・BLOG-171末尾の関連記事リンクから発見・curl本文全文取得＝直接確認・repo grep 0件＝repo初出）— BLOG-171（2020-11-22）の翌日公開の後編＝第414回ノート課題の所在未解決を解消: 音羽一丁目の暗渠小径の2020年現況（ストリートペイント地獄門・ケーブルラック）・**鳩山会館隣接空き地の穴＝建物撤去で顕在化した水窪川痕跡の「暗渠マニアの中では喧々諤々」の議論・2020-11時点で真新しいブロック塞ぎ〔観察・伝聞〕**・途中の染み出し水「染み出すというレベルではない」〔観察〕・**水窪川と神田川の合流地点の真上=キングレコードビル〔観察〕＝合流点の市街地レベル具体化**・富士山広場の言及（BLOG-109/110の2020年側存在確認） ／ 旧番号: — ／ 直接確認（はてなブログ本文全文・datePublished直確認・第415回）（ai）',
    '- [BLOG-404](blogs/BLOG-404.md) — xaymaca「東京暗歩；池袋地名ゆかりの池から湧き出る弦巻川を追って神田川へ【護国寺西〜江戸川橋編】」（SAY SILLY THINGS！・はてなブログ・2020年11月28日・datePublished=2020-11-28T18:00:00+09:00直確認）（2026-11-29・第415回・BLOG-403記事末尾の関連記事リンクから発見・curl本文全文取得＝直接確認・repo grep 0件＝repo初出）— BLOG-147（2020-11-27・URL末尾01-2）の翌日公開の後編（URL末尾01・命名は逆序だが本文で「弦巻川編の後編」と明記）: 首都高5号池袋線下の流路追跡（不忍通り〜講談社新旧社屋〜大塚警察署）・再開発による暗渠ルート消失の2020年観察・**八百招地蔵・鳥尾坂＝BLOG-161（らんまる2015）の独立裏付け**・**護岸跡状空間の実景観察（ブロック湿潤・地面染み出し・苔・排水溝）〔観察〕**・**首都高下の無銘の「川の流れを模した広場」＝弦巻川モニュメント推定〔筆者推定＝仮説〕**・江戸川橋西側の排水溝から神田川合流〔伝聞〕・**暗渠化前の弦巻川は江戸川橋手前で水窪川と合流してから神田川へ〔伝聞〕＝弦巻川→水窪川合流説（BLOG-161・BLOG-001/002等）の2020年の独立二次記録** ／ 旧番号: — ／ 直接確認（はてなブログ本文全文・datePublished直確認・第415回）（ai）',
]

def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第415回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第415回:' in readme:
        print('README: 第414回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第414回:')]
        assert len(hits) == 1, 'README anchor 第414回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [BLOG-403]' in index:
        print('INDEX: GOV-661 already present; skip')
    else:
        assert '## ブログ・個人サイト（401件）' in index, 'INDEX ブログ heading mismatch'
        assert '資料ファイル総数: 2060件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [BLOG-402]')]
        assert len(ghits) == 1, 'INDEX anchor BLOG-402 found %d' % len(ghits)
        for off, ln in enumerate(LINES_BLOG, start=1):
            lines.insert(ghits[0] + off, ln)
        index = '\n'.join(lines)
        index = index.replace('## ブログ・個人サイト（401件）', '## ブログ・個人サイト（403件）')
        index = index.replace('資料ファイル総数: 2060件', '資料ファイル総数: 2062件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: BLOG-403/404 inserted; counts updated')

    # --- 検証 ---
    with io.open(INDEX, encoding='utf-8') as f:
        idx = f.read()
    assert '- [BLOG-404]' in idx
    assert '## ブログ・個人サイト（403件）' in idx
    assert '資料ファイル総数: 2062件' in idx
    print('verify: OK')


if __name__ == '__main__':
    main()
