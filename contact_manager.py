print("Contact Manager")
contacts = {}
while True:
    print("1.add contact")
    print("2.view contact")
    print("3.search contact")
    print("4.delete contact")
    print("5.view unique names")
    print("6.exit")
    choice=input("Please selct one: ")
    if choice == "1":
        name=input("Enter NAME ")
        phone=input("Enter phone number ")
        contacts[name]=phone
        print("contact  added successfully ")
    elif choice == "2":
        if len(contacts)==0:
            print("No  contacts  found ")
        else:
            print("The details are ")
            for name,phone in contacts.item():
                print(f"{name}:{phone}")
    elif choice == "3":
        name=input("Enter name to search: ")
        phone=contacts.get(name)
        if  phone:
             print(f"{name} number is {phone}")
        else:
            print("Not found")
    elif choice == "4":
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact is deleted")
        else:
            print("Not found")
    elif choice == "5":
        unique_name=set(contacts.keys())
        print("Unique Contacts: ")
        print(unique_name)
    elif choice=="6":
        print("Contact Manager Closed")
        break
    else:
        print("Invalid Choice")