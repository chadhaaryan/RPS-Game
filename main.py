import random

choices = ["rock", "paper", "scissors"]

while True:
    computer = random.choice(choices)
    user = input("\nEnter rock, paper, or scissors (or 'quit' to stop): ").lower()

    if user == "quit":
        print("Thanks for playing!")
        break

    if user not in choices:
        print("Invalid input! Try again.")
        continue

    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("You lose!")