#!/usr/bin/env python3
# retrigger: 393 (paths filter firing)
# -*- coding: utf-8 -*-
"""第393回: READMEに実行記録bulletを挿入し、INDEXにGOV-642・ORG-055の2行を挿入・計数更新するヘルパー。
使い方: python3 .393-insert.py [base_dir]  （既定 base_dir='.'）
- README.md: '- **第392回:' 行の直後に .393-bullet.txt の1行を挿入。
- docs/sources/INDEX.md: '- [GOV-641]' 行の直後に GOV-642 の1行を、
  '- [ORG-054]' 行の直後に ORG-055 の1行を挿入し、
  '## 行政・公的機関（639件）'→'（640件）'、
  '## 企業・団体の公式発表（54件）'→'（55件）'、
  '資料ファイル総数: 1994件'→'1996件' を更新。
"""
import io
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
README = os.path.join(BASE, 'README.md')
INDEX = os.path.join(BASE, 'docs', 'sources', 'INDEX.md')
HERE = os.path.dirname(os.path.abspath(__file__))
BULLET = os.path.join(HERE, '.393-bullet.txt')

LINES = {}
LINES['GOV-642'] = '- [GOV-642](gov/GOV-642.md) — 東京都下水道局「下水道台帳 図面説明」（SEMIS下水道台帳情報システム・図面説明頁・本文全文取得・2026-11-28・第393回・repo grep 0件＝source化repo初出）— 下水道台帳図の**公式凡例集**: ①合流管（実線）・汚水管（一点鎖線）・雨水管（破線）の線種と**合流幹線・汚水幹線・雨水幹線・雨水吐幹線・放流渠**の記号体系（「雨水吐幹線」「放流渠」の独立区分＝谷端川の石神井川放流の読図用語）②断面形状記号＝**馬てい形（第二雑司ヶ谷幹線の馬蹄形レンガ断面の台帳上の正式区分）**・卵形・複断面・**鞘管**・２条管③人孔の種類＝**伏越人孔（上流・中間・下流）・伏越分水人孔・伏越防潮扉付人孔（千川上水×下水路の立体交差の公式記号）**・分水人孔・防潮扉付人孔・都型組立矩形人孔の寸法群④変化点＝空気弁・制水弁・泥吐・起点・振り分け・**副管・転移シンボル（実際の管渠は重なっている：輻輳地区）**⑤地形・行政界＝河川・区境・町境レイヤー⑥T.P.標高・土被り・取付管（汚水15cm・雨水20cm）の定義⑦宅地内私設管の閲覧不可文言＝**第24回課題「下水道台帳直接確認」の読図基準資料**〔幹線名称一覧は含まずGOV-621未解決の幹線レイヤー文言採録は解消せず〕 ／ 旧番号: — ／ 直接確認（curl本文全文取得・ai）'
LINES['ORG-055'] = '- [ORG-055](org/ORG-055.md) — 西武鉄道「ウォーキング＆ハイキング」冊子（2025年7〜9月号・10〜12月号・2026年1〜3月号・7〜9月号・10〜12月号PDF・本文テキスト抽出・2026-11-28・第393回・冊子本体はrepo初出）— 四河川公式ウォーキングコース群: ①**「千川上水を踏破！」全5回（2025年7月〜2026年2月実施＝第391回課題⑥解消）**: 第1回取水口（新小金井駅▶関野橋▶玉川上水緑道▶境橋▶千川上水遊歩道▶関前橋▶東伏見駅・「全長約22㎞を５回に分けて踏破」）・第2回（「残り少なくなっている千川上水の開渠部分」・更新橋・立野橋・井草森公園）・第3回（中流域の暗渠部分・千川親水公園）・第4回（練馬城址公園サービスセンター共同開催・**「東長崎駅手前で直角に曲がる下流部分」＝千川上水北曲折点の公式コース側確認**・「千川の庚申塔」）・第5回最終区（**池袋駅▶谷端川緑道▶要町通り▶千川駅▶板橋区役所▶千川上水公園＝tokopan.seesaa 520092984（未収蔵）の原イベント確定・「旧千川浄水場があった千川上水公園」**）②**「池袋 雑司が谷 弦巻川跡をたどる！」（2026年9月5日）＝「池袋の地名ゆかりの丸池から神田川に注いでいた弦巻川」〔丸池＝池袋地名由来説の公共交通事業者側受容の定点・断定せず〕・雑司が谷〜江戸川公園の「緩やかな下り勾配」記述・明治通り▶弦巻通り▶護国寺▶関口台公園▶江戸川公園**③**「水窪川の川跡と文京音羽の坂めぐり！」（2026年12月19日実施予定＝本実行時点で未開催・東池袋中央公園▶坂下通り▶富士見坂▶庚申坂▶切支丹屋敷跡▶鼠坂▶江戸川橋駅＝水窪川主題の公式ウォーキングコースrepo初出）**④千川上水遊歩道→小金井公園（2026年9月2日）＝四河川の「川跡散歩」の公式イベント化の2025〜26年受容の定点〔2026年4-6月号・2025年1-6月号はCID直埋めで判読未了〕 ／ 旧番号: — ／ 直接確認（PDFダウンロード・本文テキスト抽出・ai）'


def main():
    with io.open(BULLET, encoding='utf-8') as f:
        bullet = f.read().strip('\n').rstrip(' ')
    assert bullet.startswith('- **第393回:'), 'bullet format check failed'
    assert '\n' not in bullet, 'bullet must be single line'

    # --- README ---
    with io.open(README, encoding='utf-8') as f:
        readme = f.read()
    if '- **第393回:' in readme:
        print('README: 第393回bullet already present; skip')
    else:
        lines = readme.split('\n')
        hits = [i for i, l in enumerate(lines) if l.startswith('- **第392回:')]
        assert len(hits) == 1, 'README anchor 第392回 found %d' % len(hits)
        lines.insert(hits[0] + 1, bullet)
        with io.open(README, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(lines))
        print('README: bullet inserted after line %d' % (hits[0] + 1))

    # --- INDEX ---
    with io.open(INDEX, encoding='utf-8') as f:
        index = f.read()
    if '- [GOV-642]' in index:
        print('INDEX: GOV-642 already present; skip')
    else:
        assert '## 行政・公的機関（639件）' in index, 'INDEX 行政 heading mismatch'
        assert '## 企業・団体の公式発表（54件）' in index, 'INDEX 団体 heading mismatch'
        assert '資料ファイル総数: 1994件' in index, 'INDEX 総数 mismatch'
        lines = index.split('\n')
        ghits = [i for i, l in enumerate(lines) if l.startswith('- [GOV-641]')]
        assert len(ghits) == 1, 'INDEX anchor GOV-641 found %d' % len(ghits)
        lines.insert(ghits[0] + 1, LINES['GOV-642'])
        ohits = [i for i, l in enumerate(lines) if l.startswith('- [ORG-054]')]
        assert len(ohits) == 1, 'INDEX anchor ORG-054 found %d' % len(ohits)
        lines.insert(ohits[0] + 1, LINES['ORG-055'])
        index = '\n'.join(lines)
        index = index.replace('## 行政・公的機関（639件）', '## 行政・公的機関（640件）')
        index = index.replace('## 企業・団体の公式発表（54件）', '## 企業・団体の公式発表（55件）')
        index = index.replace('資料ファイル総数: 1994件', '資料ファイル総数: 1996件')
        with io.open(INDEX, 'w', encoding='utf-8', newline='') as f:
            f.write(index)
        print('INDEX: GOV-642 and ORG-055 inserted; counts updated')


if __name__ == '__main__':
    main()
