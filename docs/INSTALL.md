# インストール手順

`security-assessment` プラグインを Claude Code / Claude Cowork に導入する手順。

## 前提条件

- Claude Code v2.x がインストールされていること（動作確認バージョン: 2.1.201）
- Git 経由で追加する場合は GitHub にアクセスできること

## 方法1: Git（GitHub）経由で追加する

Claude Code の対話セッション内で実行する:

```text
/plugin marketplace add ishibashi-futos/security-assessment
/plugin install security-assessment@security-assessment
```

- 1行目がこのリポジトリをマーケットプレイスとして登録し、2行目がプラグインをインストールする（`<プラグイン名>@<マーケットプレイス名>` の形式。本リポジトリはどちらも `security-assessment`）
- 特定ブランチ・タグを使う場合は `ishibashi-futos/security-assessment@<ref>` を指定する

## 方法2: ローカルディレクトリから追加する

リポジトリをクローン済みの場合、リポジトリルートで Claude Code を起動して:

```text
/plugin marketplace add .
/plugin install security-assessment@security-assessment
```

リポジトリ外から追加する場合はパスを指定する:

```text
/plugin marketplace add /path/to/security-assessment
```

非対話 CLI から追加する場合は、パスを `./` 始まりまたは絶対パスで指定する（`claude plugin marketplace add .` はエラーになる。`./` なら可）:

```bash
claude plugin marketplace add ./
claude plugin install security-assessment@security-assessment
```

### 開発中の一時テスト（インストール不要）

```bash
claude --plugin-dir ./plugins/security-assessment
```

このセッション中だけプラグインが読み込まれる。スキルやコマンドを編集した後は `/reload-plugins` で再読込できる。

## インストール後の動作確認

1. **コマンドが現れることを確認**: セッションで `/security-assessment:` まで入力し、補完候補に以下の7コマンドが表示されること
   - `/security-assessment:start`
   - `/security-assessment:status`
   - `/security-assessment:phase0` 〜 `/security-assessment:phase4`
2. **プラグインの状態確認**: `/plugin` を実行し、`security-assessment` が Installed / Enabled であること
3. **簡単な実行テスト**: `/security-assessment:status` を実行し、「進行中の審査はありません」の案内が返ること（初回はこれが正常応答）

### CLI での検証（任意）

```bash
# マーケットプレイス・プラグイン構造のスキーマ検証
claude plugin validate .

# 非対話でのインストール状態確認
claude plugin list
```

## 更新とアンインストール

```text
/plugin marketplace update security-assessment   # カタログと本体の更新
/plugin uninstall security-assessment            # アンインストール
```

## トラブルシューティング

- **コマンドが補完に出ない**: `/plugin` でプラグインが Enabled か確認し、`/reload-plugins` を実行する
- **`marketplace add` が失敗する**: パスにリポジトリルート（`.claude-plugin/marketplace.json` があるディレクトリ）を指定しているか確認する
- **スキルが自動発動しない**: `/security-assessment:phase0` のように明示的にコマンドで起動できる。自動発動はユーザーの依頼文と各スキルの description のマッチングに依存する

次: 使い方は [USAGE.md](USAGE.md)、構成の詳細は [ARCHITECTURE.md](ARCHITECTURE.md) を参照。
