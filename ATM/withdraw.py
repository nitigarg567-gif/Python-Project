def withdraw(balance, transactions):
    amount = int(input("Enter withdraw amount: "))

    if amount <= balance:
        balance = balance - amount
        transactions.append("Withdrawn " + str(amount))
        print("Money Withdrawn")
    else:
        print("Not enough balance")

    return balance