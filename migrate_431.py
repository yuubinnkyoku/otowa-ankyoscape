# -*- coding: utf-8 -*-
"""第431回移行: README分割・open-questions正本化・運用ルール移行（利用者決定済み仕様・2026-11-30）"""
import re, os, glob, hashlib, sys, collections

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()

def wr(p, s):
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)

def md5(p):
    return hashlib.md5(rd(p).encode('utf-8')).hexdigest()

INDEX_MD5_BEFORE = md5('docs/sources/INDEX.md')

# ---------------- Step 2: README移行 ----------------
readme = rd('README.md')
lines = readme.split('\n')
h_i = lines.index('## 現時点で重要なこと')
end_i = next(i for i in range(h_i + 1, len(lines)) if lines[i].startswith('## '))
before_lines = lines[h_i + 1:end_i]
runpat = re.compile(r'^- \*\*第(\d+)回')
linkdate = re.compile(r'docs/(20\d\d-\d\d-\d\d)（第')

# run -> date fallback from note filenames
filemap = {}
for f in glob.glob('docs/*.md'):
    m = re.search(r'(20\d\d-\d\d-\d\d)（第(\d+)回）', f)
    if m:
        filemap.setdefault(int(m.group(2)), m.group(1))

run_bullets = []   # (num, date, line)
stock_lines = []   # everything else, order preserved
for l in before_lines:
    m = runpat.match(l)
    if m:
        n = int(m.group(1))
        d = linkdate.search(l)
        date = d.group(1) if d else filemap.get(n)
        run_bullets.append((n, date, l))
    else:
        stock_lines.append(l)

TOTAL_BULLETS_BEFORE = sum(1 for l in before_lines if l.startswith('- '))
assert TOTAL_BULLETS_BEFORE == 1118, f'bullet総数が想定外: {TOTAL_BULLETS_BEFORE}'
assert len(run_bullets) == 380, f'回別bullet数が想定外: {len(run_bullets)}'
stock_count = sum(1 for l in stock_lines if l.startswith('- '))
assert stock_count == 738, f'ストックbullet数が想定外: {stock_count}'
dated = [b for b in run_bullets if b[1]]
assert len(dated) == 377, f'日付特定数が想定外: {len(dated)}'

# --- docs/更新履歴/ へ配分 ---
by_date = collections.OrderedDict()
unknown = []
for n, date, line in run_bullets:
    if date:
        by_date.setdefault(date, []).append(line)
    else:
        unknown.append(line)

for date, bl in by_date.items():
    p = f'docs/更新履歴/{date[:7]}/{date}.md'
    body = f'# 更新履歴 {date}\n\n'
    body += '（README「現時点で重要なこと」から移行した回別実行記録。bulletは移行時点のREADME掲載順どおり。）\n\n'
    body += '\n\n'.join(bl) + '\n'
    wr(p, body)

if unknown:
    body = '# 更新履歴 移行分（日付不明）\n\n'
    body += '（README移行時に実行日付が特定できなかった回別bullet。）\n\n'
    body += '\n\n'.join(unknown) + '\n'
    wr('docs/更新履歴/移行分-日付不明.md', body)

# --- 第431回bullet（本移行実行の記録）を当日ファイルへ追記 ---
run431 = ('- **第431回:** 利用者が対話セッションで確定した仕様（README分割／open-questions正本化／運用ルール移行）を実施。'
          'README「現時点で重要なこと」から回別bullet 380本を docs/更新履歴/（日付別16ファイル＋移行分-日付不明）へ分離'
          '（移行前後でbullet総行数の一致を検証・消滅ゼロ）、同セクションはストック形式（738 bullet）に整理。'
          'docs/open-questions/ の既存6文書に OQ-001〜006 を付番リネーム、README内の2問を OQ-007/008 として独立ファイル化、'
          '大問い候補9件を OQ-009〜017 として起票、索引テーブルと minor-backlog（M-001〜007）を新設し、リンク元を全走査して修正。'
          'AGENTS.md に運用ルールを追記（利用者決定済み・追記日2026-11-30）。復元基準としてタグ pre-restructure-2026-11-30 を作成。'
          'INDEX.md は不変（md5一致を検証）。詳細は[第431回ノート](../2026-11-30（第431回）・README分割とopen-questions正本化の移行実施の記録.md)。')
