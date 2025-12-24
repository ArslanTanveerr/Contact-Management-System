# 📞 Contact Management System

A simple yet powerful command-line contact management system built with Python. This application allows you to store, manage, and organize your contacts efficiently with a JSON-based storage system.

## ✨ Features
- 📝 **Add Contacts:** Store new contacts with name and phone number
- 🗑️ **Delete Contacts:** Remove unwanted contacts easily
- 👀 **View All Contacts:** Display all saved contacts in a clean format
- 🔍 **Search Contacts:** Quickly find specific contacts by name
- ✏️ **Update Contacts:** Modify existing contact information
- 💾 **Persistent Storage:** All data is saved in a JSON file for persistence
- 🔄 **Default Contacts:** Comes with essential emergency contacts pre-loaded

## 🚀 Installation & Setup

### Prerequisites
- Python 3.x installed on your system

### Quick Start
Clone the repository:
```bash```
```git clone https://github.com/ArslanTanveerr/Contact-Management.System.git```
```cd contact-manager```

## 📋 Usage
Main Menu Options

- Contact Management System
1. Add Contact
2. Delete Contact
3. View Contacts
4. Search Contact
5. Update Contact
0. Exit

## How to Use

Add a Contact: Select option 1, then enter the name and phone number

Delete a Contact: Select option 2, enter the exact name to delete

View All Contacts: Select option 3 to see all saved contacts

Search Contact: Select option 4 and enter a name to find specific contact

Update Contact: Select option 5 to change a contact's phone number

Exit: Select option 0 to safely exit the program

## Data Storage

- Contacts are stored in contacts.json file
- JSON format ensures easy readability and data portability
- File is automatically created with default emergency contacts
- Data persists between sessions

## Default Contacts
- Helpline: 15
- Emergency: 1122

## The application follows a modular approach with these main functions:

initialize_file(): Sets up the JSON file with default contacts

load_contacts(): Reads contacts from the JSON file

save_contacts(): Writes contacts to the JSON file

add_contact(): Adds a new contact with validation

delete_contact(): Removes an existing contact

view_contacts(): Displays all contacts

search_contact(): Finds a specific contact

update_contact(): Modifies an existing contact

