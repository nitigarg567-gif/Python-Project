import random

def rock_paper_scissor():
  print("\nRock Paper Scissors Game")
  user = input("Enter rock, paper, or scissors: ").strip().lower()
  options = ["rock", "paper", "scissors"]
  computer = random.choice(options)
  print("Computer chose:", computer)
  if user in options:
    if user == computer:
      print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
          (user == "paper" and computer == "rock") or \
          (user == "scissors" and computer == "paper"):
      print("You win!")
    else:
      print("You Lose!")
  else:
    print("Invalid input!")