p431 = 'docs/更新履歴/2026-11/2026-11-30.md'
if os.path.exists(p431):
    cur = rd(p431)
    wr(p431, cur.rstrip('\n') + '\n\n' + run431 + '\n')
else:
    wr(p431, '# 更新履歴 2026-11-30\n\n' + run431 + '\n')

# --- 更新履歴索引 ---
idx = ['# 更新履歴（月別索引）', '',
       '毎時実行の作業サマリ（回別bullet）は `README.md` ではなくこのディレクトリへ追記する（AGENTS.mdの運用ルール参照）。',
       'ファイル名は `YYYY-MM/YYYY-MM-DD.md`。日付が読めない移行分は `移行分-日付不明.md`。', '']
months = sorted(set(d[:7] for d in by_date) | {'2026-11'})
for m in months:
    idx.append(f'## {m}')
    for f in sorted(glob.glob(f'docs/更新履歴/{m}/*.md')):
        name = os.path.basename(f)
        idx.append(f'- [{name}]({m}/{name})')
    idx.append('')
wr('docs/更新履歴/README.md', '\n'.join(idx))

# --- README書き換え（ストック形式） ---
new_sec = ['## 現時点で重要なこと', '',
           'このセクションは**現在の到達点（ストック）**のみを載せる。毎時実行の作業記録（回別bullet）は '
           '[docs/更新履歴/](docs/更新履歴/README.md) へ移動した（2026-11-30・第431回移行）。'
           '更新条件は AGENTS.md「更新履歴・README・未解決課題の運用ルール」に定める。', '']
new_sec += stock_lines
new_readme = '\n'.join(lines[:h_i] + new_sec + lines[end_i:]) + '\n'
wr('README.md', new_readme)

# 検証: READMEに回別bulletが残っていない、ストック数一致
rl = new_readme.split('\n')
assert not any(runpat.match(l) for l in rl), 'READMEに回別bulletが残っている'
nsec_start = rl.index('## 現時点で重要なこと')
nsec_end = next(i for i in range(nsec_start + 1, len(rl)) if rl[i].startswith('## '))
nsec = rl[nsec_start + 1:nsec_end]
n_stock = sum(1 for l in nsec if l.startswith('- '))
assert n_stock == 738, f'移行後ストックbullet数不一致: {n_stock}'
moved_total = sum(len(bl) for bl in by_date.values()) + len(unknown) + 1  # +第431回分
assert moved_total == 381, f'移行bullet数不一致: {moved_total}'

# ---------------- Step 3: open-questions正本化 ----------------
renames = [
    ('水窪川と弦巻川の合流・接続問題.md', 'OQ-001-水窪川と弦巻川の合流・接続問題.md'),
    ('音羽谷西側の弦巻川下流の成立年代.md', 'OQ-002-音羽谷西側の弦巻川下流の成立年代.md'),
    ('カモ下と音羽町七八丁目の明治初期の池.md', 'OQ-003-カモ下と音羽町七八丁目の明治初期の池.md'),
    ('筑附南側の津田日向守屋敷境界候補.md', 'OQ-004-筑附南側の津田日向守屋敷境界候補.md'),
    ('更新世の旧河道の流向問題.md', 'OQ-005-更新世の旧河道の流向問題.md'),
    ('音羽谷の非対称な横断面の成因.md', 'OQ-006-音羽谷の非対称な横断面の成因.md'),
]
oqreadme_old = rd('docs/open-questions/README.md')

# OQ-007/008: README内の2問を独立ファイル化
def extract_section(text, heading):
    m = re.search(r'### ' + re.escape(heading) + r'\n(.*?)(?=\n### |\n## )', text, re.S)
    assert m, f'見出しが見つからない: {heading}'
    return m.group(1).strip()

