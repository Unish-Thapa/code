p1 = input("Player 1 (rock/paper/scissors): ")
p2 = input("Player 2 (rock/paper/scissors): ")
is_tie = False
if p1 == p2:
    is_tie = True
else:
    is_tie = False
if is_tie == True:
    print("It's a tie!")
else:
    
    if p1 == "rock":
        if p2 == "scissors":
            print("Player 1 wins!")
        else:
            print("Player 2 wins!")
    else:
        if p1 == "paper":
            if p2 == "rock":
                print("Player 1 wins!")
            else:
                print("Player 2 wins!")
        else:
            if p1 == "scissors":
                if p2 == "paper":
                    print("Player 1 wins!")
                else:
                    print("Player 2 wins!")
