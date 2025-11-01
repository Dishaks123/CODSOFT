import random
import string

def main():
    print("Welcome to the Random Password Generator!")
    print("Let's create a strong password for you.\n")

    while True:
        try:
            length = int(input("Enter the length of your password (e.g., 8, 12, 16): "))
            if length < 4:
                print("Choose a length of 4 or more for a strong password!")
                continue
            break
        except ValueError:
            print("Oops! Please enter a valid number.")

    use_lower = input("Include lowercase letters? (y/n): ").strip().lower() == 'y'
    use_upper = input("Include uppercase letters? (y/n): ").strip().lower() == 'y'
    use_digits = input("Include digits? (y/n): ").strip().lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").strip().lower() == 'y'

    if not (use_lower or use_upper or use_digits or use_symbols):
        print("You must pick at least one character type! Please start over.")
        return

    characters = ""
    if use_lower:
        characters += string.ascii_lowercase
    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    # Generate password
    password = "".join(random.choice(characters) for _ in range(length))
    print(f"\nHere is your random password:\n{password}")
    print("Keep it safe and don't share it with anyone!")

if __name__ == "__main__":
    main()
