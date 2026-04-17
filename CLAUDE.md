# Claude + Codex インテグレーション

Anthropic Claude と OpenAI Codex を連携させたコード生成パイプライン。Claude が仕様を立案し、Codex がコードを生成し、Claude がレビューする。Claude Code 上で開発・実行する。

## アーキテクチャ

```
ユーザー入力 (タスク文字列)
    │
    ▼
ClaudeAgent.plan()      ─── 仕様書を生成（アーキテクチャ・データ構造・エッジケース）
    │
    ▼
CodexClient.generate()  ─── 仕様書からPythonコードを生成
    │
    ▼
ClaudeAgent.review()    ─── コードの正確性・エッジケース・可読性・バグをレビュー
    │
    ▼
最終出力（ターミナルにMarkdownレンダリング）
```

### 主要クラス

| クラス | ファイル | 役割 |
|--------|----------|------|
| `ClaudeAgent` | `src/claude_agent.py` | Anthropic SDK のラッパー。`plan(task)` と `review(task, code)` を提供 |
| `CodexClient` | `src/codex_client.py` | OpenAI SDK のラッパー。`generate(spec)` を提供 |
| `Pipeline` | `src/pipeline.py` | 3ステップを統括し、`PipelineResult` データクラスを返す |

`PipelineResult` のフィールド: `task`, `spec`, `raw_code`, `review`

## ファイル構成

```
.
├── main.py              # Typer CLI エントリーポイント（generate コマンド）
├── src/
│   ├── __init__.py      # 空のパッケージ初期化
│   ├── claude_agent.py  # ClaudeAgent: plan() と review()
│   ├── codex_client.py  # CodexClient: generate()
│   └── pipeline.py      # Pipeline の統括 + PipelineResult
├── requirements.txt
├── .env.example
└── .gitignore
```

## セットアップ

```bash
pip install -r requirements.txt
cp .env.example .env
# .env を編集して API キーを設定
```

## 環境変数

| 変数名 | 必須 | 説明 |
|--------|------|------|
| `ANTHROPIC_API_KEY` | ✓ | Anthropic API キー |
| `OPENAI_API_KEY` | ✓ | OpenAI API キー |
| `CLAUDE_MODEL` | - | 使用する Claude モデル（デフォルト: `claude-sonnet-4-6`） |
| `CODEX_MODEL` | - | 使用する Codex モデル（デフォルト: `codex-mini-latest`） |

`python-dotenv` が実行時に `.env` を自動読み込みする。

## 使い方

```bash
# 基本的な使い方
python main.py "バイナリサーチを実装してください"

# Claude が生成した仕様書も表示
python main.py --show-spec "バイナリサーチを実装してください"

# レビュー前の生成コードも表示
python main.py --show-raw "バイナリサーチを実装してください"

# ヘルプ表示
python main.py --help
```

## 開発ワークフロー

### 依存関係のインストール
```bash
pip install -r requirements.txt
```

### パイプラインにステップを追加する手順
1. `ClaudeAgent` にメソッドを追加、または `src/` に新クライアントクラスを作成する。
2. `src/pipeline.py` の `Pipeline.run()` で新ステップを呼び出す。
3. `PipelineResult` データクラスに結果フィールドを追加する。
4. 必要に応じて `main.py` に CLI フラグを追加する。

### モデルの変更
`.env` の `CLAUDE_MODEL` または `CODEX_MODEL` を変更するだけでよい。コードの修正は不要。

### CLI フラグの追加
`main.py` は [Typer](https://typer.tiangolo.com/) を使用。`generate` 関数に `typer.Option(False, "--flag-name")` 型の `bool` パラメータを追加する。

## 規約

- **テストは未整備。** テストを追加する場合は `pytest` を使い、`tests/` ディレクトリに配置する。
- **CI/CD なし。** GitHub Actions ワークフローは存在しない。チェックはローカルで実施する。
- **システムプロンプト** はメソッド内にインラインで書かず、`claude_agent.py` のモジュールレベル定数として定義する。
- **モデルのデフォルト値** は各クライアントクラス内に持たせ、環境変数で上書きできる設計にする。
- **Rich** を使ってターミナル出力を統一する（API 呼び出し中はスピナー、結果は Markdown パネル）。
- **`.env` はコミット禁止。** gitignore 済み。必要なキーは `.env.example` に記載する。
- `__pycache__`、`*.pyc`、`*.pyo`、仮想環境（`.venv/`、`venv/`）は gitignore 済み。

## 依存パッケージ

| パッケージ | バージョン | 用途 |
|-----------|-----------|------|
| `anthropic` | >=0.40.0 | Anthropic Claude API クライアント |
| `openai` | >=1.50.0 | OpenAI Codex API クライアント |
| `python-dotenv` | >=1.0.0 | `.env` を環境変数に読み込む |
| `typer` | >=0.12.0 | CLI フレームワーク |
| `rich` | >=13.0.0 | ターミナル整形（スピナー・Markdown・パネル） |

## Git ブランチ

- `claude/add-claude-documentation-I5KbN` — 現在のドキュメント用ブランチ
- `claude/integrate-codex-claude-code-ssgol` — 初期インテグレーション用ブランチ
