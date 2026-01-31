import json
import os

FILE_NAME = "contacts.json"
contacts = {}

# Load contacts from file
def load_contacts():
    global contacts
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

# Save contacts to file
def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Add a new contact
def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email (optional): ").strip()
    group = input("Enter group (Family/Friends/Work): ").strip()

    if phone in contacts:
        print("❌ Contact already exists!")
        return

    contacts[phone] = {
        "name": name,
        "phone": phone,
        "email": email,
        "group": group
    }

    save_contacts()
    print(f"✅ Contact '{name}' added successfully!")

# View all contacts (same style as your image)
def view_contacts():
    if not contacts:
        print("\n📭 No contacts available.\n")
        return

    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    print("-" * 60)

    for contact in contacts.values():
        print(f"👤 {contact['name']}")
        print(f"📞 {contact['phone']}")
        if contact["email"]:
            print(f"📧 {contact['email']}")
        print(f"👥 {contact['group']}")
        print("-" * 40)
    print()

# Search contact
def search_contact():
    phone = input("Enter phone number to search: ").strip()
    if phone in contacts:
        contact = contacts[phone]
        print("\n✅ Contact Found")
        print(f"👤 {contact['name']}")
        print(f"📞 {contact['phone']}")
        print(f"📧 {contact['email']}")
        print(f"👥 {contact['group']}")
    else:
        print("❌ Contact not found")

# Delete contact
def delete_contact():
    phone = input("Enter phone number to delete: ").strip()
    if phone in contacts:
        del contacts[phone]
        save_contacts()
        print("🗑 Contact deleted successfully!")
    else:
        print("❌ Contact not found")

# Main menu
def main_menu():
    load_contacts()

    while True:
        print("\n📱 CONTACT MANAGEMENT SYSTEM")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice. Try again!")

# Run program
main_menu()
