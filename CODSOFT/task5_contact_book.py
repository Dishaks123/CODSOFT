def main():
    print("Hey! Welcome to your Contact Book.")
    print("Save and manage your friends’ and family’s information right here.\n")

    contacts = []

    while True:
        print("\nWhat would you like to do?")
        print("1. Add a new contact")
        print("2. View all contacts")
        print("3. Search for a contact by name")
        print("4. Quit")

        choice = input("Enter the number of your choice: ").strip()

        if choice == "1":
            name = input("Enter the contact's name: ").strip()
            phone = input("Enter the contact's phone number: ").strip()
            email = input("Enter the contact's email address: ").strip()
            contacts.append({"name": name, "phone": phone, "email": email})
            print(f"Saved {name} to your contact book!")

        elif choice == "2":
            if not contacts:
                print("No contacts yet! Try adding some.")
            else:
                print("\nHere are your contacts:")
                for idx, contact in enumerate(contacts, start=1):
                    print(f"{idx}. {contact['name']} | Phone: {contact['phone']} | Email: {contact['email']}")

        elif choice == "3":
            search_name = input("Type the name you want to search for: ").strip().lower()
            found = [c for c in contacts if c["name"].lower() == search_name]
            if found:
                for contact in found:
                    print(f"Found: {contact['name']} | Phone: {contact['phone']} | Email: {contact['email']}")
            else:
                print(f"No contact found with the name \"{search_name}\".")

        elif choice == "4":
            print("Thanks for using your Contact Book. Stay connected!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
