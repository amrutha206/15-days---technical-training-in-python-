
# import random

# secret = random.randint(1, 100)
# attempts = 0

# while True:
#     guess = int(input("Guess a number between 1 and 100: "))
#     attempts += 1

#     if guess > secret:
#         print("Too high! Try again.")
#     elif guess < secret:
#         print("Too low! Try again.")
#     else:
#         print("Congratulations! You guessed it.")
#         print("Number of attempts:", attempts)
#         break

import random

choices = ["rock", "paper", "scissors"]

player = input("Choose rock, paper or scissors: ").lower()

if player not in choices:
    print("Invalid choice!")
else:
    computer = random.choice(choices)

    print("Your choice:", player)
    print("Computer choice:", computer)

    if player == computer:
        print("It's a draw!")

    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You win!")

    else:
        print("Computer wins!")
