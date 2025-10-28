contacts = {}

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    contacts[name] = {"phone": phone, "email": email}
    print("Contact added!")

def view_contacts():
    if not contacts:
        print("No contacts.")
    else:
        for n, i in contacts.items():
            print(f"{n}: {i['phone']} | {i['email']}")

def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(contacts[name])
    else:
        print("Not found.")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print("Deleted.")
    else:
        print("Not found.")

def main():
    while True:
        print("\n1. Add  2. View  3. Search  4. Delete  5. Exit")
        c = input("Enter choice: ")
        if c == '1': add_contact()
        elif c == '2': view_contacts()
        elif c == '3': search_contact()
        elif c == '4': delete_contact()
        elif c == '5': break
        else: print("Invalid!")

if __name__ == "__main__":
    main()