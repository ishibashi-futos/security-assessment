# セキュリティ審査スキル

自組織向けに SaaS・AIエージェントツールを導入する際に、該当サービスのセキュリティ審査対応を支援する Claude Code / Claude Cowork 向けのスキル・プラグインを提供します。

## インストールとクイックスタート

Claude Code のセッション内で:

```text
/plugin marketplace add ishibashi-futos/security-assessment
/plugin install security-assessment@security-assessment
```

審査したいプロジェクトで審査を開始する:

```text
/security-assessment:start <サービス名>
```

以降は対話に従って Phase 0（Tier 判定）から段階的に進む。中断した審査は `/security-assessment:status` で再開できる。

詳細ドキュメント:

- [docs/INSTALL.md](docs/INSTALL.md) — インストール手順（Git 経由 / ローカル）と動作確認
- [docs/USAGE.md](docs/USAGE.md) — 典型シナリオのウォークスルー（AI 議事録 SaaS の審査例）
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — Phase/Step とコマンド・スキルの対応、ファイル規約
- [docs/DECISIONS.md](docs/DECISIONS.md) — 実装時の設計判断の記録
- [docs/SELF_CHECK.md](docs/SELF_CHECK.md) — セルフチェック結果

## リポジトリ構成

```txt
security-assessment/                      # リポジトリルート(GitHub リポジトリ名。プラグイン名は security-assessment)
├── .claude-plugin/
│   └── marketplace.json                 # マーケットプレイスのカタログ定義(必須)
├── docs/                                # インストール・使い方・設計ドキュメント
├── scripts/
│   └── self_check.py                    # 構造・整合性のセルフチェックスクリプト
└── plugins/
    └── security-assessment/             # プラグイン本体
        ├── .claude-plugin/
        │   └── plugin.json              # プラグインのメタデータ(必須)
        ├── commands/                    # スラッシュコマンド定義
        │   ├── start.md                 # 審査の開始
        │   ├── status.md                # 進捗確認・再開
        │   └── phase0.md 〜 phase4.md   # 各フェーズの明示実行
        ├── agents/
        │   └── vendor-researcher.md     # ベンダー公開情報の収集エージェント
        ├── skills/                      # Agent Skills(SKILL.md群)
        │   ├── phase0-screening/        # Phase 0: スクリーニングとフレーム化
        │   ├── phase1-initial-assessment/  # Phase 1: 初期アセスメント
        │   ├── phase2-risk-analysis/    # Phase 2: 詳細分析とリスク評価
        │   ├── phase3-treatment-review/ # Phase 3: 対策立案と審査
        │   ├── phase4-approval-monitoring/ # Phase 4: 承認と継続評価
        │   ├── knowledge-risk-model/    # リスク評価モデル(5段階マトリクス)
        │   ├── knowledge-llm-threats/   # OWASP LLM Top 10 2025 カタログ
        │   ├── knowledge-agentic-threats/  # OWASP Agentic 脅威カタログ + ATLAS
        │   ├── knowledge-certifications/   # SOC 2 / ISMS / ISMAP / CAIQ の読み方
        │   └── knowledge-evidence-tiers/   # エビデンス信頼度4階層の定義
        └── README.md
```

## セキュリティアセスメントプロセスの全体像

開発者・ベンダー・プロジェクト担当者へのヒアリングや Web 検索などを通じて一次情報を収集し、スクリーニングからリスク分析、対策立案、承認後の継続評価までのドキュメント作成を支援・自動化する。プロセス全体は NIST SP 800-39 のリスクマネジメント4要素（フレーム化・アセスメント・対応・モニタリング）に対応させ、導入時の一回きりの審査で終わらないライフサイクル型とする。

* Phase 0: スクリーニングとフレーム化
  * Step 0a: Tier 判定 — 扱うデータ分類 × 接続方式（SSO / API 連携 / エージェント実行権限）× 事業影響度により評価深度（Tier）を決定し、以降の実施 Step を取捨選択する
  * Step 0b: 評価範囲・前提条件・リスク許容度・評価尺度の確定（NIST SP 800-30「準備」ステップに準拠）
* Phase 1: 初期アセスメント
  * Step 1: 対象サービス・コンポーネントの概要把握、サービスカテゴリ設定（AIエージェントか否かで以降の分析観点を分岐）
  * Step 2: セキュリティ要件・基準の明確化（組織、データ、技術、運用の4軸）。第三者認証（SOC 2 Type II / ISMS / ISMAP 等）でカバー済みの範囲と個別確認が必要な範囲の切り分け表を作成する
