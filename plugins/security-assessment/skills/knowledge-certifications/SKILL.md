---
name: knowledge-certifications
description: 第三者認証・自己評価制度（SOC 2 Type I/II、ISMS/ISO 27001・27017、ISMAP、CAIQ/CSA STAR）のリファレンス。Step 2 で「認証でカバー済みにできる範囲」と「個別確認が必要な範囲」を切り分けるとき、SOC 2 報告書の読みどころを確認するとき、ベンダーの認証の証拠力を判定するときに参照する。
---

# 第三者認証・自己評価制度の読み方

Step 2（要件・基準の明確化）の切り分け表では、各制度で**何を確認済みにできて、何ができないか**を正しく区別する。「認証あり = 全部安全」でも「自己申告 = 無価値」でもない。参照日: 2026-07-06。

## SOC 2（AICPA）

CPA（公認会計士）がサービス組織の統制について保証報告書を提供する枠組み。Trust Services Criteria（Security / Availability / Processing Integrity / Confidentiality / Privacy の5カテゴリ）のうち、**ベンダーが選択したカテゴリのみ**が対象になる。

### Type I と Type II の違い

| | Type I | Type II |
|---|--------|---------|
| 評価対象時点 | 特定時点（as of date） | 一定期間（通常6〜12か月） |
| 評価内容 | システム記述の適正性と統制の**設計**の適切性 | 設計に加えて統制の**運用有効性**（監査人による統制テストとその結果を含む） |
| 審査での扱い | 設計時点の保証のみ。運用の実効性は別途確認が必要 | 期間中の運用実績まで独立監査で保証された最も強い E1 証拠 |

### 報告書の読みどころ（入手できた場合に必ず確認する4点）

1. **監査人の意見（opinion）**: 無限定（unqualified）か、限定付き・否定的意見か
2. **例外事項（exceptions / deviations）**: Type II の統制テスト結果に記載される逸脱。例外の内容が自組織の利用形態に影響するかを個別に評価する。対象期間後をカバーするブリッジレターの有無も確認する
3. **CUEC（Complementary User Entity Controls / 補完的利用者統制）**: 「利用者側がこれを実施しないと統制目的が達成されない」前提統制の一覧。**自組織が CUEC を実装しているかの確認は審査側の責務**（Step 5 の対策候補になる）
4. **サブサービス組織の扱い**: carve-out 方式（再委託先の統制は検証範囲外）か inclusive 方式か。carve-out の場合、**除外された再委託先（例: 基盤 IaaS）はこの報告書では保証されない**

出典: AICPA — SOC Suite of Services https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services 、SOC 2 Report Walkthrough https://www.aicpa-cima.com/cpe-learning/webcast/soc-2-report-walkthrough 、Trust Services Criteria https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
（注: Type I/II の定義原文は有償の AICPA ガイド本体にあり未検証。上記は AICPA 公開リソースの構成説明に基づく要約）

## ISMS（ISO/IEC 27001）と ISO/IEC 27017

- ISO/IEC 27001 は情報セキュリティマネジメントシステム（ISMS）の**要求事項**規格（最新版 2022）。認証は「リスクを管理する仕組み」の適合性を保証するもので、**個別の技術対策の強度を直接保証しない**
- **必ず確認する2点**: (1) **認証スコープ** — 対象組織・拠点・サービスが審査対象サービスを含むか。(2) **適用宣言書（SoA）** — 採用した管理策と適用除外の一覧。ISMS-AC も安易な適用除外の問題を指摘しており、スコープと SoA を見ずに「27001 取得済みだから OK」とはできない
- **ISO/IEC 27017**: クラウドサービス固有の管理策ガイドライン。日本では ISMS 認証を前提とした「ISMS クラウドセキュリティ認証」（JIP-ISMS517）というアドオン認証として運用される。クラウド提供者としての固有管理策の実施を確認できる

出典: ISMS-AC（情報マネジメントシステム認定センター） https://isms.jp/isms.html 、ISMS クラウドセキュリティ認証 https://isms.jp/isms-cls.html 、JIP-ISMS517 https://isms.jp/doc/JIP-ISMS517-10.pdf
（注: iso.org の規格ページ本文は HTTP 403 のため未検証。要旨は ISMS-AC 公開資料で確認）

## ISMAP

