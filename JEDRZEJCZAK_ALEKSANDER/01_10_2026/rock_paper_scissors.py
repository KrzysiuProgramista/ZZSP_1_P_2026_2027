player1 = input("Player 1, enter your choice (rock/paper/scissors): ").lower()
player2 = input("Player 2, enter your choice (rock/paper/scissors): ").lower()

valid = ["rock", "paper", "scissors"]

if player1 not in valid or player2 not in valid:
    print("Invalid choice. Please enter rock, paper or scissors.")
elif player1 == player2:
    print("It's a draw!")
elif (player1 == "rock" and player2 == "scissors") or \
     (player1 == "paper" and player2 == "rock") or \
     (player1 == "scissors" and player2 == "paper"):
    print("Player 1 wins!")
else:
    print("Player 2 wins!")
