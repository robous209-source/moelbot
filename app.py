from flask import Flask, request
import requests

app = Flask(__name__)

BOT_TOKEN = "8885482965:AAEILqu95mtSpvmUbGuaCW5YX8oIp6M6ULE"

CHAT_IDS = [
    "7674016485",
    "7556407399"
]

@app.route("/")
def home():
    return "MoelBot Aktif"

@app.route("/upload", methods=["POST"])
def upload():
    photo = request.files["photo"]

    url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"

    files = {
        "photo": photo
    }

    data = {
        "chat_id": CHAT_ID,
        "caption": "Foto dari iPhone"
    }

    response = requests.post(url, files=files, data=data)

    print(response.text)  # lihat hasil Telegram

    return response.text

    if "photo" not in request.files:
        return {
            "ok": False,
            "message": "Field 'photo' tidak ditemukan"
        }, 400

    photo = request.files["photo"]

    for chat_id in CHAT_IDS:

        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto",
            data={
                "chat_id": chat_id,
                "caption": "Hai MoelBot Disini!, Foto ini diambil dari iPhone MoalMoel (IOS 26.5.2)"
            },
            files={
                "photo": (
                    photo.filename,
                    photo.stream,
                    photo.mimetype
                )
            }
        )

        # supaya file bisa dikirim lagi ke chat berikutnya
        photo.stream.seek(0)

    return {"ok": True}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)