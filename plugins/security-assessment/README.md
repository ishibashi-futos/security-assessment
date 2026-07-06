# security-assessment プラグイン

SaaS・AI エージェントツールを組織に導入する際のセキュリティ審査を、NIST SP 800-30 / OWASP GenAI カタログに準拠したワークフローとして実行する Claude Code / Claude Cowork 向けプラグイン。

プロセス全体の設計（Phase 0〜4、リスク評価モデル、エビデンス信頼度の階層）は[リポジトリルートの README](../../README.md) を参照。インストール手順は [docs/INSTALL.md](../../docs/INSTALL.md)、使い方は [docs/USAGE.md](../../docs/USAGE.md)。

## 提供コンポーネント

### コマンド

| コマンド | 内容 |
|----------|------|
| `/security-assessment:start [サービス名]` | 新しい審査を開始（Phase 0 から） |
| `/security-assessment:status [slug]` | 進捗確認と中断した審査の再開 |
| `/security-assessment:phase0` 〜 `:phase4` | 各フェーズの明示実行 |

### ワークフロースキル（5）

`phase0-screening` / `phase1-initial-assessment` / `phase2-risk-analysis` / `phase3-treatment-review` / `phase4-approval-monitoring`

各 Phase の Step の入力・出力・完了条件を定義する実行手順の実体。「新しい SaaS を審査したい」等の依頼で自動起動もする。

### ナレッジスキル（5）

`knowledge-risk-model` / `knowledge-llm-threats` / `knowledge-agentic-threats` / `knowledge-certifications` / `knowledge-evidence-tiers`

リスク判定基準（5段階×5段階）、OWASP LLM / Agentic 脅威カタログ、認証制度の保証範囲、エビデンス信頼度4階層のリファレンス。すべて出典 URL・参照日付き。

### エージェント（1）

`vendor-researcher` — ベンダー公開セキュリティ情報の収集を委譲する読み取り専用エージェント（低コストモデル指定）。

## 成果物の出力先

審査を実行しているプロジェクトの `docs/security-review/<サービスslug>/` に Step ごとの審査ドキュメント、`memory/security-assessment/<サービスslug>/` に進捗・journal が生成される。詳細は [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md)。
