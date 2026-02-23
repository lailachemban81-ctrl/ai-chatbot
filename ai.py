from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def simple_ai_response(user_message):
    user_message = user_message.lower()

    if "hello" in user_message:
        return "Hi there! 👋"
    elif "how are you" in user_message:
        return "I'm just code, but I'm doing great! 😄"
    elif "bye" in user_message:
        return "Goodbye! Have a nice day!"
    else:
        return "I am still learning 🤖"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]
    bot_reply = simple_ai_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)