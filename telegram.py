from telegram.ext import Updater, CallbackQueryHandler
import requests

TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
BACKEND = "http://138.1.56.89:5000"

def on_button(update, context):
    data = update.callback_query.data   # approve|session_id
    action, session_id = data.split("|")
    print(f"[Telegram] Button pressed: {action} for session {session_id}")

    try:
        r = requests.post(
            f"{BACKEND}/decision",
            json={"action": action, "session_id": session_id}
        )
        print(f"[Backend] Response: {r.status_code} {r.text}")
    except Exception as e:
        print(f"[Error] Could not reach backend: {e}")

    update.callback_query.answer(f"{action.title()} recorded")

up = Updater(TOKEN, use_context=True)
up.dispatcher.add_handler(CallbackQueryHandler(on_button))

print("[Telegram] Bot started...")
up.start_polling()
up.idle()
