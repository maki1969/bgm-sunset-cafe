"""SUNSET CAFE チャンネル用 OAuth 再認証スクリプト（チャンネル選択強制）"""
import os, sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent / '.venv/Lib/site-packages'))
os.environ['PYTHONUTF8'] = '1'

from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/youtube",
    "https://www.googleapis.com/auth/youtube.force-ssl",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
    "https://www.googleapis.com/auth/yt-analytics-monetary.readonly",
]

CLIENT_SECRETS = Path(__file__).parent / "auth" / "client_secrets.json"
TOKEN_PATH = Path(__file__).parent / "auth" / "token.json"

print("=" * 60)
print("SUNSET CAFE チャンネル OAuth 認証")
print("=" * 60)
print()
print("ブラウザでチャンネル選択画面が開きます。")
print("→ 必ず「SUNSET CAFE」を選択してください")
print("→ groove punch や個人アカウントは選ばないでください")
print()

flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRETS), SCOPES)

# prompt='select_account consent' でアカウント/チャンネル選択を強制表示
credentials = flow.run_local_server(
    port=0,
    prompt='select_account consent'
)

# token.json に保存
TOKEN_PATH.write_text(credentials.to_json(), encoding='utf-8')
print(f"💾 token.json 保存: {TOKEN_PATH}")

# 認証チャンネルを確認
yt = build('youtube', 'v3', credentials=credentials)
res = yt.channels().list(part='snippet', mine=True).execute()
if res.get('items'):
    ch = res['items'][0]
    print()
    print(f"✅ 認証チャンネル: {ch['snippet']['title']}")
    print(f"   チャンネルID: {ch['id']}")
    if ch['id'] == 'UCQAg__tODW5F4iIm1-m7arQ':
        print("   ✅ SUNSET CAFE チャンネルが正しく認証されました！")
    else:
        print("   ⚠️  SUNSET CAFE ではありません。")
        print("   期待ID: UCQAg__tODW5F4iIm1-m7arQ")
        print("   ブラウザで「SUNSET CAFE」を選んで再実行してください。")
