from flask import Flask, request
import requests
import os

TOKEN = "HDIGE0CFXQGSSYZEREYVSBNKYZDOHNGTUJWYENZBDQKOZYKXXBSXPMOGMLCWLUPB"
API_URL = f"https://botapi.rubika.ir/v1/{TOKEN}/"

app = Flask(__name__)

@app.route('/', methods=['POST'])
def webhook():
    data = request.json
    
    if "message" in data:
        chat_id = data["message"]["chat_id"]
        text = data["message"].get("text", "")

        if text == "/start":
            requests.post(API_URL + "sendMessage", json={
                "chat_id": chat_id,
                "text": "ربات مدیریت فعال شد 😎"
            })

    return "ok"

@app.route('/')
def home():
    return "Bot is running!"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000)