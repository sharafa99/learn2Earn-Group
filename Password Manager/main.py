import os
import secrets
from auth import create_auth, load_auth, save_auth, verify_master_password
from vault import save_vault, load_vault
from generator import generate_password


def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")


def top_heading(content):
    print("=" *  forty)
    print(f"         {content}")
    print("=" * forty + "\n")


forty = 40


def add_credential(vault, master_password):
    site = input("Site name: ").strip()
    username = input("Username/email: ").strip()
    if not site or not username:
        print("Site name and username cannot be empty.")
        return

    print("\nPassword:\n1. Enter manually\n2. Generate password")
    while True:
        choice = input("Choose: ").strip()
        if choice in ("1", "2"):
            break
        print("Please choose 1 or 2.")

    if choice == "2":
        password = generate_password()
        if password is None:
            return
        print(f"Generated password: {password}")
    else:
        password = input("Insert your intended password: ")
        if not password:
            print("Password cannot be empty.")
            return

    vault.append({"site": site, "username": username, "password": password})
    save_vault(vault, "vault.json", master_password)
    print("Credential saved in the encrypted vault.")


def get_credentials(vault, site_name):
    for credential in vault:
        if credential["site"].casefold() == site_name.casefold():
            return credential
    return None


def main():
    auth_data = load_auth("auth.json")
    if not auth_data:
        clear_terminal()
        top_heading("PASSWORD MANAGER")
        print("Create a master password. Choose one you can remember.")
        while True:
            password = input("Create master password: ")
            confirmation = input("Confirm master password: ")
            if len(password) < 8:
                print("Use at least 8 characters.")
            elif password != confirmation:
                print("Passwords do not match.")
            else:
                break
        auth_data = create_auth(password)
        save_auth(auth_data, "auth.json")
        print("Master password configured.")
    else:
        password = ""

    if not password:
        for attempt in range(3):
            entered = input("Enter master password: ")
            if verify_master_password(entered, auth_data):
                password = entered
                break
            print(f"Incorrect password. {2 - attempt} attempts remaining.")
        if not password:
            print("Too many failed attempts. Exiting.")
            return

    try:
        vault = load_vault("vault.json", password)
    except ValueError as error:
        print(error)
        return

    while True:
        clear_terminal()
        top_heading("PASSWORD MANAGER")
        print("1. Add credential\n2. Get credential\n3. Exit")
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            clear_terminal()
            top_heading("ADDING CREDENTIALS")
            add_credential(vault, password)
            input("\nPress Enter to continue...")
        elif choice == "2":
            clear_terminal()
            top_heading("GET CREDENTIALS")
            site_name = input("Which site are you looking for? ").strip()
            credential = get_credentials(vault, site_name)
            if credential:
                print(f"Username: {credential['username']}\nPassword: {credential['password']}")
            else:
                print("Credential not found.")
            input("\nPress Enter to continue...")
        elif choice == "3":
            print("Vault locked. Goodbye.")
            break
        else:
            print("Please choose 1, 2 or 3.")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()
