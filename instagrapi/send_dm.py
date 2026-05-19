import os
import time
from instagrapi import Client
from instagrapi.mixins.challenge import ChallengeChoice

# ===== アカウント情報をここに入力 =====
MY_USERNAME = "fint_cococre3"
MY_PASSWORD = "G9v$kR3z!Tq2B@xL"

# 送信先ユーザー名リスト（複数指定可）
TARGET_USERNAMES = [
    "fint_cococre2",
    # "アカウント3",
    # "アカウント4",
]

# 送信するメッセージ内容
MESSAGE = "自動発信のテストメッセージです。"

# 送信間隔（秒）　300秒 = 5分
INTERVAL_SECONDS = 300
# =====================================


def challenge_code_handler(_username, choice):
    if choice == ChallengeChoice.SMS:
        code = input("SMSに届いた6桁の認証コードを入力してください：").strip()
        return code
    elif choice == ChallengeChoice.EMAIL:
        code = input("メールに届いた6桁の認証コードを入力してください：").strip()
        return code
    return False


cl = Client()
cl.challenge_code_handler = challenge_code_handler

if os.path.exists("session.json"):
    cl.load_settings("session.json")
cl.login(MY_USERNAME, MY_PASSWORD)
cl.dump_settings("session.json")

# 送信先のユーザーIDを取得
target_ids = []
for username in TARGET_USERNAMES:
    uid = cl.user_id_from_username(username)
    target_ids.append(uid)
    print(f"ユーザーを確認しました：{username} (ID: {uid})")

print(f"\n送信開始　合計 {len(target_ids)} 件　送信間隔 {INTERVAL_SECONDS // 60} 分\n")

for i, uid in enumerate(target_ids):
    result = cl.direct_send(MESSAGE, user_ids=[uid])
    print(f"[{i+1}/{len(target_ids)}] 送信完了 → {TARGET_USERNAMES[i]}（メッセージID：{result.id}）")

    if i < len(target_ids) - 1:
        print(f"　{INTERVAL_SECONDS // 60} 分後に次の送信を開始します...")
        time.sleep(INTERVAL_SECONDS)

print("\nすべての送信が完了しました。")