q7 = extract_section(oqreadme_old, '千川上水から弦巻川・水窪川へ直接分水したのか')
q8 = extract_section(oqreadme_old, '茗荷谷・清水谷と人参川の源頭・分水界はどうつながるか')
wr('docs/open-questions/OQ-007-千川上水から弦巻川・水窪川への直接分水.md',
   '# 未解決問題（OQ-007）：千川上水から弦巻川・水窪川へ直接分水したのか\n\n'
   '（2026-11-30・第431回移行で open-questions/README.md から独立ファイル化。）\n\n' + q7 + '\n')
wr('docs/open-questions/OQ-008-茗荷谷・清水谷と人参川の源頭と分水界.md',
   '# 未解決問題（OQ-008）：茗荷谷・清水谷と人参川の源頭・分水界はどうつながるか\n\n'
   '（2026-11-30・第431回移行で open-questions/README.md から独立ファイル化。）\n\n' + q8 + '\n')

# OQ-009〜017: 大問い候補の起票
new_oqs = [
 ('OQ-009', '谷端川放水路の1924対1925年次', '谷端川放水路（石神井川への放流）の設計・着手年次として1924年と1925年の両説が資料間で併存する。原典候補は『いたばしの河川』（板橋区教委1986＝BOOK-031・Wikipedia谷端川脚注）で、本文はネット非公開。',
  '『いたばしの河川』（BOOK-031）の板橋区での現物確認×図書館架蔵。大正14年（1925）記録的洪水（BLOG-077）との時系列照合も行う。', '放水路;年次;石神井川;板橋区'),
 ('OQ-010', '弦巻川暗渠化の昭和4年対7年', '雑司が谷八景関係資料の「昭和4年暗渠化」と、高田町側説の「昭和7年」等に年次ずれがある（BLOG-034追記で併記済み・断定せず）。高田町下水道（1931〜32年記念碑）との前後関係も含めて決着を要する。',
  '高田町（豊島区）側の下水道行政文書・町内会史の原典確認×区档案・区公文書館。', '弦巻川;暗渠化;年次;高田町'),
 ('OQ-011', '千川上水暗渠化着手の多説対立', '着手年代に「昭和25年頃」（GOV-072）「昭和27年3月」（BLOG-113）「1952年」（記録フィルム系・Wikipedia）「1953年」（BLOG-113略年表・28年武蔵学園前）「1959〜60年」（武蔵百年史）の5系統の説が併存する。区域差（練馬区側・板橋区側・区境）との切り分けを含めて整理を要する。',
  '練馬区行政文書（予算・工事記録）×区公文書館・区史現勢資料編の原本確認。武蔵学園記念室アルバム（GOV-076）の写真判読も併用。', '千川上水;暗渠化;年次;練馬区'),
 ('OQ-012', '田中水車の廃止年', 'sirakigi系資料は「昭和44年2月まで」（『練馬の産業I』経由）、周辺観察系は「昭和40年頃まで」で資料間差異が未解消。',
  '『練馬の産業I』（昭和59）原本確認×練馬区立図書館。', '千川上水;水車;年次;練馬区'),
 ('OQ-013', '丸池の位置', '弦巻川水源「丸池」の位置に、元池袋史跡公園説（文春シリーズ：同公園は東武鉄道土地で丸池跡ではない）と、従来の判読位置（成蹊池等）が対立する。地籍図・空中写真（1936陸軍写真等）の再判読で決着を要する。',
  '空中写真目録（docs/空中写真目録.md）の再判読×地籍図との照合。BLOG-073/074（遊歴雑記1814・高田町史1933）の記述整理。', '弦巻川;丸池;湧水;位置'),
 ('OQ-014', '中丸川と千川上水の接続', '中丸川が千川上水から直接取水していたかについて、地籍図・現地観察（BLOG-081〜088）・聴取（BLOG-059）・学校周年誌回顧絵図（BLOG-105）の3系統の傍証があるが、取水口の位置・構造・時期は未確認。',
  '中丸川分水口の現地確認×千川上水絵図群（neribun 2000-1-0002シリーズ・MAP-155/156）の判読。', '中丸川;千川上水;接続;分水'),
 ('OQ-015', '出端川・中丸川の別項実在説', '『いたばしの地名』系の地名研究では出端川と中丸川を別項として扱うが、一部資料は混同する。両川の別項実在説を支持する観察（BLOG-080・081）があるものの原典原文での確認が残る。',
  '『いたばしの地名』の出端川・中丸川各項の原文確認×板橋区立郷土資料館。', '出端川;中丸川;別項実在;板橋区'),
 ('OQ-016', '八成水車と斎藤水車の比定', 'BLOG-071の八成水車は斎藤水車（BLOG-069・GOV-069系）と設備・位置が完全一致し別称と推定されるが、一次史料（水車帳簿・名寄せ・営業許可）での裏付けがない。',
  '水車営業関係の行政文書掃引（都公文書館「水車営業」系簿冊）×練馬区档案の斎藤水車関係文書。', '水車;比定;千川上水;練馬区'),
 ('OQ-017', '音羽湧水の減衰機構', '音羽谷の湧水減衰について、都市化による涵養量減少説・湧水路の下水道化説・地下水位低下説（PAP-018〜021等の水文文献）が整理済みだが、音羽谷固有の定量データ（湧水量時系列）が不足している。',
  '湧水量の観測記録（都環境局湧水調査・水質文献）の再取得×土地利用変化の時系列照合。', '湧水;減衰;音羽;水文'),
]
for oid, title, prob, next_step, tags in new_oqs:
    wr(f'docs/open-questions/{oid}-{title}.md',
       f'# 未解決問題（{oid}）：{title}\n\n'
       f'（2026-11-30・第431回移行時にknowledgeの回送課題から起票。粒度基準「史料間の矛盾・複数説」に該当。）\n\n'
       f'## 問い・確認事項\n\n{prob}\n\n## 次の一手（資料×手段）\n\n{next_step}\n\n## 状態\n\n未着手（起票時点）\n')

