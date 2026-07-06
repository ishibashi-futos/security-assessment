# アーキテクチャ

本プラグインの構成要素と、README.md に定義されたセキュリティアセスメントプロセス（Phase 0〜4）との対応を示す。

## 構成要素の全体像

```txt
security-assessment/                          # リポジトリルート = マーケットプレイス(GitHub リポジトリ名)
├── .claude-plugin/
│   └── marketplace.json                     # マーケットプレイスカタログ
├── docs/                                    # プラグイン開発側のドキュメント（本書など）
└── plugins/
    └── security-assessment/                 # プラグイン本体
        ├── .claude-plugin/plugin.json       # プラグインマニフェスト
        ├── commands/                        # ユーザーの入り口（7コマンド）
        ├── agents/                          # サブエージェント（1つ）
        ├── skills/                          # ワークフロースキル5 + ナレッジスキル5
        └── README.md
```

- **コマンド** = ユーザーが明示的に起動する入り口（薄いラッパー。実体はスキルに委譲）
- **ワークフロースキル** = 各 Phase の実行手順の実体（Step の入力・出力・完了条件を定義）
- **ナレッジスキル** = 判定基準・脅威カタログ・制度知識のリファレンス（ワークフロースキルから参照される）
- **エージェント** = 機械的な調査作業の委譲先（低コストモデル指定）

## Phase / Step とコンポーネントの対応表

| Phase | Step | コマンド | ワークフロースキル | 参照するナレッジスキル / エージェント |
|-------|------|----------|--------------------|--------------------------------------|
| 0 | 0a: Tier 判定 | `/security-assessment:start`, `:phase0` | `phase0-screening` | — |
| 0 | 0b: フレーム化 | `:phase0` | `phase0-screening` | `knowledge-risk-model`（評価尺度の宣言） |
| 1 | 1: 概要把握・カテゴリ設定 | `:phase1` | `phase1-initial-assessment` | `vendor-researcher`（公開情報収集） |
| 1 | 2: 要件・基準の明確化 | `:phase1` | `phase1-initial-assessment` | `knowledge-certifications`, `knowledge-evidence-tiers`, `vendor-researcher` |
| 2 | 3: 詳細化・データフロー | `:phase2` | `phase2-risk-analysis` | — |
| 2 | 4a: 従来型脅威分析 | `:phase2` | `phase2-risk-analysis` | `knowledge-risk-model` |
| 2 | 4b: AI 固有脅威分析 | `:phase2` | `phase2-risk-analysis` | `knowledge-llm-threats`, `knowledge-agentic-threats`, `knowledge-risk-model` |
| 3 | 5: リスク対応の選択 | `:phase3` | `phase3-treatment-review` | `knowledge-risk-model`（4分類の選択基準） |
| 3 | 6: 残存リスク・カバレッジ | `:phase3` | `phase3-treatment-review` | `knowledge-risk-model` |
| 3 | 7: 報告レポート作成 | `:phase3` | `phase3-treatment-review` | `knowledge-evidence-tiers`（凡例） |
| 4 | 8: 承認条件の確定 | `:phase4` | `phase4-approval-monitoring` | — |
| 4 | 9: 再評価トリガー・棚卸し | `:phase4` | `phase4-approval-monitoring` | — |
| 横断 | 進捗確認・再開 | `:status` | （state.json を直接参照） | — |

ナレッジスキル `knowledge-evidence-tiers`（エビデンス信頼度4階層）は全 Step の記載ルールとして横断的に参照される。

## スキル一覧

| スキル | 種別 | 役割 |
|--------|------|------|
| `phase0-screening` | ワークフロー | Step 0a/0b。Tier 判定表（データ分類 D × 接続方式 C × 事業影響度 B）と Tier 別実施 Step 表を内蔵 |
| `phase1-initial-assessment` | ワークフロー | Step 1/2。サービスカテゴリ（A: 非 AI / B: AI 機能内蔵 / C: AI エージェント）の判定と認証切り分け表 |
| `phase2-risk-analysis` | ワークフロー | Step 3/4。NIST SP 800-30 の6タスク手順とリスク登録簿の形式を内蔵 |
| `phase3-treatment-review` | ワークフロー | Step 5/6/7。リスク対応4分類・残存リスク・レポート構成 |
| `phase4-approval-monitoring` | ワークフロー | Step 8/9。承認条件・再評価トリガー |
| `knowledge-risk-model` | ナレッジ | 発生可能性×影響度の5段階判定基準（文言付き）、5×5 マトリクス、リスク対応4分類の選択基準 |
| `knowledge-llm-threats` | ナレッジ | OWASP Top 10 for LLM Applications 2025（LLM01〜LLM10）のカタログ |
| `knowledge-agentic-threats` | ナレッジ | OWASP Top 10 for Agentic Applications 2026（ASI01〜10）、Agentic AI Threats（T1〜T15）、MITRE ATLAS 突合手順 |
| `knowledge-certifications` | ナレッジ | SOC 2 / ISMS / ISMAP / CAIQ の保証範囲と読みどころ |
| `knowledge-evidence-tiers` | ナレッジ | エビデンス信頼度4階層（E1〜E4）の定義と表記方法 |

