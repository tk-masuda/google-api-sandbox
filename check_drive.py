"""Google Drive 疎通確認スクリプト

使い方:
  1. サービスアカウントのJSONキーファイルを credentials.json として配置
  2. 対象フォルダをサービスアカウントのメールアドレスに共有
  3. 実行: python check_drive.py <フォルダID>

フォルダIDはURLの /folders/ の後の文字列:
  https://drive.google.com/drive/folders/<ここがID>
"""

import sys

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/drive.readonly",
]
CREDENTIALS_FILE = "credentials.json"


def main():
    if len(sys.argv) < 2:
        print("使い方: python check_drive.py <フォルダID>")
        sys.exit(1)

    folder_id = sys.argv[1]

    credentials = Credentials.from_service_account_file(
        CREDENTIALS_FILE, scopes=SCOPES
    )
    service = build("drive", "v3", credentials=credentials)

    folder = service.files().get(fileId=folder_id, fields="name").execute()
    print(f"フォルダ名: {folder['name']}")

    results = (
        service.files()
        .list(
            q=f"'{folder_id}' in parents and trashed = false",
            fields="files(name, mimeType, modifiedTime)",
            orderBy="name",
            pageSize=50,
        )
        .execute()
    )

    files = results.get("files", [])
    print(f"ファイル数: {len(files)}")
    print("\n--- ファイル一覧 ---")
    for f in files:
        kind = "フォルダ" if f["mimeType"] == "application/vnd.google-apps.folder" else "ファイル"
        print(f"  [{kind}] {f['name']}  (更新: {f['modifiedTime']})")

    print("\nGoogle Driveの疎通確認できました")


if __name__ == "__main__":
    main()
