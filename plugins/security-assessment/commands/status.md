---
description: 進行中のセキュリティ審査の進捗を確認し、中断した審査を続きから再開する
argument-hint: [サービス slug（省略時は全件表示）]
---

セキュリティ審査の進捗確認と再開を行います。対象: $ARGUMENTS

1. 現在のプロジェクトの `memory/security-assessment/` 配下を確認してください。
   - 引数で slug が指定されていればその `state.json` と `journal.md` を読む
   - 指定がなければ全サービスの `state.json` を読み、一覧表（サービス名 / Tier / 完了 Step / 次の Step / 最終更新日）で提示する
2. `memory/security-assessment/` が存在しない・空の場合は「進行中の審査はありません。`/security-assessment:start <サービス名>` で開始できます」と案内してください。
3. 特定サービスの状態を表示した場合は、`state.json` の `next_step` に対応するフェーズ（Step 0a/0b → phase0、Step 1/2 → phase1、Step 3/4 → phase2、Step 5/6/7 → phase3、Step 8/9 → phase4）を特定し、再開するかユーザーに確認してください。再開する場合は `${CLAUDE_PLUGIN_ROOT}/skills/` 配下の対応するフェーズスキル（phase0-screening / phase1-initial-assessment / phase2-risk-analysis / phase3-treatment-review / phase4-approval-monitoring）の SKILL.md を読み、その「前提（開始時の処理）」から実行してください。
4. `journal.md` の「未解決の論点」に残っている項目があれば、再開時に必ずユーザーに提示してください。
