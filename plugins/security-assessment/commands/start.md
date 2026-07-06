---
description: 新しい SaaS / AI エージェントツールのセキュリティ審査を開始する（Phase 0 の Tier 判定から実行）
argument-hint: [サービス名]
---

新しいセキュリティ審査を開始します。対象サービス: $ARGUMENTS

1. 対象サービス名が指定されていない場合は、まずユーザーに「サービス名・ベンダー名・想定用途」を確認してください。
2. `${CLAUDE_PLUGIN_ROOT}/skills/phase0-screening/SKILL.md` を読み、記載された手順に**そのまま**従って Phase 0（Step 0a: Tier 判定 → Step 0b: フレーム化）を実行してください。
3. 既に同じサービスの審査記録（`memory/security-assessment/<slug>/state.json`）が存在する場合は、新規開始せず `/security-assessment:status` での再開をユーザーに案内してください。
