import time

def welcome():
    print("==============================")
    print("       PYTHON QUIZ GAME")
    print("==============================")
    print("Welcome to the Quiz!")
    print("Answer all 10 questions.")
    print("Each correct answer gives 1 point.")
    print()


def play_quiz():
    score = 0

    questions = [
        ["What is the capital of India?", "delhi"],
        ["How many days are in a week?", "7"],
        ["Which language is used for AI?", "python"],
        ["What is 10 + 20?", "30"],
        ["Which planet is known as Red Planet?", "mars"],
        ["How many bits are in a byte?", "8"],
        ["Who invented Python?", "guido van rossum"],
        ["What does CPU stand for?", "central processing unit"],
        ["Which symbol is used for comments in Python?", "#"],
        ["What is the output of 5 * 5?", "25"]
    ]

    for i in range(len(questions)):

        print("\nQuestion", i + 1, ":", questions[i][0])

        answer = input("Your answer: ").lower().strip()

        if answer == questions[i][1]:
            print("Correct answer!")
            score += 1

        else:
            print("Wrong answer!")
            print("Correct answer:", questions[i][1])

        time.sleep(1)

    print("\n==============================")
    print("         QUIZ RESULT")
    print("==============================")

    print("Your score:", score, "/10")

    percentage = (score / 10) * 100

    print("Percentage:", percentage, "%")

    if score == 10:
        print("Excellent! Perfect Score!")

    elif score >= 7:
        print("Very Good!")

    elif score >= 5:
        print("Good! Keep Practicing.")

    else:
        print("You need more practice!")

    print("==============================")


def main():

    while True:

        welcome()

        play_quiz()

        choice = input("\nDo you want to play again? (yes/no): ").lower()

        if choice != "yes":
            print("Thank you for playing!")
            break


main()