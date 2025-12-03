current_floor = 5
pressed = int(input())

go_up = (pressed > current_floor)
go_down = (pressed < current_floor)

if go_up == True:
    print("Lift goes up")
else:
    if go_down == True:
        print("Lift goes down")
    else:
        print("Lift stays")