## ファイル規約

以下のパスは**プラグインを利用するユーザーのプロジェクト**内に生成される（プラグインリポジトリ内ではない）。`<slug>` はサービス名の小文字ケバブケース（例: `acme-minutes-ai`）。

### 成果物: `docs/security-review/<slug>/`

| ファイル | 生成 Step | 内容 |
|----------|-----------|------|
| `step0a-tier.md` | 0a | Tier 判定結果と根拠、実施 Step 一覧 |
| `step0b-scope.md` | 0b | 目的・範囲・前提・リスク許容度・評価尺度・情報源 |
| `step1-overview.md` | 1 | サービス基本情報、コンポーネント、カテゴリ判定 |
| `step2-requirements.md` | 2 | 要件一覧（4軸）、認証取得状況、切り分け表 |
| `step3-dataflow.md` | 3 | データフロー図、保管詳細、AI 必須4項目 |
| `step4a-conventional-threats.md` | 4a | 従来型脅威の6タスク実施記録とリスク登録簿 |
| `step4b-ai-threats.md` | 4b | AI 固有脅威の6タスク実施記録とリスク登録簿 |
| `step5-risk-treatment.md` | 5 | リスク対応方針（4分類）と対策一覧 |
| `step6-residual-risk.md` | 6 | 残存リスク、リスクオーナー、カバレッジ集計 |
| `step7-report.md` | 7 | 統制部門・意思決定者向け報告レポート |
| `step8-approval.md` | 8 | 承認形態・利用条件・承認記録 |
| `step9-monitoring.md` | 9 | 再評価トリガー、棚卸し周期、未確認事項の期限 |

Tier により生成されないファイルがある（Tier 1 は step3 / step4a / step4b / step6 を省略。詳細は `phase0-screening` スキルの Tier 別実施 Step 表）。

### 進捗・引き継ぎ: `memory/security-assessment/<slug>/`

| ファイル | 内容 | 書き込みタイミング |
|----------|------|--------------------|
| `state.json` | 進捗状態（下記スキーマ） | 各 Step の完了時に更新 |
| `journal.md` | 追記型の活動記録（実施スキル・結果概要・未解決の論点） | 各 Step の完了時に追記 |
| `notes.md` | ヒアリングメモ・未整理情報 | 随時 |

`state.json` スキーマ:

```json
{
  "service": "Acme Minutes AI",
  "slug": "acme-minutes-ai",
  "vendor": "Acme Corp",
  "category": "B",
  "is_ai_agent": false,
  "tier": 2,
  "data_class": "D1",
  "connection": "C2",
  "business_impact": "B1",
  "steps_planned": ["0a", "0b", "1", "2", "3", "4a", "4b", "5", "6", "7", "8", "9"],
  "steps_completed": ["0a", "0b"],
  "next_step": "1",
  "updated_at": "2026-07-06"
}
```

`next_step` が `"monitoring"` になったら審査クローズ（Phase 4 完了、継続評価フェーズ）。

## 設計原則（README の基本方針との対応）

| README の基本方針 | 実装 |
|-------------------|------|
| 段階的な実行 | 全ワークフロースキルが「1 Step ずつ・ユーザー確認を挟む」を明記。Tier 判定で実施 Step を間引く |
| 成果物の管理 | 上記ファイル規約を全スキル・全コマンドで統一 |
| 具体性の確保 | 各スキルの基本方針節に具体表現の例（TLS 1.3、AES-256 等）を明記 |
| 出典の明示 | エビデンス信頼度タグ（E1〜E4）の付与を全スキルの完了条件に組み込み |

設計上の判断の記録は [DECISIONS.md](DECISIONS.md) を参照。
