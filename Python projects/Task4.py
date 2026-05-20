import random

def play():
    user_score = 0
    computer_score = 0

    while True:
        # User Input
        user = input("Choose rock, paper, or scissors: ").lower()
        if user not in ["rock", "paper", "scissors"]:
            print("Invalid choice, try again.")
            continue

        # Computer Selection
        computer = random.choice(["rock", "paper", "scissors"])
        print(f"You chose: {user}")
        print(f"Computer chose: {computer}")

        # Game Logic
        if user == computer:
            print("It's a tie!")
        elif (user == "rock" and computer == "scissors") or \
             (user == "scissors" and computer == "paper") or \
             (user == "paper" and computer == "rock"):
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        # Score Tracking
        print(f"Score -> You: {user_score} | Computer: {computer_score}")

        # Play Again
        again = input("Play again? (yes/no): ").lower()
        if again != "yes":
            print("Final Score:")
            print(f"You: {user_score} | Computer: {computer_score}")
            break

play()