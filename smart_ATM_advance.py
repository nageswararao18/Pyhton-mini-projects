correct_pin=5555
balance=1000
try:
    pin=int(input("Enter pin: "))
    if pin!=correct_pin:
        raise ValueError("Wrong Pin")
    print("\n Login successful")
    print("1.Balance")
    print("2.Withdraw Amount")
    print("3.Deposit")
    choice=int(input("Please select one"))
    if choice==1:
        print(f"Balance:{balance}")
    elif choice==2:
        amount=float(input("Enter amount: "))
        if amount<=0:
            raise ValueError("Invalid amount")
        if amount>balance:
            raise ValueError("Invalid or money insufficient")
        balance+balance-amount
        print("Withdraw successful")
        print(f"remain:{balance}")
    elif choice==3:
        amount=float(input("Enter amount: "))
        if amount<=0:
            raise ValueError("Invalid amount")
        balance=balance+amount
        print("Deposited")
        print(f"New balance:{balance}")
    else:
        print("Choice is invalid")
except ValueError as error:
    print(f"error:{error}")
except Exception:
    print("Something went wrong")
else:
    print("Done")
finally:
    print("Thank you for using our ATM")