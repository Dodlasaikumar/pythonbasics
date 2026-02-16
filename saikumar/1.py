# ATM Interface in Python

def atm_interface():
    balance = 30000000
    print("Please enter your Login Details")
    loginid = input("Enter your Login ID: ")
    pin = input("Enter your Pin: ")

    if loginid == "saireddy" and pin == "1106":
        while True:
            print("\n===== Welcome to ATM SERVICE =====")
            print("1. Withdrawal")
            print("2. Deposit")
            print("3. Transfer")
            print("4. Check Balance")
            print("5. QUIT")
            try:
                choice = int(input("Choose the operation you want to perform: "))
            except ValueError:
                print("Invalid input! Please enter a number.")
                continue

            if choice == 1:
                withdraw = int(input("Enter money to be withdrawn: "))
                if withdraw <= balance:
                    balance -= withdraw
                    print("Money withdrawn successfully. Please collect your money.")
                else:
                    print("Insufficient Balance.")
            elif choice == 2:
                deposit = int(input("Enter the money to be deposited: "))
                if deposit > 0:
                    balance += deposit
                    print("Your Money has been successfully deposited.")
                else:
                    print("Invalid deposit amount.")

            elif choice == 3:
                rac = input("Enter Receiver's Bank Account Number: ")
                amttransfer = int(input("Enter Amount to be transferred: "))
                if amttransfer <= balance:
                    balance -= amttransfer
                    print(f"Amount of {amttransfer} transferred successfully to account {rac}.")
                else:
                    print("You don't have enough balance in your account.")

            elif choice == 4:
                print(f"Balance: {balance}")

            elif choice == 5:
                print("Thank you for using ATM Service. Goodbye!")
                break

            else:
                print("Invalid choice! Please select between 1-5.")

    else:
        print("Wrong Credentials")

atm_interface()
