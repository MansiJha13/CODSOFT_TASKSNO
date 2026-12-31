import random

print("===== ROCK PAPER SCISSORS GAME =====")

choices = ["rock", "paper", "scissors"]

computer = random.choice(choices)

user = input("Enter rock, paper or scissors: ").lower()

print("Computer chose:", computer)

if user not in choices:
    print("Invalid choice!")

elif user == computer:
    print("It's a Tie!")

elif (user == "rock" and computer == "scissors") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissors" and computer == "paper"):
    print("Congratulations! You Win!")

else:
    print("Computer Wins!")
