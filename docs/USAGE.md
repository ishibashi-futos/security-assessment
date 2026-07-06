# 使い方ガイド

典型シナリオ「新しい SaaS を審査したい」を、海外製の AI 議事録サービス **Acme Minutes AI**（架空）を例にウォークスルーする。

## 前提

- [INSTALL.md](INSTALL.md) の手順でプラグインをインストール済み
- **審査対象のプロジェクト**（審査ドキュメントを置きたいリポジトリ・ディレクトリ）で Claude Code を起動していること。成果物はそのプロジェクトの `docs/security-review/` に、進捗記録は `memory/` に生成される

## 全体の流れ

| フェーズ | コマンド | やること | 主な成果物 |
|----------|----------|----------|-----------|
| Phase 0 | `/security-assessment:start`（または `:phase0`） | Tier 判定、評価範囲の確定 | `step0a-tier.md`, `step0b-scope.md` |
| Phase 1 | `/security-assessment:phase1` | 概要把握・カテゴリ設定、要件の切り分け | `step1-overview.md`, `step2-requirements.md` |
| Phase 2 | `/security-assessment:phase2` | データフロー可視化、脅威分析 | `step3-dataflow.md`, `step4a-…md`, `step4b-…md` |
| Phase 3 | `/security-assessment:phase3` | リスク対応、残存リスク、レポート | `step5-…md`, `step6-…md`, `step7-report.md` |
| Phase 4 | `/security-assessment:phase4` | 承認条件、再評価トリガー | `step8-approval.md`, `step9-monitoring.md` |

各フェーズは1ステップずつ進み、必要な情報はその都度質問される（一括自動生成はしない設計）。

## ウォークスルー: Acme Minutes AI の審査

### 1. 審査の開始（Phase 0）

```text
/security-assessment:start Acme Minutes AI
```

Claude はまずサービス名・ベンダー名・想定用途を確認し、スラグ `acme-minutes-ai` を決めて審査記録を初期化する。続いて Step 0a の Tier 判定のために、次の3軸をヒアリングされる:

- **データ分類**: 「経営会議の議事録も対象。顧客名や取引情報を含む」→ D1（機密情報）
- **接続方式**: 「Google Workspace と SSO 連携。録音はユーザーが会議ごとに手動で開始し、議事録データはサービス側に保存される」→ C2（会議・カレンダーへの自動参加や API での自動連携があれば C3 になる）
- **事業影響度**: 「停止しても会議は開ける。影響は限定的」→ B1

この例では合計 6 点 + 上書きルール「D1 → 最低 Tier 2」で **Tier 2（標準評価）** に確定し、以下が生成される:

- `docs/security-review/acme-minutes-ai/step0a-tier.md` — 判定根拠と実施 Step 一覧
- `memory/security-assessment/acme-minutes-ai/state.json` — 進捗状態
- `memory/security-assessment/acme-minutes-ai/journal.md` — 活動記録

続けて Step 0b で評価範囲・リスク許容度（例: 「議事録の国外保存は要確認事項」）を確定し、`step0b-scope.md` が生成される。

### 2. 初期アセスメント（Phase 1）

```text
/security-assessment:phase1 acme-minutes-ai
```

- **Step 1**: ベンダー公開情報の調査（サブエージェント `vendor-researcher` に委譲可能）。AI 議事録サービスは LLM 要約機能を持つため**カテゴリ B（AI 機能内蔵 SaaS）**と判定され、Phase 2 で OWASP LLM Top 10 を使うことが確定する。データ保存リージョンや学習利用の有無で不明が残れば「不明」として記録される → `step1-overview.md`
- **Step 2**: 要件を組織・データ・技術・運用の4軸で定義し、ベンダーの SOC 2 / ISMS / ISMAP / CAIQ の取得状況から「認証でカバー済み `[E1]`」「自己申告のみ `[E2]`」「個別確認が必要」の切り分け表を作成 → `step2-requirements.md`

### 3. 詳細分析（Phase 2）〜承認（Phase 4）

```text
/security-assessment:phase2 acme-minutes-ai
/security-assessment:phase3 acme-minutes-ai
/security-assessment:phase4 acme-minutes-ai
```

- Phase 2 では Mermaid のデータフロー図と、NIST SP 800-30 の6タスクに沿った脅威分析（従来型 + LLM 固有）を実施し、リスク登録簿を作る
- Phase 3 では各リスクに回避・軽減・移転・受容を割り当て、残存リスクとリスクオーナーを確定し、`step7-report.md`（統制部門向けレポート）を作成する
- Phase 4 では利用承認条件（例: 「D1 議事録の投入は学習オプトアウト設定の完了を条件に許可」）と再評価トリガーを確定して審査をクローズする

すべての成果物は `docs/security-review/acme-minutes-ai/` に揃い、各記載にはエビデンス信頼度タグ（`[E1]`〜`[E4]`）が付く。

## 中断と再開

審査は何日かかっても構わない。セッションを閉じても記録は `memory/` に残っているため、いつでも再開できる:

```text
/security-assessment:status
```

- 引数なし: 進行中の全審査の一覧（サービス / Tier / 完了 Step / 次の Step）を表示
- `/security-assessment:status acme-minutes-ai`: 該当審査の詳細と「未解決の論点」を表示し、続きのフェーズをそのまま再開できる

## 自然言語での起動

コマンドを覚えていなくても、「Acme Minutes AI のセキュリティ審査を始めたい」「この SaaS のリスク評価の続きをやりたい」のような依頼で対応するスキルが自動起動する。明示的に進めたい場合はコマンドを使う方が確実。

## よくある質問

- **成果物の出力先を変えたい**: 各フェーズ実行時に「成果物は `<パス>` に出力して」と指示すれば上書きできる（既定は `docs/security-review/`）
- **Tier 1 と判定されたのに詳細分析をしたい**: `/security-assessment:phase2` の実行時に「Tier 1 だが詳細分析を実施したい」と明示すれば実施できる（journal に記録される）。判定自体を見直す場合は Step 0a の Tier 判定を再実行する
- **複数サービスの並行審査**: スラグごとにディレクトリが分かれるため、同一プロジェクトで並行できる
