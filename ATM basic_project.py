# ATM Basic Project

balance = 10000
pin = "1234"

entered_pin = input("Enter ATM PIN: ")

if entered_pin == pin:
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Current Balance:", balance)

        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            balance += amount
            print("Amount Deposited Successfully!")
            print("Updated Balance:", balance)

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))

            if amount <= balance:
                balance -= amount
                print("Withdrawal Successful!")
                print("Remaining Balance:", balance)
            else:
                print("Insufficient Balance!")

        elif choice == "4":
            print("Thank you for using ATM.")
            break

        else:
            print("Invalid Choice! Please try again.")

else:
    print("Incorrect PIN!")