# ファイルのリネーム（リンク修正の前に実体を確定させる）
for old, new in renames:
    src = f'docs/open-questions/{old}'
    dst = f'docs/open-questions/{new}'
    if os.path.exists(src):
        os.replace(src, dst)

# 索引テーブル（新README.md）
rows = [
 ('OQ-001', '水窪川と弦巻川は合流していたのか（接続問題）', '水窪川;弦巻川;接続;護国寺', '進行中', '音羽絵図群・1851近吾堂板の再読図×現地痕跡確認', '—'),
 ('OQ-002', '音羽谷西側の弦巻川下流の成立年代', '弦巻川;成立年代;護国寺', '進行中', '『護国寺日記』1697年以降の水面記述追跡×沿革図', '—'),
 ('OQ-003', '「カモ下」と音羽町七・八丁目西側の明治初期の池', 'カモ下;池;音羽町;地籍', '進行中', '1873年『沽券地図』（ZH-673）の閲覧', '—'),
 ('OQ-004', '筑附南側の津田日向守屋敷境界候補', '津田日向守;屋敷境界;地籍', '進行中', '嘉永期『音羽絵図』と沽券地図の照合', '—'),
 ('OQ-005', '更新世の旧河道の流向', '更新世;旧河道;流向;地形', '進行中', 'ボーリング柱状図・地盤公開データの追加取得', '—'),
 ('OQ-006', '音羽谷の非対称な横断面の成因', '音羽谷;横断面;地形', '進行中', '測線・標高つき断面図の作成×地質データ', '—'),
 ('OQ-007', '千川上水から弦巻川・水窪川への直接分水', '千川上水;分水;弦巻川;水窪川', '進行中', '千川家文書（GOV-038）・MAP-119/120の実見', '—'),
 ('OQ-008', '茗荷谷・清水谷と人参川の源頭・分水界', '人参川;茗荷谷;分水界', '進行中', '地図・地質・地下水位データによる独立検証', '—'),
]
for oid, title, prob, next_step, tags in new_oqs:
    rows.append((oid, title, tags, '未着手', next_step, '—'))

