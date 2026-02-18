"""Google Spreadsheet 疎通確認スクリプト

使い方:
  1. サービスアカウントのJSONキーファイルを credentials.json として配置
  2. 対象スプレッドシートをサービスアカウントのメールアドレスに共有
  3. 実行: python check_spreadsheet.py <スプレッドシートID>

スプレッドシートIDはURLの /d/ と /edit の間の文字列:
  https://docs.google.com/spreadsheets/d/<ここがID>/edit
"""

import sys

import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets.readonly",
]
CREDENTIALS_FILE = "credentials.json"


def main():
    if len(sys.argv) < 2:
        print("使い方: python check_spreadsheet.py <スプレッドシートID>")
        sys.exit(1)

    spreadsheet_id = sys.argv[1]

    credentials = Credentials.from_service_account_file(
        CREDENTIALS_FILE, scopes=SCOPES
    )
    gc = gspread.authorize(credentials)

    spreadsheet = gc.open_by_key(spreadsheet_id)
    print(f"スプレッドシート名: {spreadsheet.title}")
    print(f"シート数: {len(spreadsheet.worksheets())}")

    sheet = spreadsheet.sheet1
    print(f"\n--- 先頭シート: {sheet.title} ---")
    print(f"行数: {sheet.row_count}, 列数: {sheet.col_count}")

    rows = sheet.get_all_values()
    preview_count = min(5, len(rows))
    print(f"\n先頭 {preview_count} 行:")
    for i, row in enumerate(rows[:preview_count]):
        print(f"  行{i + 1}: {row}")

    print("\nスプレッドシートの疎通確認できました")


if __name__ == "__main__":
    main()
