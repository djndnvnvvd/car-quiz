from flask import Flask, jsonify, request

app = Flask(__name__)

quiz = [
    {
        "id": 1,
        "question": "Как ты проводишь выходные?",
        "options": ["Гоняю на адреналине", "Расслабляюсь стильно", "Путешествую с семьёй", "Экспериментирую с технологиями", "Наслаждаюсь классикой"]
    },
    {
        "id": 2,
        "question": "Что для тебя важнее всего в машине?",
        "options": ["Скорость", "Комфорт", "Надёжность", "Экология", "История"]
    }
]

results = {
    "sports": "🏎️ Ты — спортивная машина! Любишь скорость и драйв.",
    "luxury": "🚗 Ты — люксовый седан. Ценишь комфорт и стиль.",
    "suv": "🚙 Ты — внедорожник. Приключения и надёжность твой выбор.",
    "electric": "⚡ Ты — электромобиль. Современный и экологичный.",
    "classic": "🚘 Ты — классическая машина. Уважаешь традиции и стиль."
}

@app.route("/quiz", methods=["GET"])
def get_quiz():
    return jsonify(quiz)

@app.route("/result", methods=["POST"])
def get_result():
    data = request.json
    answer = data.get("answers", [])[0] if data.get("answers") else ""
    if "гоняю" in answer.lower() or "скорость" in answer.lower():
        return jsonify({"result": results["sports"]})
    elif "стильно" in answer.lower() or "комфорт" in answer.lower():
        return jsonify({"result": results["luxury"]})
    elif "семь" in answer.lower() or "путешеств" in answer.lower():
        return jsonify({"result": results["suv"]})
    elif "технолог" in answer.lower() or "эколог" in answer.lower():
        return jsonify({"result": results["electric"]})
    else:
        return jsonify({"result": results["classic"]})

if __name__ == "__main__":
    app.run(debug=True)