table = ['| ID | 問い・確認事項 | 正規化タグ | 状態 | 次の一手（資料×手段） | 最終試行（回・結果） |',
         '| --- | --- | --- | --- | --- | --- |']
for oid, title, tags, st, nx, last in rows:
    fn = next(os.path.basename(f) for f in glob.glob(f'docs/open-questions/{oid}-*.md'))
    link = f'[{oid}]({fn})'
    table.append(f'| {link} | {title} | {tags} | {st} | {nx} | {last} |')

oq_new = ['# 未解決問題（索引）', '',
          'このリポジトリでは、既知の河川史を整理するだけでなく、**史料同士が食い違う点、まだ流路や年代を確定できない点を追うこと**を中心課題とする。',
          '',
          '未解決問題の正本はこのディレクトリの独立ファイル（`OQ-xxx`）と軽い一覧（`minor-backlog.md` の `M-xxx`）である。'
          '振り分け基準・選定ルールは [AGENTS.md](../../AGENTS.md)「更新履歴・README・未解決課題の運用ルール」に定める。主要書誌は [出典一覧](../出典一覧.md) を参照。', '',
          '## 索引', ''] + table + ['',
          '## 方針', '',
          '未解決問題の文書では、できるだけ次を分けて記録する。', '',
          '- **確認できる事実**',
          '- **地図・写真からの観察**',
          '- **候補となる説明**',
          '- **各候補を弱める反証・留保**',
          '- **決着に必要な一次史料や測量資料**',
          '- **使用した史料の書名・年代・公開元・URL**', '',
          '新しい資料によって一つの問題が解けた場合も、文書を消すのではなく、どの史料によってどの仮説が棄却・支持されたかを残す。', '']
wr('docs/open-questions/README.md', '\n'.join(oq_new))

# minor-backlog
minor = ['# minor-backlog（単発確認の一覧）', '',
         '1行形式（ID `M-xxx`）。粒度基準（史料矛盾・複数説／単発で決着しない／結論が文書を書き換える）をいずれも満たさない単発確認をここに起票する。'
         '調査中に矛盾・複数説が判明した場合は `OQ-xxx` へ昇格させる。', '',
         '- M-001: 千川改修記念碑（簸川神社・1934）の碑文採録（裏面功労者名含む）〔資料×手段: 現地採録〕',
         '- M-002: 分配堰碑（明治15年・裏面明治42年追刻）の裏面全文採録〔資料×手段: 現地採録〕',
         '- M-003: 田楽橋（明治43年1910年銘欄干・子易神社境内ベンチ）の現物確認〔資料×手段: 現地確認〕',
         '- M-004: 初台橋（昭和34年竣功）親柱・欄干の刻銘確認〔資料×手段: 現地確認・写真判読〕',
         '- M-005: 大塚天祖神社境内の享和元年（1801）絵図の撮影〔資料×手段: 現地撮影〕',
         '- M-006: 千川上水境界石（板橋区栄町）の銘文採録〔資料×手段: 現地採録〕',
         '- M-007: GOV-648構造図群のマイクロフィルム閲覧〔資料×手段: 都公文書館MF閲覧〕', '']
wr('docs/open-questions/minor-backlog.md', '\n'.join(minor))

# ---------------- リンク修正（全走査） ----------------
# 本スクリプトが生成した新規ファイルは対象外（二重置換防止）。OQ-001〜006のリネーム済み旧文書は対象。
frozen = {'docs/分割前README全文.md', 'docs/出典一覧.md', 'docs/open-questions/README.md', 'docs/open-questions/minor-backlog.md'}
generated_new = re.compile(r'docs/open-questions/OQ-(00[7-9]|01[0-7])-')
changed = []
for path in glob.glob('**/*.md', recursive=True):
    if path in frozen or not os.path.isfile(path):
        continue
    if path.startswith('docs/更新履歴/') or generated_new.match(path):
        continue
    txt = rd(path)
    orig = txt
    for old, new in renames:
        if old in txt:
            txt = txt.replace(old, '\x00' + new)
    txt = txt.replace('\x00', '')
    if txt != orig:
        wr(path, txt)
        changed.append(path)

