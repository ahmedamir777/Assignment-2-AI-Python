print("Welcome to our ATM ;)")
pin_saved = 1234
balance = 5000
pin = int(input("Enter the PIN for your card :"))
if pin == pin_saved:
    choice = int(input("If you want to Withdraw enter 1, If you want to to check the balance enter 2 : "))
    if choice == 2:
        print(f"Your current balance is {balance}")
    elif choice == 1:
        cash_wanted = int(input("Enter the amount of cash you need to withdraw : "))
        if cash_wanted > balance:
            print("Sorry, you don't have enough cash in your balance")
        else:
            balance-=cash_wanted
            print(f"The transaction completed successfully, your remained balance is {balance}")
    else:
        print("Sorry incorrect input")        
else:
    print("You entered a wrong PIN, the transaction is cancelled ")    