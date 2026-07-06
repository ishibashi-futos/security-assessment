# セルフチェック結果

実施日: 2026-07-06 ／ 実施環境: Claude Code CLI 2.1.201（macOS） ／ 最終判定: **全項目 PASS**

チェックは「機械検証（[scripts/self_check.py](../scripts/self_check.py)、Python）」「公式 CLI 検証（`claude plugin validate`）」「ローカルインストールテスト」「レビューエージェントによる模擬実行・整合性・ナレッジ品質レビュー」の4系統で実施した。FAIL・指摘は修正のうえ再チェックし、全 PASS を確認した。

## 1. 構造検証 — PASS

| 項目 | 方法 | 判定 |
|------|------|------|
| SKILL.md 10件に frontmatter（name / description 非空）が存在 | `scripts/self_check.py`（S1） | PASS |
| SKILL.md の name とディレクトリ名の一致 | 同（S1b） | PASS |
| コマンド 7件に frontmatter（description 非空）が存在 | 同（S2） | PASS |
| エージェント定義に frontmatter（name / description）が存在 | 同（S3） | PASS |
| marketplace.json / plugin.json の必須フィールド（公式スキーマ準拠） | 同（S4/S5）+ `claude plugin validate .` | PASS |
| frontmatter の YAML 妥当性 | `claude plugin validate ./plugins/security-assessment --strict` | PASS |

**修正した FAIL**: 初回の `claude plugin validate --strict` で、コマンド5件（phase0〜phase4.md）とスキル1件（phase2-risk-analysis）の description に含まれる「`Step 5: `」等の ASCII コロン+スペースが YAML パースエラーを起こしていた（6件）。→ 該当 description をダブルクオートで囲み再検証で PASS。
なお、自作スクリプトの簡易 frontmatter パーサはこの YAML エラーを検出できなかったため、YAML 妥当性の判定は公式 `claude plugin validate --strict` を正とする。

## 2. ローカルインストールテスト — PASS（claude CLI で実施）

| 手順 | コマンド | 結果 |
|------|----------|------|
| 検証 | `claude plugin validate .` / `claude plugin validate ./plugins/security-assessment --strict` | Validation passed |
| ローカルマーケットプレイス追加 | `claude plugin marketplace add ./` | `Successfully added marketplace: security-assessment` |
| インストール | `claude plugin install security-assessment@security-assessment` | `Successfully installed (scope: user), Status: enabled` |
| コンポーネント確認 | `claude plugin details security-assessment` | Skills 17（コマンド7 + スキル10）、Agents 1（vendor-researcher）をすべて認識 |
| コマンド実行テスト | `claude -p "/security-assessment:status"` | コマンドが解決され、「進行中のセキュリティ審査はありません。`/security-assessment:start <サービス名>` で開始…」の期待応答を返した |
| クリーンアップ | `claude plugin uninstall` + `claude plugin marketplace remove` | 完了（テスト用の登録は削除済み） |

**発見事項**: 非対話 CLI では `claude plugin marketplace add .` がエラーになり `./` 指定が必要（対話セッション内の `/plugin marketplace add .` は公式ドキュメントどおり）。INSTALL.md に注記を追加した。

## 3. 整合性チェック — PASS

| 項目 | 方法 | 判定 |
|------|------|------|
| README のディレクトリツリーと実ツリーの一致 | `scripts/self_check.py`（C2）+ レビューエージェント | PASS |
| docs 内・README・プラグイン README の相対リンク | 同（C1） | PASS |
| Phase/Step 番号の齟齬（README・ARCHITECTURE・各スキル・コマンド間） | 同（C3）+ 整合性レビューエージェント（21ファイル精査） | PASS |
| 成果物パス規約（docs/security-review/ と memory/security-assessment/）の全スキル統一 | 同（C4） | PASS |
| state.json スキーマの一致（phase0 ↔ ARCHITECTURE ↔ phase1） | 整合性レビュー | PASS（修正後） |

**修正した指摘（整合性レビューで検出）**:
1. phase0 の Tier 別実施表で Step 4b（Tier 3）が無条件実施になっており、phase2 スキルの「カテゴリ B/C または C4 のみ」と矛盾 → 表を条件付き表記に修正
2. phase0 の state.json スキーマに `category` フィールドがなく ARCHITECTURE・phase1 と不整合 → `category: null` を追加し「Phase 1 で確定」と注記
3. USAGE の FAQ「Tier 1 でも phase2 明示実行可」が phase2 スキル・コマンドの「Tier 1 は省略」と矛盾 → スキル・コマンドに明示希望時の例外を追記し、FAQ を実挙動に合わせた
4. state.json 例示値（is_ai_agent / business_impact）が phase0・ARCHITECTURE・USAGE 間で不一致 → B1 / null に統一
5. Tier 1 × C4 の到達不能な条件表記（上書きルールで C4 は必ず Tier 2 以上） → 表記を整理
6. phase3 Step 7 のレポート構成リストの番号欠番（1→3） → 1〜6 に振り直し
7. README / ARCHITECTURE のツリールート表記（リポジトリ名 `security-assesment` とプラグイン名の綴り混在） → 実リポジトリ名に合わせ注記を追加
8. README から docs/SELF_CHECK.md へのリンク切れ → 本ファイルの作成で解消

