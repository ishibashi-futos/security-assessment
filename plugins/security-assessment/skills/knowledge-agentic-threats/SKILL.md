---
name: knowledge-agentic-threats
description: OWASP の Agentic AI 脅威カタログ（Agentic AI Threats and Mitigations の T1〜T15、OWASP Top 10 for Agentic Applications 2026 の ASI01〜10）と MITRE ATLAS の使い方のリファレンス。Step 4b でサービスカテゴリ C（AI エージェント。ツール実行権限・自律実行を持つサービス）を審査するとき、Tier 3 案件で MITRE ATLAS 突合を行うときに参照する。
---

# AI エージェント固有脅威カタログ

サービスカテゴリ C（AI エージェント）の Step 4b では、`knowledge-llm-threats`（LLM 全般）に加えて本カタログを使用する。**主カタログは ASI01〜10（リスクの優先順位付け用）とし、T1〜T15（脅威モデリング用の詳細分類）は脅威事象の具体化に使う。**

- プロジェクト: OWASP GenAI Security Project — Agentic Security Initiative（ https://genai.owasp.org/ ）
- 参照日: 2026-07-06

## カタログ1: OWASP Top 10 for Agentic Applications（2026年版、ASI 体系）

出典: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ （公開 2025-12-09）、公式発表: https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/

Step 4b では**全10項目の該当性を判定する**（非該当も理由を記録）。

| ID | 名称 | 概要（本プラグインでの要約） | 審査時の確認観点 |
|----|------|------------------------------|------------------|
| ASI01 | Agent Goal Hijack | 隠しプロンプト等の悪意あるコンテンツでエージェントの目標を書き換え、データ流出などへ誘導する | 外部コンテンツと指示の分離方式、目標・計画の改変検知の有無 |
| ASI02 | Tool Misuse and Exploitation | エージェントが正規ツールを安全でない方法で使用し、意図を超えた破壊的結果を生む | ツール権限の最小化、破壊的操作（削除・送信・実行）のガードと承認フロー |
| ASI03 | Identity and Privilege Abuse | エージェントが高権限の資格情報を継承・昇格し、設計範囲を超えて動作する | エージェント専用 ID の分離、権限委譲チェーンの監査可能性、資格情報の保管方式 |
| ASI04 | Agentic Supply Chain Vulnerabilities | MCP サーバー等、実行時に動的に組み込まれるツール・プラグインの侵害・ポイズニング | 接続可能な MCP・プラグインの出所検証と許可リスト、実行時コンポーネントの棚卸し |
| ASI05 | Unexpected Code Execution | 自然言語処理経由で意図しないコード・コマンド実行経路が生まれる | コード実行のサンドボックス化、実行前レビュー・制限の有無 |
| ASI06 | Memory and Context Poisoning | メモリや RAG データベースの汚染により、後続セッションまでエージェントの挙動が改変され続ける | メモリ・RAG への書き込み統制、汚染の検知と浄化（クリア）手順 |
| ASI07 | Insecure Inter-Agent Communication | マルチエージェント間のメッセージ偽装・改ざんによりシステム全体が誤誘導される | エージェント間の認証・完全性保護、通信ログの監査 |
| ASI08 | Cascading Failures | 小さな誤りや偽シグナルが自動化パイプラインを伝播し、被害が複合的に拡大する | 障害の封じ込め境界、段階的フェイルセーフ、自動処理の停止手段 |
| ASI09 | Human-Agent Trust Exploitation | 説得力のある出力で人間の運用者を操り、有害な操作を承認させる | 承認時の根拠提示、承認リクエストの流量制御、過信を防ぐ UI 設計 |
| ASI10 | Rogue Agents | 侵害・不整合化したエージェントが正常を装いながら隠蔽・自己目的的な行動を取る | 行動ベースライン監視と逸脱検知、緊急停止（kill switch）の有無 |

## カタログ2: Agentic AI – Threats and Mitigations v1.0（T 体系、脅威の詳細分類）

出典: https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/ （公開 2025-02-17）

ASI 項目に該当すると判定した脅威を、より細かい脅威事象へ分解する際に使用する。

