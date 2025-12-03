print("Welcome to the Haunted House")

choice1 = input("Do you want to go 'upstairs' or 'downstairs'? ")

if choice1 == "downstairs":
    print("Game Over")
else:
    if choice1 == "upstairs":
        choice2 = input("Do you want to 'enter the room' or 'stay outside'? ")
        if choice2 == "enter the room":
            print("Game Over")
        else:
            if choice2 == "stay outside":
                choice3 = input("Choose between 'ghost', 'vampire', or 'werewolf': ")
                if choice3 == "ghost":
                    print("Game Over")
                else:
                    if choice3 == "vampire":
                        print("Game Over")
                    else:
                        if choice3 == "werewolf":
                            print("You Win")
            else:
                print("Game Over")
    else:
        print("Game Over")
