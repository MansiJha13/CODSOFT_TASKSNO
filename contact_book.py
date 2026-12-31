contacts = {}

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")

        contacts[name] = [phone, email]
        print("Contact added successfully!")

    elif choice == "2":
        if contacts:
            for name, details in contacts.items():
                print("Name:", name)
                print("Phone:", details[0])
                print("Email:", details[1])
        else:
            print("No contacts found!")

    elif choice == "3":
        name = input("Enter name to search: ")

        if name in contacts:
            print("Phone:", contacts[name][0])
            print("Email:", contacts[name][1])
        else:
            print("Contact not found!")

    elif choice == "4":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice!")
