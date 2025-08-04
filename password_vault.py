import re

vault = {}

def add_credential():
    username = input("Enter username: ")
    password = input("Enter password: ")
    vault[username] = password
    print("Credential added.")

def view_credentials():
    if not vault:
        print("No credentials stored.")
    else:
        for user, pwd in vault.items():
            print(f"Username: {user} | Password: {pwd}")

def delete_credential():
    username = input("Enter username to delete: ")
    if username in vault:
        del vault[username]
        print("Credential deleted.")
    else:
        print("Username not found.")

def is_strong(password):
    return (
        len(password) > 8 and
        re.search(r'[A-Z]', password) and
        re.search(r'[a-z]', password) and
        re.search(r'[0-9]', password) and
        re.search(r'[\W_]', password)
    )

def analyze_passwords():
    for user, pwd in vault.items():
        if is_strong(pwd):
            strength = "Strong"
        elif len(pwd) > 6:
            strength = "Medium"
        else:
            strength = "Weak"
        print(f"{user}: {strength}")


while True:
    print("\n--- Password Vault Menu ---")
    print("1. Add New Credential")
    print("2. View Credentials")
    print("3. Delete a Credential")
    print("4. Analyze Password Strength")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_credential()
    elif choice == "2":
        view_credentials()
    elif choice == "3":
        delete_credential()
    elif choice == "4":
        analyze_passwords()
    elif choice == "5":
        print("Exiting Password Vault.")
        break
    else:
        print("Invalid choice.")
