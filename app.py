from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")
    if "hi" in message.lower():
        reply = "Hello! I'm your chatbot."
    elif "time" in message.lower():
        reply = f"The time is {datetime.now()}"
    else:
        reply = f"You said: {message}"
    return jsonify({"reply": reply})

@app.route("/healthz")
def healthz():
    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
