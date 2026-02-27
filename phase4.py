import json  
contacts = []
def load_contacts():
    global contacts
    try:
        with open("contacts.json", "r") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        contacts = []   # If file not found, start with empty list



#  SAVE CONTACTS TO FILE

def save_contacts():
    with open("contacts.json", "w") as file:
        json.dump(contacts, file)



#  ADD CONTACT

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")

    # Input validation for phone (only numbers)
    if not phone.isdigit():
        print(" Phone number must contain only digits!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    print(" Contact added successfully!")



#  VIEW ALL CONTACTS

def view_contacts():
    if not contacts:
        print("No contacts found.")
        return

    for contact in contacts:
        print("------------------------")
        print("Name :", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])



#  SEARCH CONTACT

def search_contact():
    name = input("Enter name to search: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("Contact Found:")
            print(contact)
            return

    print(" Contact not found.")



# DELETE CONTACT

def delete_contact():
    name = input("Enter name to delete: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            print("Contact deleted successfully!")
            return

    print("Contact not found.")



# MAIN MENU

def main():
    load_contacts()   # Load saved contacts when program starts

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            save_contacts()  # Save before exiting
            print(" Contacts saved. Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")


# Run program
main()