* Phase 2: 詳細分析とリスク評価
  * Step 3: 対象システムの詳細化とデータフロー可視化。AIエージェントの場合は、付与される権限・利用可能なツール・メモリ／コンテキストの保持・入力データの学習利用有無を必須記載とする
  * Step 4: 脅威分析。手順は SP 800-30 の6タスク（脅威源の特定 → 脅威事象の特定 → 脆弱性と素因的条件の特定 → 発生可能性の特定 → 影響の大きさの特定 → リスクの判断）に準拠する
    * Step 4a: 従来型脅威（OWASP Top 10 / OWASP ASVS 等をベースにしたリスク調査）
    * Step 4b: AI 固有脅威（OWASP Top 10 for LLM Applications 2025 / OWASP Top 10 for Agentic Applications をカタログとして使用。高 Tier 案件では MITRE ATLAS との突合を追加）
* Phase 3: 対策立案と審査
  * Step 5: リスク対応の選択。回避・軽減・移転・受容の4分類のいずれかを各リスクに明示する
  * Step 6: 残存リスクの算定と対策カバレッジ評価。残存リスクごとにリスクオーナー（受容判断者）を明記する
  * Step 7: 内部向け / 情報セキュリティ統制部門向けアセスメント結果報告レポート作成。各記載事項にエビデンス信頼度（後述）を付記する
* Phase 4: 承認と継続評価
  * Step 8: 利用承認条件・制約事項の確定（例: 扱ってよいデータ分類の上限、接続許可範囲）
  * Step 9: 再評価トリガーの定義（大型アップデート、サブプロセッサ変更、インシデント公表、契約更新）と定期棚卸し周期の設定

## リスク評価モデル

評価の再現性とサービス間の比較可能性を確保するため、以下をスキル内で固定し、全アセスメントで共通に使用する。

* **リスクモデル**: リスクは脅威・脆弱性・発生可能性・影響度の関数として評価する（NIST SP 800-30 準拠）
* **評価尺度**: 発生可能性 × 影響度の 5 段階マトリクス
* **リスク対応の分類**: 回避 / 軽減 / 移転 / 受容 の4分類

## エビデンス信頼度の階層

「出典の明示」における一次情報は、以下の証拠力の階層で区別し、レポート上で可視化する。

1. **第三者監査済み**: SOC 2 Type II 報告書、ISMAP 登録、ISO/IEC 27001・27017 認証
2. **ベンダー自己申告**: CAIQ 回答、Trust Center、セキュリティホワイトペーパー（CAIQ は CSA CCM に基づく自己評価であり監査保証ではない点に注意）
3. **ヒアリング回答**: 開発者・ベンダー・プロジェクト担当者からの聴取内容
4. **自組織での技術検証**: 実環境・検証環境での動作確認結果

## 基本方針

* **段階的な実行**: 一度に全てのドキュメントを作成したり、全てのスキルを1つに集約するのではなく、1ステップずつ必要な情報をユーザーに確認しながら実行する。Tier 判定の結果に応じて実施 Step を間引き、過剰評価を避ける。
* **成果物の管理**: 各ステップの成果物ドキュメントは、ユーザーからの特別な指示がない限り `docs/security-review/` に出力する。ステップ間・エージェント間の journal・活動記録・ナレッジの共有は `memory/` で行う。
* **具体性の確保**: 抽象的な表現は用いない。「TLS 1.3 による暗号化」「AES-256 による DB 暗号化」のように、具体的な技術・運用レベルに落とした表現を用いる。
* **出典の明示**: 調査結果や、具体的な実装・サービス機能に踏み込んだ記述には、一次情報に基づく出典または検証に基づく事実を必ず併記し、上記のエビデンス信頼度の階層のいずれに基づく記述かを明示する。

## 参考規格・フレームワーク

* NIST SP 800-30 Rev.1「リスクアセスメントの実施の手引き」（IPA 邦訳: https://www.ipa.go.jp/files/000025325.pdf ）
* NIST SP 800-39「Managing Information Security Risk」
* NIST AI RMF / ISO/IEC 42001（AI リスクの管理系フレームワーク）
* OWASP Top 10 / OWASP ASVS（従来型 Web・SaaS 脅威）
* OWASP GenAI Security Project — Top 10 for LLM Applications 2025 / Top 10 for Agentic Applications / Agentic AI Threats and Mitigations（ https://genai.owasp.org/ ）
* MITRE ATLAS（AI に対する攻撃者視点のナレッジベース）
* SOC 2 / ISMS（ISO/IEC 27001）/ ISMAP（第三者認証・登録制度）