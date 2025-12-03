print("Welcome to the Magic Forest")

direction = input("Do you want to go 'north' or 'south'? ")

if direction == "south":
    print("Game Over")
else:
    if direction == "north":
        choice1 = input("Do you want to 'cross the river' or 'follow the path'? ") 
        if choice1 == "cross the river":
            print("Game Over")
        else:
            if choice1 == "follow the path":
                creature = input("Choose between 'fairy', 'ogre', or 'elf': ")
                if creature == "ogre":
                    print("Game Over")
                else:
                    if creature == "fairy":
                        print("Game Over")
                    else:
                        if creature == "elf":
                            print("You Win")
            else:
                print("Game Over")
    else:
        print("Game Over")
