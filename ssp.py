import random

choices = {1: "stone", 2: "paper", 3: "scissor"}
player_score = 0
computer_score = 0

print("========================================="")
print("      WELCOME TO STONE PAPER SCISSOR     ")
print("========================================="")

while True:
    print("\n--- CHOOSE YOUR MOVE ---")
    print("1. STONE")
    print("2. PAPER")
    print("3. SCISSOR")
    print("4. EXIT GAME")

    user_input = input("\nEnter your choice (1-4): ")

    # Check if the user entered a valid number
    if not user_input.isdigit() or int(user_input) not in [1, 2, 3, 4]:
        print("Invalid choice! Please enter 1, 2, 3, or 4.")
        continue

    your_choice = int(user_input)

    if your_choice == 4:
        print("\nThanks for playing!")
        print(f"Final Score -> You: {player_score} | Computer: {computer_score}")
        break

    player_move = choices[your_choice]
    computer_move = random.choice(list(choices.values()))

    print("\n-------------------------")
    print(f"You chose      : {player_move.upper()}")
    print(f"Computer chose : {computer_move.upper()}")
    print("-------------------------")

    if player_move == computer_move:
        print("Result: IT'S A TIE!")
    elif (
        (player_move == "stone" and computer_move == "scissor")
        or (player_move == "paper" and computer_move == "stone")
        or (player_move == "scissor" and computer_move == "paper")
    ):
        print("Result: YOU WIN!")
        player_score += 1
    else:
        print("Result: YOU LOSE!")
        computer_score += 1

    print(f"Score -> You: {player_score} | Computer: {computer_score}")
