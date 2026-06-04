# English AI Chat

英会話練習用の Streamlit チャットアプリです。GPT-4o-mini で英語会話・添削・和訳を行います。

## 機能

- 16 トピック、AI ロール（Teacher / Friend など）
- CEFR（A1–C2）に応じた語彙・添削の厳しさ
- 返答の長さ（Short / Medium / Long）
- 送信前の英語添削、Continue 後の会話、和訳ボタン

## ローカル開発

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

`.env` に API キーを設定します。

```
OPENAI_API_KEY=sk-...
```

```bash
streamlit run app.py
```

ローカルで `st.secrets` を使う場合は、`.streamlit/secrets.toml.example` を `.streamlit/secrets.toml` にコピーして同じキーを設定してください。

## Streamlit Community Cloud で公開

### 前提

- [GitHub](https://github.com/) アカウント
- [Streamlit Community Cloud](https://share.streamlit.io/) に GitHub を連携
- OpenAI API キー（課金・利用上限に注意）

### 1. GitHub にリポジトリを作る

プロジェクト直下で（`.env` はコミットしないこと）:

```bash
git init
git add app.py config.py openai_client.py requirements.txt README.md .env.example .gitignore .python-version .streamlit/
git commit -m "Prepare English AI Chat for Streamlit Cloud"
git branch -M main
git remote add origin https://github.com/<YOUR_USER>/<YOUR_REPO>.git
git push -u origin main
```

### 2. Community Cloud でデプロイ

1. [share.streamlit.io](https://share.streamlit.io/) を開く
2. **Create app** → リポジトリ・ブランチ（`main`）を選択
3. **Main file path**: `app.py`
4. **Deploy** を押す（初回はビルドに数分かかることがあります）

### 3. Secrets を設定

デプロイ後、またはデプロイ前の設定画面で:

1. アプリの **Settings** → **Secrets**
2. 次を貼り付け（実際のキーに置き換え）:

```toml
OPENAI_API_KEY = "sk-..."
```

3. **Save** → **Reboot app**（または自動再起動）

Cloud 上では `.env` は読まれません。必ず Secrets に `OPENAI_API_KEY` を登録してください。

### デプロイ時のファイル構成

| ファイル | 用途 |
|----------|------|
| `app.py` | エントリ（Cloud の Main file） |
| `requirements.txt` | Python パッケージ |
| `.python-version` | Python 3.11（任意だが推奨） |

### 公開時の注意

- **誰でも URL にアクセスできる**と、あなたの API キー経由で OpenAI が利用されます（キー自体はブラウザに出ませんが、利用料は発生します）。
- 個人用・限定公開が必要な場合は、Streamlit の認証機能や別ホストでの制限を検討してください。
- リポジトリを **Public** にする必要がある場合があります（無料プランの一般的な運用）。

### トラブルシュート

| 症状 | 対処 |
|------|------|
| `OPENAI_API_KEY is not set` | Secrets の TOML 形式・キー名を確認し、アプリを再起動 |
| ビルド失敗 | `requirements.txt` のパッケージ名・バージョンを確認 |
| Module not found | リポジトリルートに `app.py` があるか、Main file path が `app.py` か確認 |

## 設定の変更

トピック・ロール・プロンプトは `config.py` を編集してください。
