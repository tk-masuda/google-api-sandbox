# google-api-sandbox

Google Spreadsheet操作やGoogle Drive参照など、Google API連携の実験・接続確認用リポジトリ。

## 技術スタック

- Python
- Google Sheets API
- Google Drive API

## セットアップ

### 1. ライブラリのインストール

```bash
pip3 install -r requirements.txt
```

### 2. 認証情報の配置

GCPでサービスアカウントを作成し、JSONキーファイルをプロジェクトルートに `credentials.json` として配置する。

```
google-api-sandbox/
├── credentials.json          ← ここに配置
├── check_python.py
├── check_spreadsheet.py
├── check_drive.py
└── ...
```

> `credentials.json` は `.gitignore` に含まれているため、GitHubにはpushされない。

### 3. スプレッドシート/Driveフォルダの共有

対象のスプレッドシートやDriveフォルダを、サービスアカウントのメールアドレス（`xxx@xxx.iam.gserviceaccount.com`）に共有する。

## 使い方

> **Windows環境の場合:** `python3` / `pip3` は `python` / `pip` に読み替えてください。

### Python動作確認

```bash
python3 check_python.py
```

### Spreadsheet疎通確認

```bash
python3 check_spreadsheet.py <スプレッドシートID>
```

スプレッドシートIDはURLの `/d/` と `/edit` の間の文字列:
`https://docs.google.com/spreadsheets/d/<ここがID>/edit`

### Google Drive疎通確認

```bash
python3 check_drive.py <フォルダID>
```

フォルダIDはURLの `/folders/` の後の文字列:
`https://drive.google.com/drive/folders/<ここがID>`
