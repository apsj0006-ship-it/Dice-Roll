import random

def roll_dice():
    return random.randint(1, 6)

def play_round():
    player1 = roll_dice()
    player2 = roll_dice()

    if player1 > player2:
        result = "Player 1 Wins!"
    elif player2 > player1:
        result = "Player 2 Wins!"
    else:
        result = "It's a Draw!"

    return player1, player2, result