## 4. ナレッジ品質チェック — PASS

| 項目 | 方法 | 判定 |
|------|------|------|
| 全ナレッジスキル（5件）に出典 URL と参照日（2026-07-06）がある | `scripts/self_check.py`（K1）+ ナレッジ品質レビューエージェント | PASS |
| 長文転載がない（全項目が自分の言葉での要約 + 確認観点の形式） | ナレッジ品質レビュー | PASS |
| 一次情報にアクセスできなかった項目の「未検証」明示 | 同（IPA 邦訳照合未実施、OWASP PDF 逐語照合未実施、AICPA 有償ガイド、iso.org 403 等を明示済み） | PASS |
| knowledge-risk-model: 5段階すべてに具体的判定文言、5×5 マトリクス25セル完備（NIST SP 800-30 Table I-2 と一致を照合）、4分類すべてに選択基準 | 同 | PASS |
| knowledge-llm-threats: LLM01〜10 完備、項目別 URL 全件生存確認（HTTP 200） | 同 | PASS |
| knowledge-agentic-threats: ASI01〜10 + T1〜15 完備、ATLAS 突合手順あり | 同 | PASS |
| URL 38件の実測検証（壊れた URL・プレースホルダなし） | 同 | PASS |

**修正した指摘**: CAIQ 出典がトップページ URL のみで参照日なし（knowledge-evidence-tiers）→ 具体ページ + 参照日に修正。ATLAS 統計値の参照日が曖昧 → 明記。AICPA の 301 リダイレクト URL → 正規 URL に更新。括弧の全角/半角不統一 2件 → 統一。

## 5. 模擬実行レビュー — PASS（指摘修正済み）

架空の海外製 AI 議事録サービス（会議録音・文字起こし・LLM 要約、Google Workspace SSO 連携、米国本社、無料プランは入力データを学習利用）を題材に、レビューエージェントが phase0 → phase1 のスキル指示を実際に辿り、判定表を適用して曖昧さ・欠落を検証した。

**修正した指摘（高3件・中4件・低3件）**:
1. 【高】接続方式 C1〜C4 が排他的でなく、SSO + 自動連携の併用時に Tier が一意に決まらない → 「複数該当時は最高区分を採用」を明記し、C3（読み取り・記録中心の自動連携）と C4（人の逐次承認なしの書き込み・操作）の境界を定義
2. 【高】カテゴリ B と C の境界（「自律動作」）が未定義で、議事録ボットが B/C どちらにも判定できた → 自律動作を「人の逐次承認なしの書き込み・操作系アクション」と定義し、C4 の境界と一致させた（読み取り・記録・要約のみは B）
3. 【高】Step 1 でカテゴリ C と判明したのに Phase 0 の接続方式が C4 でない場合の差し戻し指示がない → Step 0a への再判定手順を追加
4. 【中】D1 と D2 の例が議事録系ツールで衝突し判定基準（上限か主用途か）が未定義 → 「投入され得る最も機微なデータで判定」を明記し例を修正
5. 【中】完了条件に state.json の next_step 等の更新が明示されず、/status の再開が壊れ得る → 完了条件に全該当フィールドの更新を明記
6. 【中】state.json スキーマの category 欠落と例示値の内部矛盾 → 修正（整合性チェック 2・4 と同一）
7. 【中】Step 2 の要件4軸に録音同意・越境移転・DPA・学習利用の契約的禁止など法令・契約観点がない → 組織軸・データ軸の例に追記（README の4軸構成は維持）
8. 【低】Tier 1 × C4 のデッドルール、journal フォーマットの参照不能（phase1 単独実行時）、SELF_CHECK.md リンク切れ → いずれも修正

修正後、判定表の再適用で「D1 × C3 × B1 → 合計7点 → 上書きルール1（D1∧C3）で Tier 3」と一意に決まることを確認した。

## 最終再チェック（全修正後）

| 検証 | 結果 |
|------|------|
| `python3 scripts/self_check.py` | 全項目 PASS（105チェック） |
| `claude plugin validate .` | Validation passed |
| `claude plugin validate ./plugins/security-assessment --strict` | Validation passed |

## 既知の制約（FAIL ではないが記録する）

- 自作スクリプトの frontmatter パーサは簡易実装であり、YAML の厳密検証は `claude plugin validate --strict` に委ねる
- ナレッジスキルの一部原典（OWASP 配布 PDF 本文、AICPA 有償ガイド、iso.org 規格ページ、ISMAP ポータル HTML）は機械アクセス不可のため、代替一次資料で確認し各スキルに「未検証事項」として明示している
