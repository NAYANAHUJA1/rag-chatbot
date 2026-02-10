import os
from flask import Flask, render_template, request
from chatbot import chat

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    user_message = ""
    bot_response = ""

    if request.method == "POST":
        user_message = request.form.get("message")
        bot_response = chat(user_message)

    return render_template(
        "chat.html",
        user_message=user_message,
        bot_response=bot_response
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
