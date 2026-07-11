from flask import Flask, request
import requests

app = Flask(__name__)

BOT_TOKEN = "8885482965:AAFkoJIqBu3enwaaMGo0YGqmsi6J0TFwo2M"

CHAT_IDS = [
    "7674016485",
    "7556407399"
]

@app.route("/")
def home():
    return "MoelBot Aktif"

@app.route("/upload", methods=["POST"])
def upload():

    if "photo" not in request.files:
        return {
            "ok": False,
            "message": "Field photo tidak ditemukan"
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

        photo.stream.seek(0)

    return {"ok": True}