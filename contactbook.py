import json
import os

FILE_NAME = "contacts.json"


def initialize_file():
    if not os.path.exists(FILE_NAME):
        default_contacts = [
            {"name": "Helpline", "number": "15"},
            {"name": "Emergency", "number": "1122"},
        ]
        save_contacts(default_contacts)


def load_contacts():
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact():
    contacts = load_contacts()
    name = input("Enter name: ")
    number = input("Enter number: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("Contact already exists.")
            return

    contacts.append({"name": name, "number": number})
    save_contacts(contacts)
    print("Contact added successfully.")


def delete_contact():
    contacts = load_contacts()
    name = input("Enter name to delete: ")

    updated_contacts = [
        contact for contact in contacts if contact["name"].lower() != name.lower()
    ]

    if len(updated_contacts) == len(contacts):
        print("Contact not found.")
    else:
        save_contacts(updated_contacts)
        print("Contact deleted successfully.")


def view_contacts():
    contacts = load_contacts()

    if not contacts:
        print("No contacts available.")
        return

    print("\nContact List")
    print("-" * 30)
    for contact in contacts:
        print(f"Name: {contact['name']}, Number: {contact['number']}")


def search_contact():
    contacts = load_contacts()
    name = input("Enter name to search: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print(f"Name: {contact['name']}, Number: {contact['number']}")
            return

    print("Contact not found.")


def update_contact():
    contacts = load_contacts()
    name = input("Enter name to update: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            new_number = input("Enter new number: ")
            contact["number"] = new_number
            save_contacts(contacts)
            print("Contact updated successfully.")
            return

    print("Contact not found.")


print("\nContact Management System")
print("1. Add Contact")
print("2. Delete Contact")
print("3. View Contacts")
print("4. Search Contact")
print("5. Update Contact")
print("0. Exit")
while True:

    choice = input("Select an option: ")
    if choice == "1":
        add_contact()
    elif choice == "2":
        delete_contact()
    elif choice == "3":
        view_contacts()
    elif choice == "4":
        search_contact()
    elif choice == "5":
        update_contact()
    elif choice == "0":
        print("Program terminated.")
        break
    else:
        print("Invalid option. Please try again.")
