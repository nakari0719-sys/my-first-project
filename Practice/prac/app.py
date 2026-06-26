import random

from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "dev_secret_key"

CHOICES = {
    "1": {"emoji": "✊", "name": "グー", "label": "石 (グー)"},
    "2": {"emoji": "🖐️", "name": "パー", "label": "紙 (パー)"},
    "3": {"emoji": "✌️", "name": "チョキ", "label": "はさみ (チョキ)"},
}

WINNING_PAIRS = {
    ("1", "3"),  # 石 > はさみ
    ("2", "1"),  # 紙 > 石
    ("3", "2")   # はさみ > 紙
}


def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "引き分け"
    if (player_choice, computer_choice) in WINNING_PAIRS:
        return "プレイヤーの勝ち！"
    return "コンピュータの勝ち！"


def initialize_scores():
    session.setdefault("player_wins", 0)
    session.setdefault("computer_wins", 0)
    session.setdefault("draws", 0)


@app.route("/", methods=["GET", "POST"])
def index():
    initialize_scores()
    result = None
    result_type = None
    player_choice = None
    computer_choice = None

    if request.method == "POST":
        submitted_choice = request.form.get("choice")
        if submitted_choice in CHOICES:
            computer_choice = random.choice(list(CHOICES.keys()))
            player_choice = submitted_choice
            result = determine_winner(player_choice, computer_choice)

            if result == "プレイヤーの勝ち！":
                session["player_wins"] += 1
                result_type = "win"
            elif result == "コンピュータの勝ち！":
                session["computer_wins"] += 1
                result_type = "lose"
            else:
                session["draws"] += 1
                result_type = "draw"

    return render_template(
        "index.html",
        choices=CHOICES,
        player_choice=player_choice,
        computer_choice=computer_choice,
        result=result,
        result_type=result_type,
        scores={
            "player": session["player_wins"],
            "computer": session["computer_wins"],
            "draws": session["draws"],
        },
    )


if __name__ == "__main__":
    app.run(debug=True)
