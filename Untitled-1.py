print("==============================")
print("       WELCOME TO ATM")
print("==============================")

pin = 1234
balance = 10000
transactions = []

attempts = 3
login_successful = False

while attempts > 0:
    user_pin = int(input("Enter your PIN: "))

    if user_pin == pin:
        print("Login successful!")
        login_successful = True
        break
    else:
        attempts = attempts - 1
        print("Incorrect PIN")
        print("Attempts remaining:", attempts)

if login_successful:

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transaction History")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your balance is:", balance)

        elif choice == 2:
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance = balance + amount
                transactions.append("Deposited: ₹" + str(amount))
                print("Amount deposited successfully!")
                print("Your new balance is:", balance)
            else:
                print("Invalid amount!")

        elif choice == 3:
            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Invalid amount!")
            elif amount <= balance:
                balance = balance - amount
                transactions.append("Withdrawn: ₹" + str(amount))
                print("Please collect your cash.")
                print("Your remaining balance is:", balance)
            else:
                print("Insufficient balance!")

        elif choice == 4:
            print("\n===== TRANSACTION HISTORY =====")

            if len(transactions) == 0:
                print("No transactions yet.")
            else:
                for transaction in transactions:
                    print(transaction)

        elif choice == 5:
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid choice!")

else:
    print("ATM is locked!")