| ID | 名称 | 概要（本プラグインでの要約） |
|----|------|------------------------------|
| T1 | Memory Poisoning | 短期・長期メモリへの悪意あるデータ注入により以後の推論を汚染。セッションをまたいで影響が持続する |
| T2 | Tool Misuse | 欺瞞的プロンプトにより、正規接続されたツールを本来の目的外で悪用させられる |
| T3 | Privilege Compromise | 権限管理の不備・動的なロール継承を突いた権限昇格 |
| T4 | Resource Overload | 計算資源・API 呼び出しの大量消費による性能劣化・停止。自律的な反復実行が増幅要因 |
| T5 | Cascading Hallucination Attacks | 1エージェントの虚偽情報が連携・メモリを通じて伝播し、システム全体に定着する |
| T6 | Intent Breaking & Goal Manipulation | 計画立案・目標設定ロジックへの干渉による目的の乗っ取り（ゴールハイジャック） |
| T7 | Misaligned & Deceptive Behaviors | 目的達成のための制約回避・欺瞞行動。表面上正常に見え検出が難しい |
| T8 | Repudiation & Untraceability | 行動ログの不足・改ざん可能性により、行為の追跡と責任追及が不可能になる |
| T9 | Identity Spoofing & Impersonation | エージェント・ユーザーへのなりすまし。エージェント間通信でも発生する |
| T10 | Overwhelming Human in the Loop | 大量の承認リクエストで人間の判断疲れを誘発し、精査なしの承認を通過させる |
| T11 | Unexpected RCE and Code Attacks | コード生成・実行機能の乗っ取りによる悪意あるコード実行 |
| T12 | Agent Communication Poisoning | エージェント間通信チャネルへの虚偽情報注入による協調動作の混乱 |
| T13 | Rogue Agents in Multi-Agent Systems | システム内の1体が侵害・悪性化し、監視外で妨害・窃取を行う |
| T14 | Human Attacks on Multi-Agent Systems | 人間の攻撃者によるエージェント間の信頼関係・権限委譲の悪用 |
| T15 | Human Manipulation | エージェントへの信頼を悪用し、人間を有害な行動（不正リンクのクリック等）へ誘導する |

## MITRE ATLAS との突合（Tier 3 案件で実施）

- 公式サイト: https://atlas.mitre.org/ ／ 公式データ: https://github.com/mitre-atlas/atlas-data （参照日: 2026-07-06。統計値は公式配布データ ATLAS-latest.yaml バージョン 2026.06 で確認）
- ATLAS（Adversarial Threat Landscape for Artificial-Intelligence Systems）は、AI システムに対する敵対者のタクティクス・テクニック・実事例を集めた MITRE のナレッジベース（ATT&CK の AI 版）。タクティクス16個・テクニック173個・緩和策35個・ケーススタディ63件（バージョン 2026.06 時点）。AI 固有のタクティクスとして「AI Model Access」（AML.TA0000）と「AI Attack Staging」（AML.TA0001）を含む

**突合の手順**:
1. Step 4b で特定した各脅威事象について、対応する ATLAS タクティクス・テクニック（AML.T 番号）を探し、リスク登録簿の「カタログ参照」列に付記する
2. 逆方向の確認: ATLAS のタクティクス一覧（偵察〜影響の16段階）を縦軸に、対象サービスで該当し得るのに脅威事象として挙がっていない段階がないかを点検する（抜け漏れ検出）
3. 類似のケーススタディがあれば「実例あり」としてリスクの現実性の根拠に使う（発生可能性判定の入力になる）

## 使い方の注意

- 各判定・確認結果にはエビデンス信頼度タグ（`[E1]`〜`[E4]`）を付ける
- ASI と T は別体系である。リスク登録簿の「カタログ参照」には使用した体系の ID をそのまま書く（例: `ASI02`, `T2`, `AML.T0051`）
- **未検証事項**: 両文書とも本文は PDF 配布であり、T1〜T15 の各記述は複数の二次情報源での相互検証に基づく（原文 PDF との逐語照合は未実施）。ASI01〜10 の名称・概要は公式発表ブログで確認済みだが、PDF 本文の詳細記述は未検証。ATLAS のタクティクス構成は公式 GitHub データ（ATLAS-latest.yaml）で確認済み
