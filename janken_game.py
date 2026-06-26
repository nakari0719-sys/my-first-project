import random

def get_player_choice():
    """プレイヤーの選択を取得"""
    while True:
        print("\n次の中から選んでください:")
        print("1. 石 (グー)")
        print("2. 紙 (チョキ)")
        print("3. はさみ (パー)")
        print("4. 終了")
        
        choice = input("選択してください (1-4): ").strip()
        
        if choice in ["1", "2", "3", "4"]:
            return choice
        else:
            print("1から4の数字を入力してください。")

def get_computer_choice():
    """コンピュータの選択を取得"""
    return str(random.randint(1, 3))

def choice_to_name(choice):
    """選択を日本語に変換"""
    choices = {
        "1": "石 (グー)",
        "2": "紙 (チョキ)",
        "3": "はさみ (パー)"
    }
    return choices.get(choice, "不明")

def determine_winner(player, computer):
    """勝者を判定"""
    if player == computer:
        return "引き分け"
    
    # 勝つ組み合わせ
    wins = {
        ("1", "3"),  # 石 > はさみ
        ("2", "1"),  # 紙 > 石
        ("3", "2")   # はさみ > 紙
    }
    
    if (player, computer) in wins:
        return "プレイヤーの勝ち！"
    else:
        return "コンピュータの勝ち！"

def play_game():
    """ゲームのメインループ"""
    print("=" * 40)
    print("  じゃんけんゲームへようこそ！")
    print("=" * 40)
    
    player_wins = 0
    computer_wins = 0
    draws = 0
    
    while True:
        player_choice = get_player_choice()
        
        if player_choice == "4":
            print("\n" + "=" * 40)
            print("ゲーム終了！")
            print(f"プレイヤーの勝利: {player_wins}")
            print(f"コンピュータの勝利: {computer_wins}")
            print(f"引き分け: {draws}")
            print("=" * 40)
            break
        
        computer_choice = get_computer_choice()
        
        print(f"\nあなたの選択: {choice_to_name(player_choice)}")
        print(f"コンピュータの選択: {choice_to_name(computer_choice)}")
        
        result = determine_winner(player_choice, computer_choice)
        print(f"結果: {result}")
        
        # スコア更新
        if result == "プレイヤーの勝ち！":
            player_wins += 1
        elif result == "コンピュータの勝ち！":
            computer_wins += 1
        else:
            draws += 1
        
        print(f"\n【現在のスコア】")
        print(f"プレイヤー: {player_wins} 勝")
        print(f"コンピュータ: {computer_wins} 勝")
        print(f"引き分け: {draws} 回")

if __name__ == "__main__":
    play_game()
