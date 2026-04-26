from game_logic import play_round
from display import show_result

def menu():
    while True:
        print("\n===== DICE GAME =====")
        print("1. Play Round")
        print("2. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            p1, p2, result = play_round()
            show_result(p1, p2, result)
        elif choice == 2:
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice.")

menu()