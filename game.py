import random

isrunning = True

def play_game():

    user = input("Enter rock, paper or scissors: ").lower()

    computer = random.choice(["rock", "paper", "scissors"])

    print("Computer chose:", computer)

    if user == computer:
        print("It's a Tie!")

    elif user == "rock" and computer == "scissors":
        print("You Win!")

    elif user == "paper" and computer == "rock":
        print("You Win!")

    elif user == "scissors" and computer == "paper":
        print("You Win!")

    elif user in ["rock", "paper", "scissors"]:
        print("Computer Wins!")

    else:
        print("Invalid Choice")


while isrunning:

    print("\n1. Play Game")
    print("2. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            play_game()

        elif choice == 2:
            print("Thanks for playing!")
            isrunning = False

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a valid number")