import os
import time
from instagrapi import Client
from instagrapi.mixins.challenge import ChallengeChoice

# ===== アカウント情報をここに入力 =====
MY_USERNAME = "fint_cococre3"
MY_PASSWORD = "G9v$kR3z!Tq2B@xL"

# 送信するメッセージ内容
MESSAGE = "自動発信のテストメッセージです。"

# 送信先ユーザー名が書かれたファイル（1行1アカウント、空行は無視）
TARGETS_FILE = "targets.txt"

# 送信間隔（秒）　300秒 = 5分
INTERVAL_SECONDS = 300

# 対話履歴がある相手には送信しない場合は True、送る場合は False
SKIP_IF_HAS_HISTORY = True
# =====================================


def challenge_code_handler(_username, choice):
    if choice == ChallengeChoice.SMS:
        code = input("SMSに届いた6桁の認証コードを入力してください：").strip()
        return code
    elif choice == ChallengeChoice.EMAIL:
        code = input("メールに届いた6桁の認証コードを入力してください：").strip()
        return code
    return False


def has_conversation_history(cl: Client, uid: int) -> bool:
    """指定ユーザーとの対話履歴が存在するか確認する"""
    try:
        result = cl.direct_thread_by_participants([uid])
        thread = result.get("thread")
        if not thread:
            return False
        # スレッドがあってもメッセージが1件以上あれば「履歴あり」と判定
        messages = thread.get("items", [])
        return len(messages) > 0
    except Exception:
        return False


def load_targets(filepath: str) -> list[str]:
    """ファイルからユーザー名リストを読み込む（空行は無視）"""
    if not os.path.exists(filepath):
        print(f"エラー：{filepath} が見つかりません。")
        exit(1)
    with open(filepath, "r", encoding="utf-8") as f:
        usernames = [line.strip() for line in f if line.strip()]
    return usernames


# ログイン
cl = Client()
cl.challenge_code_handler = challenge_code_handler

if os.path.exists("session.json"):
    cl.load_settings("session.json")
cl.login(MY_USERNAME, MY_PASSWORD)
cl.dump_settings("session.json")

# 送信先リストを読み込む
targets = load_targets(TARGETS_FILE)
if not targets:
    print(f"{TARGETS_FILE} にユーザー名が1件も見つかりませんでした。")
    exit(1)

print(f"\n送信先：{len(targets)} 件　送信間隔：{INTERVAL_SECONDS // 60} 分")
print(f"対話履歴チェック：{'有効（履歴ありはスキップ）' if SKIP_IF_HAS_HISTORY else '無効（全員に送信）'}\n")

sent_count = 0
skip_count = 0
fail_count = 0

for i, username in enumerate(targets):
    try:
        uid = cl.user_id_from_username(username)

        if SKIP_IF_HAS_HISTORY:
            print(f"[{i+1}/{len(targets)}] {username} の対話履歴を確認中...")
            if has_conversation_history(cl, uid):
                print(f"[{i+1}/{len(targets)}] スキップ → {username}（対話履歴あり）")
                skip_count += 1
                continue

        result = cl.direct_send(MESSAGE, user_ids=[uid])
        print(f"[{i+1}/{len(targets)}] 送信完了 → {username}")
        sent_count += 1

    except Exception as e:
        print(f"[{i+1}/{len(targets)}] 送信失敗 → {username}　理由：{e}")
        fail_count += 1

    if i < len(targets) - 1:
        print(f"　{INTERVAL_SECONDS // 60} 分後に次の処理を開始します...\n")
        time.sleep(INTERVAL_SECONDS)

print(f"\n完了　送信：{sent_count} 件　スキップ：{skip_count} 件　失敗：{fail_count} 件")
