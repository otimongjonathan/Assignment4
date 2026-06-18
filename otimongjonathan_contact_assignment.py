import re

class ContactManager:
    
    def __init__(self):
        self.contacts = []

    def _validate_phone(self, phone):
        if not re.fullmatch(r'\+?[\d-]+', phone):
            print("Error: Phone number may only contain digits, hyphens, and an optional leading '+'.")
            return False
        return True

    def _validate_email(self, email):
        if email and not ('@' in email and '.' in email):
            print("Error: Email must contain an '@' symbol and a '.' period.")
            return False
        return True

    def add_contact(self, name, phone, email=""):
        if not self._validate_phone(phone):
            return False
        if not self._validate_email(email):
            return False

        if any(contact['name'].lower() == name.lower() for contact in self.contacts):
            print(f"Error: A contact with the name '{name}' already exists.")
            return False

        self.contacts.append({
            'name': name,
            'phone': phone,
            'email': email
        })
        print(f"Contact '{name}' added successfully.")
        return True

    def view_contact(self, name):
        for contact in self.contacts:
            if contact['name'].lower() == name.lower():
                print("\n--- Contact Details ---")
                print(f"Name  : {contact['name']}")
                print(f"Phone : {contact['phone']}")
                print(f"Email : {contact['email'] or 'N/A'}")
                return contact
        print(f"No contact found with the name '{name}'.")
        return None

    def update_contact(self, name, new_phone=None, new_email=None):
        for contact in self.contacts:
            if contact['name'].lower() == name.lower():
                if new_phone is not None and not self._validate_phone(new_phone):
                    return False
                if new_email is not None and not self._validate_email(new_email):
                    return False

                if new_phone is not None:
                    contact['phone'] = new_phone
                if new_email is not None:
                    contact['email'] = new_email
                print(f"Contact '{name}' updated successfully.")
                return True

        print(f"No contact found with name '{name}'.")
        return False

    def delete_contact(self, name):
        for i, contact in enumerate(self.contacts):
            if contact['name'].lower() == name.lower():
                del self.contacts[i]
                print(f"Contact '{name}' deleted successfully.")
                return True
        print(f"No contact found with name '{name}'.")
        return False

    def Contacts(self, search_term):
        results = []
        term = search_term.lower()
        for contact in self.contacts:
            if (term in contact['name'].lower() or
                term in contact['phone'] or
                term in contact['email'].lower()):
                results.append(contact)

        if not results:
            print(f"No contacts matching '{search_term}' were found.")
        else:
            print(f"\n....... Search results for '{search_term}' .....")
            print(f"{'#':<3} {'Name':<20} {'Phone':<20} {'Email'}")
            print("-" * 60)
            for i, c in enumerate(results, 1):
                print(f"{i:<3} {c['name']:<20} {c['phone']:<20} {c['email'] or 'N/A'}")

        return results   

    def list_all_contacts(self):
        if not self.contacts:
            print("No contacts saved.") 
            return
        print("\n::::::::::: All Contacts ::::::::::")
        print(f"{'#':<3} {'Name':<20} {'Phone':<20} {'Email'}")
        print("-" * 60)
        for i, c in enumerate(self.contacts, 1):
            print(f"{i:<3} {c['name']:<20} {c['phone']:<20} {c['email'] or 'N/A'}")



def main():
    manager = ContactManager()
    while True:
        print("\n::::::::::Contact Manager Menu::::::::::")
        print("1. Add Contact")
        print("2. View Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Search Contacts")
        print("6. List All Contacts")
        print("7. Exit")

        choice = input("Choose any option (1-7): ").strip()

        if choice == '1':
            name = input("Enter name: ").strip()
            phone = input("Enter phone number: ").strip()
            email = input("Enter email (optional): ").strip()
            manager.add_contact(name, phone, email)

        elif choice == '2':
            name = input("Enter name of contact to view: ").strip()
            manager.view_contact(name)

        elif choice == '3':
            name = input("Enter name of contact to update: ").strip()
            print("Leave field empty to keep existing value.")
            new_phone = input("New phone number: ").strip() or None
            new_email = input("New email: ").strip() or None
            manager.update_contact(name, new_phone, new_email)

        elif choice == '4':
            name = input("Enter name of contact to delete: ").strip()
            manager.delete_contact(name)

        elif choice == '5':
            term = input("Enter search term (name, phone, or email): ").strip()
            manager.Contacts(term)

        elif choice == '6':
            manager.list_all_contacts()

        elif choice == '7':
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid option. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()