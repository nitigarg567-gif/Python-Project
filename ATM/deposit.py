def deposit(balance, transactions):
    amount = int(input("Enter deposit amount: "))
    balance = balance + amount
    transactions.append("Deposited " + str(amount))
    print("Money Deposited")
    return balance
