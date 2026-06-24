import requests
import time
TOKEN = "8359611337:AAFDro-RBfANK7R-sbxvVplPBHQSJaZOLsU"
URL = f"https://api.telegram.org/bot{TOKEN}"
offset = 0
def get_updates():
    global offset
    try:
        r = requests.get(URL + f"/getUpdates?offset={offset}", timeout=10)
        return r.json()
    except:
        return {}
def send_message(chat_id, text):
    try:
        requests.get(URL + "/sendMessage", params={
            "chat_id": chat_id,
            "text": text
        }, timeout=10)
    except:
        pass
def ask_ai(text):
    try:
        r = requests.post(
            "https://api-inference.huggingface.co/models/facebook/blenderbot-400M-distill",
            json={"inputs": text},
            timeout=20
        )
        data = r.json()
        if isinstance(data, list) and len(data) > 0:
            return data[0].get("generated_text", "ما قدرت أرد الآن")
        return "AI error"
    except:
        return "في مشكلة في الذكاء الاصطناعي"
while True:
    try:
        data = get_updates()
        for result in data.get("result", []):
            offset = result["update_id"] + 1
            message = result.get("message", {})
            chat_id = message.get("chat", {}).get("id")
            text = message.get("text", "")
            if not chat_id or not text:
                continue
            reply = ask_ai(text)
            send_message(chat_id, reply)
            time.sleep(0.5)
    except Exception as e:
        print("Error:", e)
        time.sleep(2)
