years = int(input("Enter years of service: "))

more_than_10 = (years > 10)
between_6_10 = (years >= 6 and years <= 10)
less_than_6 = (years < 6)

if more_than_10 == True:
    print("Bonus: 10%")
else:
    if between_6_10 == True:
        print("Bonus: 8%")
    else:
        if less_than_6 == True:
            print("Bonus: 5%")