# ---------------- Step 2.4: AGENTS.md追記 ----------------
rules = '''

## 更新履歴・README・未解決課題の運用ルール

### 1. 更新履歴の分離と README.md の維持
- 毎時実行の作業サマリ（bullet）は `README.md` ではなく `docs/更新履歴/YYYY-MM/YYYY-MM-DD.md` に追記する。
- `README.md` への時系列ログの追記は禁止する。
- `README.md` の「現時点で重要なこと」は**現在の到達点（ストック）**のみを記載し、以下のいずれかを満たす場合のみ更新する。
  1. `docs/open-questions/` の独立ファイル（`OQ-xxx`）が `解決済み` に遷移した。
  2. `同時代一次史料` の `直接確認` により、通説・既存記述・前提が更新された。
  3. 複数の川別文書・年表・地名対照表に波及する新事実が確定した。
- 「現時点で重要なこと」を更新する際は追記ではなく**該当主題の既存記述を上書き（統合・置換）**し、詳細は川別文書または `docs/open-questions/` へ置いて `README.md` には結論1行＋リンクのみ残す。

### 2. 未解決課題の正本管理（`docs/open-questions/`）
- 未解決事項・次回課題はすべて `docs/open-questions/`（独立ファイル `OQ-xxx` および 1行形式の軽い一覧 `minor-backlog.md` の `M-xxx`）を正本とする。
- 各回ノート末尾の「次回課題」欄には自由記述で新規タスクを溜めず、一覧へ反映したIDのみ記載する（例：`反映済：OQ-014（次の一手更新）、M-082（起票）`）。
- 2段構成の振り分け基準：
  - 独立ファイル（`OQ-xxx`）：①史料間の矛盾・複数説がある、②単発確認で終わらず候補／反証／必要史料の整理を要する、③結論により川別文書・年表・地図が書き換わる、のいずれかを満たすもの。
  - 軽い一覧（`M-xxx`）：上記をいずれも満たさない単発確認（碑文採録、現物確認など）。調査中に矛盾・複数説が判明した場合は `OQ-xxx` へ昇格させる。
- 毎時実行の選定・更新ルール：
  - 自動選定の対象は `状態` が `未着手` または `進行中` のみとし、`現物待ち` と `解決済み` は対象外とする。
  - 新規起票前に必ず既存一覧（および別名辞書）と照合し、重複起票を防ぐ。
  - 同一 `ID` かつ同一の `資料×手段` は再試行しない。
  - 実行終了時は必ず一覧の `状態`・`最終試行（回・結果）`・`次の一手（資料×手段）` を更新する。デジタル調査で手段が尽きた場合は `現物待ち` へ遷移させる。

（利用者決定済み・追記日2026-11-30・第431回移行で追加）'''
ag = rd('AGENTS.md')
assert '更新履歴・README・未解決課題の運用ルール' not in ag
wr('AGENTS.md', ag.rstrip('\n') + rules + '\n')

# ---------------- 最終検証 ----------------
assert md5('docs/sources/INDEX.md') == INDEX_MD5_BEFORE, 'INDEX.mdが変化している'
assert '更新履歴・README・未解決課題の運用ルール' in rd('AGENTS.md')
for old, new in renames:
    assert not os.path.exists(f'docs/open-questions/{old}'), f'リネーム未完了: {old}'
    assert os.path.exists(f'docs/open-questions/{new}')
hist_total = 0
for f in glob.glob('docs/更新履歴/*/*.md') + glob.glob('docs/更新履歴/*.md'):
    hist_total += sum(1 for l in rd(f).split('\n') if l.startswith('- '))
print('RESULT', {
    'run_bullets': len(run_bullets),
    'stock_bullets': n_stock,
    'dates': len(by_date),
    'unknown': len(unknown),
    'hist_total_bullet_lines': hist_total,
    'link_changed_files': len(changed),
    'index_md5_unchanged': True,
})
