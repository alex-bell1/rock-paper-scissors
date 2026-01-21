player1 = input("Enter your name:")
player2 = input("Enter your name:")

games = 0
player1o = 0
player2o = 0
while games <1:
    choice1 = input("Enter your choice rock_paper_scissors:")
    choice2 = input("Enter your choice rock_paper_scissors:")
    games +=1
    if choice1 == "rock" and choice2 == "rock":
        print("Tie")
    elif choice1 == "rock" and choice2 == "paper":
        player2o +=1
    elif choice1 == "paper" and choice2 == "rock":
        player1o +=1
    elif choice1 == "paper" and choice2 == "scissors":
        player2o +=1
    elif choice1 == "scissors" and choice2 == "paper":
        player1o +=1
    elif choice1 == "scissors" and choice2 == "rock":
        player2o +=1
    elif choice1 == "rock" and choice2 == "scissors":
        player1o +=1
    elif choice1 == "scissors" and choice2 == "scissors":
        print("Tie")
    elif choice1 == "paper" and choice2 == "paper":
        print("Tie")
    else:
        print("you should type either rock paper or scissors")

print(player1o, player2o)
if player1o == player2o:
    print("It's a tie!")
elif player1o > player2o:
    print("player1 wins!")
else:
    print("player2 wins!")
