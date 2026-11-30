#banking application using while and if else statements
#current balance is 8000
balance = 8000
isrunning = True
#Menu for banking application
while isrunning:

    print("\n1. Withdraw")
    print("2. Deposit")
    print("3. Show Balance")
    print("4. Exit")
# input choice from user
    choice = int(input("Enter your choice (1-4): "))
#withdrawal, deposit, show balance and exit options
    if choice == 1:
        withdraw = float(input("Enter withdrawal amount: "))

        if withdraw > 0 and withdraw <= balance:
            balance = balance - withdraw
            print("Withdrawal Successful")
            print("Remaining Balance =", balance)
        else:
            print("Insufficient Balance or Invalid Amount")

    elif choice == 2:
        deposit = float(input("Enter deposit amount: "))

        if deposit > 0:
            balance = balance + deposit
            print("Deposit Successful")
            print("Updated Balance =", balance)
        else:
            print("Invalid Amount")

    elif choice == 3:
        print("Current Balance =", balance)
#quit option to exit the banking application
    elif choice == 4:
        print("Dhanyavad! Exited Successfully")
        isrunning = False

    else:
        print("Invalid Choice");