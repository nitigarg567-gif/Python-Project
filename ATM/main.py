from deposit import deposit
from display import check_balance
from withdraw import withdraw 
from statement import statement 

balance=20000
transactions=[]
def ATM():

    global balance, transactions
    while True:
        print("\n--- ATM MENU ---")
        print("1. Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            check_balance(balance)

        elif choice == "2":
            balance = deposit(balance, transactions)

        elif choice == "3":
            balance = withdraw(balance, transactions)

        elif choice == "4":
            statement(transactions)

        elif choice == "5":
            print("Thank you for using Python ATM!")
            break

        else:
            print("invalid")

if __name__=="__main__":
    ATM()