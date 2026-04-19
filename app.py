from flask import Flask, request, jsonify, send_from_directory
import requests

app = Flask(__name__)

API_KEY = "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"

# 👇 عرض الصفحة
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "user", "content": user_message}
            ]
        }
    )

    reply = response.json()["choices"][0]["message"]["content"]

    return jsonify({"reply": reply})

from flask_cors import CORS
CORS(app)


app.run(host="0.0.0.0", port=10000)