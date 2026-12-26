#Banking Transaction Simulator


balance = 0

def withdraw():
    global balance
    amount = int(input("Enter amount :"))
    
    if amount == 0:
        print("invalid please try again..!")
    elif amount < balance:
        print ("Insufficient balance")
    else:
        amount = balance - amount
        print ("Tansaction sucessful")
        
def deposit():
    global balance
    amount = int(input("Enter amount:"))
    
    if amount > 0:
        balance = balance + amount
        print("Deposit sucessfull")
    else:
        print ("Invalid Amount")

def check_balance():
    print("Your account balance is:", balance)

while True:

    print("\n===== BANKING SYSTEM =====")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        deposit()

    elif choice == 2:
        withdraw()

    elif choice == 3:
        check_balance()

    elif choice == 4:
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid choice. Please try again.")

