import random

def dice_roll():
  print("\nDice roll game")
  user = int(input("Enter numbers between 1 to 6: "))
  computer = random.randint(1,6)
  print("Computer chose:", computer)
  if user in [1,2,3,4,5,6]:
    if user == computer:
      print("It's a match!")
    else:
      print("Not Match")
  else:
    print("Invalid Input")
