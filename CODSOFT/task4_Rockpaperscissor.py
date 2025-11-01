import random

def main():
    print("Hey buddy! Welcome to Rock-Paper-Scissors! 🎉")
    print("Think you can beat the computer? Let's give it a try!\n")

    options = ['rock', 'paper', 'scissors']

    while True:
        user_choice = input("Your turn! Pick rock, paper, or scissors: ").strip().lower()

        if user_choice not in options:
            print("Hmm, that’s not quite right. Please choose rock, paper, or scissors.")
            continue

        computer_choice = random.choice(options)
        print(f"Cool! You chose '{user_choice}', and the computer went with '{computer_choice}'.")

        if user_choice == computer_choice:
            print("It's a tie! Great minds think alike.")
        elif (
            (user_choice == 'rock' and computer_choice == 'scissors') or
            (user_choice == 'paper' and computer_choice == 'rock') or
            (user_choice == 'scissors' and computer_choice == 'paper')
        ):
            print("Nice! You win this round! 🎉")
        else:
            print("Ah, the computer wins this time. Better luck next round!")

        again = input("Want to challenge the computer again? (yes/no): ").strip().lower()
        if again != 'yes':
            print("Thanks for playing! Hope you had fun. See you next time!")
            break

if __name__ == "__main__":
    main()