- 政府情報システムのためのセキュリティ評価制度（令和2年6月開始。NISC・デジタル庁・総務省・経産省所管）。政府機関等は原則として **ISMAP クラウドサービスリスト**に登録されたサービスから調達する
- 登録には、政府の管理基準（ガバナンス / マネジメント / 管理策基準）に対する**登録監査機関の外部監査**が必要 — 民間の審査でも「国の基準で外部監査済み」という強い E1 証拠として扱える
- **リストの確認方法**: https://www.ismap.go.jp/csm?id=cloud_service_list （ISMAP-LIU は https://www.ismap.go.jp/csm?id=cloud_service_list_liu ）。**サービス単位の登録**なので、ベンダー名でなく対象サービス・登録範囲まで確認する
- **ISMAP-LIU の注意**: Low-Impact Use 向けの縮小版で、管理策基準の大部分は外部監査でなく CSP の内部監査ベース。通常 ISMAP と同等の保証とはみなさない

出典: ISMAP ポータル https://www.ismap.go.jp/ 、公式資料「ISMAP-LIU について」（令和7年4月1日） https://www.ismap.go.jp/csm/sys_attachment.do?sys_id=ac59df2983e86a10aa68c6a8beaad387
（注: ポータルの HTML ページは JS レンダリングのため機械取得不可。制度内容は公式 PDF で確認済み）

## CAIQ / CSA STAR

- **CAIQ**（Consensus Assessments Initiative Questionnaire）は CSA の Cloud Controls Matrix（CCM）に対応した質問票（v4 は 261 問）への**ベンダー自己評価**。CSA 自身が「認証ではなく自己評価」と明言している — **審査では必ず `[E2]`（自己申告）として扱い、`[E1]` に格上げしない**
- **STAR Level 1** = CAIQ 自己評価の STAR Registry への公開（透明性の確保。監査保証なし）。**STAR Level 2** = ISO 27001 / SOC 2 と組み合わせた第三者認証・保証（STAR Certification / Attestation）で、こちらは E1 相当
- **STAR Registry の確認方法**: https://cloudsecurityalliance.org/star/registry でベンダー名検索し、提出物の種別（CAIQ = Level 1 か、認証 = Level 2 か）を必ず区別する
- CAIQ の価値: 監査保証はないが、CCM の管理策ごとの実装状況と責任分担（SSRM）が体系的に記載されるため、**Step 2 の要件との突合表・ヒアリング項目の絞り込みに使える**

出典: CSA — What is CAIQ https://cloudsecurityalliance.org/blog/2021/09/01/what-is-caiq 、CAIQ v4 https://cloudsecurityalliance.org/blog/2021/06/07/caiq-v4-released-changes-from-v3-1-to-v4 、STAR https://cloudsecurityalliance.org/star

## 「確認済みにできる範囲」早見表（Step 2 切り分け表で使用）

| 制度 | 確認済みにできる範囲 | 確認済みにできない範囲（個別確認が必要） |
|------|---------------------|------------------------------------------|
| SOC 2 Type I | 特定時点の統制の設計の適切性 | 期間を通じた運用有効性、carve-out された再委託先、CUEC の自社側実装 |
| SOC 2 Type II | 対象期間の統制の運用有効性（例外事項含む） | 対象期間外（ブリッジレターで補完）、carve-out 部分、CUEC、選択されなかった TSC カテゴリ |
| ISMS（27001 / 27017） | スコープ内で ISMS が規格要求を満たし運用されていること | 個別の技術対策の強度、スコープ外の組織・サービス、SoA で適用除外された管理策 |
| ISMAP | 政府管理基準への準拠（登録監査機関の外部監査済み） | 個別案件固有の要件への適合。ISMAP-LIU は外部監査範囲が縮小されている点 |
| CAIQ / STAR Level 1 | 自己申告の実装状況・責任分担が公開されていること（透明性のみ） | 申告内容の真実性・有効性（第三者検証なし）。裏付けには STAR Level 2 か監査報告書が必要 |

## 未検証事項

- AICPA 有償ガイド本体（Type I/II 定義の原文）、iso.org 規格ページ本文（HTTP 403）、ISMAP ポータルの HTML ページ本文（JS レンダリング）は直接確認できていない。いずれも上記の代替一次資料（AICPA 公開ページ、ISMS-AC、ISMAP 公式 PDF）で内容を確認した
