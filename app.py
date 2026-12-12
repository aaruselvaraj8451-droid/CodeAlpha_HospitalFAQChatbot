
from flask import Flask, request, jsonify, send_from_directory
from chatbot import HospitalChatbot

app = Flask(__name__)

# Initialize the AI chatbot
bot = HospitalChatbot()


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")


@app.route("/script.js")
def javascript():
    return send_from_directory(".", "script.js")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        user_message = data.get("message", "")

        result = bot.get_response(user_message)

        return jsonify(result)

    except Exception as e:
        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
