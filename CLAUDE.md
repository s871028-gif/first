# Claude + Codex Integration

Claude Code で開発・実行する、Anthropic Claude と OpenAI Codex を連携させたコード生成パイプライン。

## アーキテクチャ

```
ユーザー入力 (タスク)
    │
    ▼
Claude (Anthropic API)  ─── 仕様書を生成 (plan)
    │
    ▼
Codex (OpenAI API)  ─────── コードを生成 (generate)
    │
    ▼
Claude (Anthropic API)  ─── コードをレビュー (review)
    │
    ▼
最終出力
```

## セットアップ

```bash
pip install -r requirements.txt
cp .env.example .env
# .env に API キーを設定
```

## 環境変数

| 変数名 | 必須 | 説明 |
|--------|------|------|
| `ANTHROPIC_API_KEY` | ✓ | Anthropic API キー |
| `OPENAI_API_KEY` | ✓ | OpenAI API キー |
| `CLAUDE_MODEL` | - | 使用するClaudeモデル (default: `claude-sonnet-4-6`) |
| `CODEX_MODEL` | - | 使用するCodexモデル (default: `codex-mini-latest`) |

## 使い方

```bash
# 基本的な使い方
python main.py "バイナリサーチを実装してください"

# 仕様書も表示
python main.py --show-spec "バイナリサーチを実装してください"

# 生成された生コードも表示
python main.py --show-raw "バイナリサーチを実装してください"
```

## ファイル構成

```
.
├── main.py              # CLI エントリーポイント
├── src/
│   ├── claude_agent.py  # Claude API: plan() と review()
│   ├── codex_client.py  # OpenAI API: generate()
│   └── pipeline.py      # 3ステップのパイプライン
├── requirements.txt
└── .env.example
```

## 開発コマンド

```bash
# 依存関係インストール
pip install -r requirements.txt

# ヘルプ表示
python main.py --help
```
