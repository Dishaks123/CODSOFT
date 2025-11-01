def format_number(n):
    if isinstance(n, float) and n.is_integer():
        return int(n)
    return n

def main():
    print("Hey there! Welcome to your friendly mini Calculator!")
    print("You can do addition (+), subtraction (-), multiplication (*), or division (/).")

    while True:
        # Get first number with error handling
        while True:
            try:
                num1 = float(input("Let's start! Enter the first number: "))
                break
            except ValueError:
                print("Whoa, that doesn't look like a number. Try again!")

        # Get second number with error handling
        while True:
            try:
                num2 = float(input("Great! Now enter the second number: "))
                break
            except ValueError:
                print("Hmm, that isn't a valid number either. Please enter a number.")

        print("\nWhat operation would you like to perform?")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        op = input("Please type the symbol (+, -, *, /) for the operation you want: ").strip()

        if op == "+":
            result = num1 + num2
            print(f"Awesome! {format_number(num1)} + {format_number(num2)} = {format_number(result)}")
        elif op == "-":
            result = num1 - num2
            print(f"Alright! {format_number(num1)} - {format_number(num2)} = {format_number(result)}")
        elif op == "*":
            result = num1 * num2
            print(f"Cool! {format_number(num1)} * {format_number(num2)} = {format_number(result)}")
        elif op == "/":
            if num2 == 0:
                print("Oops! Can't divide by zero, try a different second number.")
            else:
                result = num1 / num2
                print(f"Here you go! {format_number(num1)} / {format_number(num2)} = {format_number(result)}")
        else:
            print("Hmm, that operation isn't right. Please choose +, -, *, or /.")

        again = input("\nWant to crunch some more numbers? (yes/no): ").strip().lower()
        if again != "yes":
            print("Thanks for using the calculator! Hope to see you again soon. 😊")
            break
        else:
            print("\nLet's do this again!\n")


if __name__ == "__main__":
    main()
