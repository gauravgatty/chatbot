from flask import Flask, request, jsonify, render_template
import json
import re

app = Flask(__name__)

with open("responses.json", encoding="utf-8") as file:
    data = json.load(file)

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

def chatbot_response(user_input):
    user_input_clean = clean_text(user_input)

    best_intent = None
    max_score = 0

    for intent in data:
        score = 0
        for pattern in data[intent]["patterns"]:
            if pattern in user_input_clean:
                score += 1

        if score > max_score:
            max_score = score
            best_intent = intent

    if best_intent:
        return data[best_intent]["response"]

    return "I'm still learning. Try asking differently."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "")
    response = chatbot_response(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)