import os

from flask import Flask, jsonify, render_template, request
from openai import OpenAI

from app.service import handle_message  # governance layer (PII, human review, audit log)

app = Flask(__name__)

client = OpenAI()


def ai_bot_response(prompt):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=100,
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def get_response():
    data = request.json or {}
    user_input = (data.get("user_input") or "").strip()
    if not user_input:
        return jsonify({"response": "Please enter a message.", "status": "EMPTY"}), 400
    # Governance: mask PII -> human review check -> AI -> audit log
    result = handle_message(user_input, generate=ai_bot_response)
    return jsonify({"response": result["reply"], "status": result["status"]})


if __name__ == "__main__":
    app.run(debug=True, port=int(os.getenv("HTTP_PORT", 5000)))
