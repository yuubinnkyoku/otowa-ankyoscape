#!/usr/bin/env python3
# 第597回: README索引化 Phase 2 移行ヘルパー（単発・GitHub Actionsサーバー側で実行）
# README「## 現時点で重要なこと」（ストック）を docs/現時点で重要なこと.md へ移し、
# READMEを索引版へ書き換える。README本文をpush_filesのcontentに渡さないための方式。
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
TAG = "pre-phase2-2026-12-07"
STOCK_REL = "docs/現時点で重要なこと.md"
NOTE_REL = "docs/2026-12-07（第597回）・README索引化Phase 2の記録.md"
HISTORY_REL = "docs/更新履歴/2026-12/2026-12-07.md"


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print("git failed:", args, r.stdout, r.stderr)
        sys.exit(1)
    return r.stdout.strip()


def fail(msg):
    print("PHASE2_FAIL:", msg)
    sys.exit(1)


def main():
    readme_path = ROOT / "README.md"
    index_path = ROOT / "docs/sources/INDEX.md"
    old_bytes = readme_path.read_bytes()
    old_size = len(old_bytes)
    text = old_bytes.decode("utf-8")
    lines = text.split("\n")
    md5_before = hashlib.md5(index_path.read_bytes()).hexdigest()

    # ---- Step 1: 復元基準タグ（移行前の状態＝このチェックアウトのHEAD） ----
    head = git("rev-parse", "HEAD")
    existing = git("ls-remote", "--tags", "origin", TAG)
    if existing:
        tagged = existing.split()[0]
        if tagged != head:
            # taggedがheadの祖先なら許容（並走コミット挟み込み対策。並走実行はREADMEを変更しないため復元基準として有効）
            r = subprocess.run(["git", "merge-base", "--is-ancestor", tagged, head], cwd=ROOT, capture_output=True)
            if r.returncode != 0:
                fail("tag exists pointing elsewhere: %s != %s" % (tagged, head))
    else:
        git("tag", TAG, head)
        git("push", "origin", TAG)
    print("PHASE2_TAG:", TAG, head)

    # ---- セクション特定（見出し行の完全一致で探す） ----
    def find(heading, start=0):
        for i in range(start, len(lines)):
            if lines[i] == heading:
                return i
        fail("heading not found: " + heading)

    i_oq = find("## 未解決問題")
    i_all = find("## 水系の全体像")
    i_stock = find("## 現時点で重要なこと")
    i_src = find("## 出典の扱い", i_stock + 1)
    if not (i_oq < i_all < i_stock < i_src):
        fail("section order unexpected")

    section = lines[i_stock:i_src]
    bullets_before = sum(1 for l in section if l.startswith("- "))
    links_before = sum(l.count("](") for l in section)
    docs_links_before = sum(l.count("](docs/") for l in section)
    print("PHASE2_SECTION_LINES:", len(section))
    print("PHASE2_BULLETS_BEFORE:", bullets_before)
    print("PHASE2_LINKS_BEFORE:", links_before)
    print("PHASE2_DOCS_LINKS_BEFORE:", docs_links_before)

    # ---- Step 2-1: ストック正本を新設（リンク書換は ](docs/ -> ]( のみ） ----
    stock_path = ROOT / STOCK_REL
    if stock_path.exists():
        fail("stock file already exists")
    header = [
        "# 現時点で重要なこと",
        "",
        "> 本ファイルは「現時点で重要なこと」（ストック）の正本です。第431回移行（2026-11-30）ではフロー（回別bullet）の分離のみで、ストックはREADME.mdに残っていました。2026-12-07のPhase 2移行（利用者決定）で、README.mdから本ファイルへ移しました。移行前のREADME全文はタグ `pre-phase2-2026-12-07` で復元できます。",
        "> 更新条件（昇格ゲート）と運用は AGENTS.md「更新履歴・README・未解決課題の運用ルール」第3項のとおり。本ファイルはサイズが大きいため、更新はヘルパー＋workflow方式のみで行い、全文のcontent渡しは禁止です。",
        "",
    ]
    moved = [l.replace("](docs/", "](") for l in section]
    stock_path.write_text("\n".join(header + moved) + "\n", encoding="utf-8")

    bullets_after = sum(1 for l in moved if l.startswith("- "))
    links_after = sum(l.count("](") for l in moved)
    docs_links_after = sum(l.count("](docs/") for l in moved)
    if bullets_after != bullets_before:
        fail("bullet count mismatch %d != %d" % (bullets_after, bullets_before))
    if len(moved) != len(section):
        fail("line count mismatch")
    if links_after != links_before:
        fail("link total mismatch")
    if docs_links_after != 0:
        fail("docs/ links remain after rewrite")

    # サンプルリンク到達確認（移動先docs/からの相対解決・先頭から5件）
    samples = []
    seen = set()
    for l in moved:
        for t in re.findall(r"\]\(([^)#\s]+)", l):
            if t.startswith(("http://", "https://", "mailto:")):
                continue
            if t in seen:
                continue
            seen.add(t)
            if (ROOT / "docs" / unquote(t)).exists():
                samples.append(t)
                if len(samples) >= 5:
                    break
        if len(samples) >= 5:
            break
    if len(samples) < 3:
        fail("sample link check < 3")
    print("PHASE2_SAMPLE_LINKS:", " | ".join(samples))

    # ---- Step 2-3: READMEを索引版へ ----
    head_part = lines[:i_oq]
    while head_part and head_part[-1] == "":
        head_part.pop()
    oq_block = [
        "## 未解決問題",
        "",
        "このリポジトリの中心です。解決していない問題は川別の概要へ埋め込まず、独立した文書として追跡します。正本は `docs/open-questions/` です。READMEの旧セクションにあった4件はすべて独立文書へ反映済みです（OQ-001・OQ-002・OQ-005・OQ-007）。",
        "",
        "- [水窪川と弦巻川は合流していたのか](docs/open-questions/OQ-001-水窪川と弦巻川の合流・接続問題.md)",
        "- [音羽谷西側の弦巻川下流はいつ成立したのか](docs/open-questions/OQ-002-音羽谷西側の弦巻川下流の成立年代.md)",
        "- [更新世の旧河道はどちら向きに流れていたのか](docs/open-questions/OQ-005-更新世の旧河道の流向問題.md)",
        "- [千川上水から弦巻川・水窪川へ直接分水したのか](docs/open-questions/OQ-007-千川上水から弦巻川・水窪川への直接分水.md)",
        "",
        "→ [未解決問題の一覧](docs/open-questions/README.md)",
    ]
    for oq in ["OQ-001-水窪川と弦巻川の合流・接続問題.md", "OQ-002-音羽谷西側の弦巻川下流の成立年代.md",
               "OQ-005-更新世の旧河道の流向問題.md", "OQ-007-千川上水から弦巻川・水窪川への直接分水.md"]:
        if not (ROOT / "docs/open-questions" / oq).exists():
            fail("OQ file missing: " + oq)
    zentai = lines[i_all:i_stock]
    while zentai and zentai[-1] == "":
        zentai.pop()
    index_block = [
        "## 索引",
        "",
        "- [現時点で重要なこと（ストック正本）](docs/現時点で重要なこと.md) — 現在の到達点の正本（2026-12-07 Phase 2移行でREADMEから分離）",
        "- [未解決問題の一覧](docs/open-questions/README.md)",
        "- [更新履歴（月別索引）](docs/更新履歴/README.md)",
        "- 川別文書: [水窪川](docs/水窪川.md)・[弦巻川](docs/弦巻川.md)・[谷端川](docs/谷端川.md)・[人参川](docs/人参川.md)",
        "- [地名・河川名対照表](docs/地名・河川名対照表.md)",
        "- [四河川の橋名・橋跡調査](docs/四河川の橋名・橋跡調査.md)",
        "- [地図一覧](docs/地図一覧.md)",
        "- [空中写真目録](docs/空中写真目録.md)",
        "- [出典索引](docs/sources/INDEX.md)",
        "- [docs索引](docs/README.md)",
    ]
    stub_block = [
        "## 現時点で重要なこと",
        "",
        "現在の到達点（ストック）の正本は [docs/現時点で重要なこと.md](docs/現時点で重要なこと.md) へ移しました（2026-12-07・Phase 2移行）。READMEには索引のみを置きます。更新条件（昇格ゲート）はAGENTS.mdのとおりで、更新先は移行先ファイルです。",
    ]
    shutten = lines[i_src:]
    new_lines = head_part + [""] + oq_block + [""] + zentai + [""] + index_block + [""] + stub_block + [""] + shutten
    new_text = "\n".join(new_lines)
    readme_path.write_text(new_text, encoding="utf-8")
    new_size = len(new_text.encode("utf-8"))
    print("PHASE2_README_OLD_SIZE:", old_size)
    print("PHASE2_README_NEW_SIZE:", new_size)
    if new_size >= 50000:
        fail("new README too large: %d" % new_size)

    # ---- Step 2-5: AGENTS.mdへPhase 2ルールを追記（指定文面そのまま） ----
    agents_path = ROOT / "AGENTS.md"
    atext = agents_path.read_text(encoding="utf-8")
    if "READMEの索引化（Phase 2" not in atext:
        block = """### 3. READMEの索引化（Phase 2・利用者決定済み・追記日2026-12-07）

- `README.md` は索引のみとする。「現時点で重要なこと」（ストック）の正本は `docs/現時点で重要なこと.md` に置く（2026-12-07 Phase 2移行）。
- ストックの更新条件（昇格ゲート）は第1節の3条件（OQ解決済み／同時代一次史料の直接確認による通説更新／複数文書波及の新事実）のまま、更新先を `README.md` から `docs/現時点で重要なこと.md` に読み替える。
- ストック更新時は該当主題の既存記述を上書き（統合・置換）し、詳細は川別文書または `docs/open-questions/` に置く。
- `docs/現時点で重要なこと.md` はサイズが大きいため、更新はヘルパー＋workflow方式（`docs/sources/INDEX.md` と同じ）で行い、全文のcontent渡しは禁止する。
- `README.md` への追記は、新規ドキュメント・セクションへのリンク追加のみ可とする。
"""
        agents_path.write_text(atext.rstrip("\n") + "\n\n" + block, encoding="utf-8")

    # ---- Step 2-3: docs/README.md（docs索引）へストック正本リンクを追加 ----
    docs_index_path = ROOT / "docs/README.md"
    dtext = docs_index_path.read_text(encoding="utf-8")
    if "現時点で重要なこと.md" not in dtext:
        anchor = "- [資料索引](sources/INDEX.md)"
        if anchor not in dtext:
            fail("docs/README anchor not found")
        add = "- **[現時点で重要なこと（ストック正本）](現時点で重要なこと.md)** — 現在の到達点（ストック）の正本。2026-12-07 Phase 2移行でREADME.mdから分離"
        dtext = dtext.replace(anchor, anchor + "\n" + add, 1)
        docs_index_path.write_text(dtext, encoding="utf-8")

    # ---- INDEX.md不変の検証 ----
    md5_after = hashlib.md5(index_path.read_bytes()).hexdigest()
    if md5_after != md5_before:
        fail("INDEX.md md5 changed")
    print("PHASE2_INDEX_MD5:", md5_before)

    # ---- Step 4: 第597回ノート＋更新履歴bullet ----
    sample_str = "、".join("`%s`" % s for s in samples)
    note = f"""# 2026-12-07（第597回）・README索引化Phase 2の実施記録

## 目的

利用者が2026-12-07に決定したREADME索引化（Phase 2）を実施する。READMEの「## 現時点で重要なこと」セクション（ストック{bullets_before} bullet・README全体の約98%）を丸ごとdocsへ移し、READMEは索引のみにする。第431回移行（2026-11-30）ではフロー（回別bullet 380本）の分離のみで、ストックは仕様対象外としてREADMEに残っていた。

## 実施内容（コミット構成）

1. **push①（Vibe→main）**: 移行ヘルパー（`migrate_phase2.py`）をpushし、SHA固定rawで実物を取得してローカル原本とdiff検証した上で、ワークフロー（`.github/workflows/phase2-migrate.yml`）をpushして発火させた（単発ワークフロー方式・README本文のcontent渡しは禁止のためサーバー側gitのみで実施）。
2. **botコミット①（移行本体）**: 本ヘルパーが以下を実施:
   - タグ `pre-phase2-2026-12-07` を作成（移行前README全文の復元基準。タグ先は移行直前のHEAD `{head}`）。
   - README「## 現時点で重要なこと」セクション全体（{len(section)}行）を抽出し、`docs/現時点で重要なこと.md` を新設（冒頭に見出しと由来注記を付与）。移動分の相対リンクは `](docs/` → `](` への機械的置換のみ（{docs_links_before}件）で、文言変更はしていない。
   - READMEを索引版へ書き換え: タイトル・intro・「## 水系の全体像」は保持。「## 未解決問題」は、旧セクションの4件（合流問題・弦巻川下流の成立年代・更新世旧河道の流向・千川上水からの直接分水）がすべて `docs/open-questions/` の独立文書（OQ-001・OQ-002・OQ-005・OQ-007）に反映済みであることを確認し、未反映記述はなかったため追加移行は行わず、リンクのみのセクションにした。索引リンク（ストック正本・更新履歴索引・open-questions索引・川別文書4件・地名・河川名対照表・四河川の橋名・橋跡調査・地図一覧・空中写真目録・出典索引・docs索引）を新設し、「## 現時点で重要なこと」は移行先へのリンクのみのスタブにした。「## 出典の扱い」は保持。
   - `docs/README.md`（docs索引）にストック正本へのリンクを追加。
   - `AGENTS.md` にPhase 2ルール（第3項）を利用者決定済み文面のまま追記。
   - `docs/sources/INDEX.md` は不変（md5一致を検証）。
   - 本ノートと第597回bullet（`docs/更新履歴/2026-12/2026-12-07.md`）を作成。
3. **botコミット②（自己削除）**: ヘルパーとワークフローを削除。

## 検証結果（すべてPASS）

- ストックbullet総数: 移行前 {bullets_before} → 移行後 {bullets_after}（消滅ゼロ）
- 移動セクションの行数: 移行前 {len(section)}行 → 移行後 {len(moved)}行（一致）
- リンク総数: 移行前 {links_before} → 移行後 {links_after}（一致）。`docs/` 始まりリンクの書換数 {docs_links_before}件、書換後の残存 0件
- READMEサイズ: {old_size} バイト → {new_size} バイト（50KB未満）
- `docs/sources/INDEX.md` のmd5: {md5_before}（移行前後で不変）
- サンプルリンク到達確認: 移動先から相対リンクで解決する対象を{len(samples)}件確認（{sample_str}）

## 移行後の運用（Step 3）

- 昇格ゲート（OQ解決済み／同時代一次史料の直接確認による通説更新／複数文書波及の新事実の3条件）は不変。更新先をREADMEから `docs/現時点で重要なこと.md` へ読み替える。
- 同ファイルの更新はヘルパー＋workflow方式のみとし、全文のcontent渡しは禁止する。
- READMEへの追記は、新規ドキュメント・セクションへのリンク追加のみ可。
- 毎時実行のサマリは従来どおり `docs/更新履歴/YYYY-MM/YYYY-MM-DD.md` 宛て（変更なし・insert.pyの変更も不要）。

## 採番

新規sourceなし（INDEX計数・採番とも不変）。

**この定期タスクは更新可否にかかわらず継続（停止しない）。**
"""
    (ROOT / NOTE_REL).write_text(note, encoding="utf-8")

    history_path = ROOT / HISTORY_REL
    htext = history_path.read_text(encoding="utf-8")
    bullet = (f"- **第597回:** **README索引化Phase 2を実施（利用者決定・README.md {old_size}バイト→{new_size}バイト）"
              f"＋ストック{bullets_before} bulletを[現時点で重要なこと](../../現時点で重要なこと.md)へ移行（行数{len(section)}行・リンク書換{docs_links_before}件・消滅ゼロを検証）"
              f"＋READMEを索引版へ書き換え（未解決問題はリンクのみ・旧4件はOQ-001/002/005/007へ反映済みで未反映記述なし）"
              f"＋タグ `pre-phase2-2026-12-07` を復元基準として作成＋AGENTS.mdへPhase 2ルール（第3項）を追記＋docs索引へストック正本リンク追加"
              f"＋[第597回ノート](../../2026-12-07（第597回）・README索引化Phase 2の記録.md)。"
              f"開始HEAD={head[:8]}（Phase 2ヘルパーpush=第597回・ワークフロー発火コミット・push前list_commits再照合で並走なし）。INDEX.mdはmd5不変。新規sourceなし。**\n")
    if "第597回" not in htext:
        history_path.write_text(bullet + htext, encoding="utf-8")

    print("PHASE2_DONE")


if __name__ == "__main__":
    main()
