import secrets
import string


def secure_shuffle(item):
    for index in range(len(item) - 1, 0, -1):
        random_index = secrets.randbelow(index + 1)
        item[index], item[random_index] = item[random_index], item[index]
    return item


def generate_password():
    categories = [
        ("Include uppercase? (y/n): ", string.ascii_uppercase),
        ("Include lowercase? (y/n): ", string.ascii_lowercase),
        ("Include numbers? (y/n): ", string.digits),
        ("Include special characters? (y/n): ", string.punctuation)
    ]
    while True:
        try:
            length = int(input("Password length (8-64): "))
            if 8 <= length <= 64:
                break
        except ValueError:
            pass
        print("Enter a whole number between 8 and 64.")

    selected = []
    for prompt, characters in categories:
        while True:
            answer = input(prompt).strip().lower()
            if answer in ("y", "n"):
                if answer == "y":
                    selected.append(characters)
                break
            print("Please enter y or n.")

    if not selected:
        print("Select at least one character category.")
        return None
    if length < len(selected):
        print("Password length is too short for the selected categories.")
        return None

    password = [secrets.choice(group) for group in selected]
    all_characters = "".join(selected)
    password.extend(secrets.choice(all_characters) for _ in range(length - len(password)))
    return "".join(secure_shuffle(password))
