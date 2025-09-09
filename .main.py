from flask import Flask, request, jsonify
import openai

app = Flask(_name_)

# حط المفتاح ديالك هنا
openai.api_key = "sk-...."

@app.route("/voicebot", methods=["POST"])
def voicebot():
    data = request.json
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"error": "Message vide"}), 400

    # نجاوب باستعمال OpenAI
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": user_message}]
    )

    reply = response["choices"][0]["message"]["content"]
    return jsonify({"reply": reply})


if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
