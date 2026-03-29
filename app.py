import os
import json
import ssl
import urllib.request
from flask import Flask, request, jsonify, render_template, session
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "super-secret-123")

API_KEY = os.environ.get("OPENAI_API_KEY")
BASE_URL = os.environ.get("OPENAI_BASE_URL", "https://kurim.ithope.eu/v1")
PORT = int(os.environ.get("PORT", 5000))

SYSTEM_PROMPT = "Jsi sokratovský učitel. Nikdy nedávej přímé odpovědi. Místo toho odpověz otázkou, která uživatele navede k řešení."

@app.route("/")
def index():
    session["messages"] = [{"role": "system", "content": SYSTEM_PROMPT}]
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "")
    if "messages" not in session:
        session["messages"] = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    messages = session["messages"]
    messages.append({"role": "user", "content": user_input})
    if len(messages) > 11: messages = [messages[0]] + messages[-10:]

    ctx = ssl._create_unverified_context()
    payload = {"model": "gemma3:27b", "messages": messages}
    
    try:
        req = urllib.request.Request(
            f"{BASE_URL}/chat/completions",
            data=json.dumps(payload).encode(),
            headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, context=ctx) as resp:
            result = json.loads(resp.read())
            ai_reply = result["choices"][0]["message"]["content"]
            messages.append({"role": "assistant", "content": ai_reply})
            session["messages"] = messages
            return jsonify({"reply": ai_reply})
    except Exception as e:
        return jsonify({"reply": f"Chyba: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
