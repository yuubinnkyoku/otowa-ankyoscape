#!/usr/bin/env python3
# 第401回ヘルパー（第400回テンプレートをGOV/BLOG/PAP複数挿入へ拡張）
# -*- coding: utf-8 -*-
"""第401回: READMEに実行記録bulletを挿入し、INDEXにGOV-647・BLOG-397〜399・PAP-142〜144の7行を挿入・計数更新するヘルパー。
使い方: python3 .401-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第400回:' 行の直後に .401-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-646]' 行の直後に GOV-647、
  '- [BLOG-396]' 行の直後に BLOG-397〜399、
  '- [PAP-141]' 行の直後に PAP-142〜144 を挿入し、
  '## 論文・研究報告・データ（139件）'→'（142件）'・
  '## 行政・公的機関（644件）'→'（645件）'・
  '## ブログ・個人サイト（395件）'→'（398件）'・
  '資料ファイル総数: 2016件'→'資料ファイル総数: 2023件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.401-bullet.txt')

LINES = {}
LINES['GOV-647'] = '- [GOV-647](gov/GOV-647.md) — 豊島区「としま案内人雑司ヶ谷イベント 消えた川『弦巻川』を歩こう！」（豊島区公式・ページID55996・2026年5月15日更新・令和8年6月6日開催）（2026-11-29・第401回・repo grep 0件＝repo初出）— **「昭和のはじめまで雑司が谷に流れていた『弦巻川』の痕跡をたどる」の公式文言**＝弦巻川消滅時期の概括的時代表記としてBLOG-034（昭和4年暗渠化）・BOOK-079系（昭和7年説）の年次ずれ問題と対照可能（特定年の断定資料ではない）・ツアー経路=都電荒川線鬼子母神前集合→護国寺仁王門解散・定員20名・としま案内人の弦巻川テーマツアーが令和8年にも実施された事実（イベント告知頁で典拠・配布資料は本文になし） ／ 旧番号: — ／ 直接確認（豊島区公式ページ本文全文・2026-11-29）（ai）'
LINES['BLOG-397'] = '- [BLOG-397](blogs/BLOG-397.md) — 地図子「谷端川・小石川を歩く －2 JR板橋駅から神田川合流地点まで－」（ふと思い立って、プチ冒険・2021年2月14日）（2026-11-29・第401回・chizuchizuko直アクセス復旧により本文全文取得＝直接確認・repo grep 0件＝repo初出）— 谷端川下流（小石川）区間の全流路観察＝**空蝉橋下（北大塚3丁目交差点名・橋名残存）・滝不動・猫又橋親柱（度々増水〔伝聞〕）・猫又坂・氷川坂・簸川神社・戸崎町・蒟蒻閻魔・後楽園ウォータープール（旧小石川の流れ〔伝聞〕）→市兵衛河岸合流**＝1934年頃暗渠化ゾーン（BLOG-132読図）の橋・施設レベルの中間点観察で流路復元の対照材料・前編BLOG-132（水源〜板橋駅）の未収録後編・datePublished=2021-02-14直確認 ／ 旧番号: — ／ 直接確認（本文全文・第401回）（ai）'
LINES['BLOG-398'] = '- [BLOG-398](blogs/BLOG-398.md) — おぎひま「小石川の上流、、谷端川。。。今は全て暗渠（あんきょ）です」（放浪者の平日・2025年1月25日）（2026-11-29・第401回・Wayback 20250915スナップショット本文全文取得＝直接確認・第15回ノート記録の当該記事の実体を特定）— ①**西前橋の欄干痕跡の実見〔観察〕**（写真付き・字名由来のBLOG-084/148と対照）②**池袋本町庚申子育地蔵尊（本町子育て地蔵）＝「江戸時代から存在し『池袋村絵図』にも登載・戦災から地元有志が復元」〔伝聞〕＝repo grep 0件＝repo初出**（池袋村絵図系BLOG-073/075の読図対照ポイント）③胸突地蔵尊（身代地蔵）の由緒伝承の本文側確認④東上本線第9号踏切・谷端川緑道の2025年現況 ／ 旧番号: — ／ 直接確認（Wayback本文全文・第401回）（ai）'
LINES['BLOG-399'] = '- [BLOG-399](blogs/BLOG-399.md) — Natrium.jp「妙正寺川・井草川の水路敷群（今川の支流）」（igusa/imagawa）（2026-11-29・第401回・canal_lot差分走査で検出・curl本文全文取得＝直接確認・repo grep 0件＝repo初出）— **今川支流の上流端（青梅街道）で「ここから六ヶ村分水を分けていたのだろう」の読図〔推定〕＝千川上水六ヶ村分水（井草分水）が妙正寺川水系の今川にも接続していた可能性の民間読図**・BLOG-392（井草川上流＝六ヶ村分水文言）に続く第2頁・金太郎の車止め連続区間・昭和22年空中写真で水路敷残存の読図〔推定段階・分水口の同定は未解決〕 ／ 旧番号: — ／ 直接確認（curl本文全文・第401回）（ai）'
LINES['PAP-142'] = '- [PAP-142](papers/PAP-142.md) — 栄森康治郎「日本水紀行-26-小石川上水から発展,江戸の神田上水」『水道公論』（日本水道新聞社・1997年5月・CiNii crid 1523951030676328832）（2026-11-29・第401回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 水道業界誌紀行連載の第26回で小石川上水→神田上水の展開を論じる＝小石川上水呼称問題（BOOK-059・GAZ-188・PAP-135）に先行する1997年の業界誌レベルの論（本文未見・「発展」の内容は断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-143'] = '- [PAP-143](papers/PAP-143.md) — 栄森康治郎「日本水紀行-29-玉川上水の新水路と千川上水」『水道公論』（日本水道新聞社・1997年8月・CiNii crid 1522543655452609152）（2026-11-29・第401回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 玉川上水の新水路と千川上水を並記した業界誌記事＝千川上水の水源系譜（境橋分水・清流復活後導水等）に1990年代の水道実務側概説の書誌を追加（「新水路」の指示内容は本文未見・断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'
LINES['PAP-144'] = '- [PAP-144](papers/PAP-144.md) — 坂本弘道「東京見て歩き 千川上水を歩く」『コア』（日本設備工業新聞社・2021年7月・CiNii crid 1520575263312765696）（2026-11-29・第401回・cir.nii OpenSearch RSS書誌確認・repo grep 0件＝repo初出）— 設備工業界誌「東京見て歩き」連載の千川上水歩行記事＝水まわり業界メディア側の千川上水扱いの証跡（歩行区間は本文未見・同連載の四河川関連他回の有無も未確認・坂本正行〔月刊『水』〕とは別表記・断定しない） ／ 旧番号: — ／ 所在のみ（CiNii OpenSearch RSSメタデータ・本文未取得）（ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第401回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第401回:' in readme:
        print('README: 第401回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第400回:')]
        assert len(hits) == 1, 'README anchor 第400回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-647]' in index:
        print('INDEX: GOV-647 already present; skip')
    else:
        assert '## 行政・公的機関（644件）' in index, 'INDEX 行政 heading mismatch'
        assert '## ブログ・個人サイト（395件）' in index, 'INDEX ブログ heading mismatch'
        assert '## 論文・研究報告・データ（139件）' in index, 'INDEX 論文 heading mismatch'
        assert '資料ファイル総数: 2016件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        # BLOG: after BLOG-396 (3 lines)
        bhits = [i for i, l in enumerate(lines) if l.startswith('- [BLOG-396]')]
        assert len(bhits) == 1, 'INDEX anchor BLOG-396 found %d' % len(bhits)
        for k, key in enumerate(['BLOG-397', 'BLOG-398', 'BLOG-399']):
            lines.insert(bhits[0] + 1 + k, LINES[key])
        # PAP: after PAP-141 (3 lines)
        phits = [i for i, l in enumerate(lines) if l.startswith('- [PAP-141]')]
        assert len(phits) == 1, 'INDEX anchor PAP-141 found %d' % len(phits)
        for k, key in enumerate(['PAP-142', 'PAP-143', 'PAP-144']):
            lines.insert(phits[0] + 1 + k, LINES[key])
        # GOV: after GOV-646 (1 line)
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-646]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-646 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINES['GOV-647'])
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（644件）', '## 行政・公的機関（645件）')
        index = index.replace('## ブログ・個人サイト（395件）', '## ブログ・個人サイト（398件）')
        index = index.replace('## 論文・研究報告・データ（139件）', '## 論文・研究報告・データ（142件）')
        index = index.replace('資料ファイル総数: 2016件', '資料ファイル総数: 2023件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: 7 lines inserted; counts updated')


if __name__ == '__main__':
    main()
# retrigger 401
# retrigger 401 (2)
