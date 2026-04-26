
from rock_paper_scissor import rock_paper_scissor
from dice_roll import dice_roll

def game():
    while True:
        print("\n---- GAME MENU ----")
        print("1. Rock Paper Scissors")
        print("2. Dice Roll")
        print("3. Exit")

        choice = int(input("Enter your choice (1/2/3): "))

        # ROCK PAPER SCISSORS
        if choice == 1:
            rock_paper_scissor()
        # DICE ROLL
        elif choice == 2:
            dice_roll()

        # EXIT
        elif choice == 3:
            print("Game Ended ")
            break
        else:
            print("Invalid choice!")

if __name__=="__main__":
    game()