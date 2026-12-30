# product_harness

AI エージェントにアプリケーションを作らせるための、汎用ハーネスの雛形です。以前のプロジェクトのハーネスで得た仕組みと判断基準から、プロジェクト固有の部分を取り除いて作りました。

## 何ができるか

- `scripts/new-app` で、新しいアプリのリポジトリにハーネス一式を入れる（1 コマンド）。
- アプリは、構想 → 要件 → 設計 → 実装（スライスごと）→ リリース → 改善、の段階で進む。小さな試作は `prototype` の道筋で段階を減らせる（`harness/LIFECYCLE.md`）。
- 既存のものを直す、小さく明確で元に戻しやすい修正は、記録を作らずに直接行い、結果だけを報告する（`harness/WORK-CYCLE.md` の "Direct work"）。
- それ以外の各作業は「作業の定義 → 変更 → 検証 → デモ → オーナーのフィードバック → 振り返り」で閉じる。振り返りで出た学びは、オーナーが採否を決めてからハーネスに入る。
- 守るべきことは文章ではなく仕組みで守る（Stop フックで検証、危険なコマンドの拒否、`harness-check` による記録の点検）。
- アプリで得た汎用的な学びは、この雛形へ「上流への提案」として戻せる。雛形の更新は `scripts/harness-sync` でアプリに取り込める。

## 使い方

新しいアプリを作る:

```bash
scripts/new-app ~/dev/my-app --name my-app --owner matsuhiro
```

そのフォルダを Claude Code で開き、作りたいものを日本語で説明してください。`work-start` スキルが構想（Discover）の段階から始めます。

雛形の更新をアプリに取り込む（アプリのリポジトリで）:

```bash
scripts/harness-sync --check
```

## 構成

| 場所 | 内容 |
| --- | --- |
| `AGENTS.md` / `CLAUDE.md` | エージェントの入口（常に読み込まれる地図） |
| `harness/PRINCIPLES.md` | 原則と、その理由 |
| `harness/INVARIANTS.md` | 不変条件と、それを守る仕組み |
| `harness/WORK-CYCLE.md`、`harness/LIFECYCLE.md` | 作業の状態、アプリの段階と道筋 |
| `harness/REGISTERS.md` | 判断基準・判例・あとで考える課題などの登録簿の書式 |
| `.agents/skills/` | 15 のスキル（`.claude/skills` はここへのリンク） |
| `harness/hooks/` | フック（Python 標準ライブラリのみ） |
| `scripts/` | `verify`、`harness-check`、`diff-summary`、`new-app`、`harness-sync` |
| `harness/skeleton/` | 新しいアプリに一度だけ書くファイルの雛形 |
| `harness/manifest.txt` | 雛形が持つファイルの一覧（同期の対象） |
| `tests/selftest.py`、`tests/test_hooks.py` | 雛形の自己テストと、フックの試験（`scripts/verify` が毎回実行） |

ハーネスのファイルは英語（STE の書き方）、オーナーへの報告は日本語です。
