score = int(input("Enter your subject score: "))

if score > 90:
    print("Congratulations! Excellent score.")
else:
    if score >= 50:
        print("Good, but you can improve next time")
    else:
        print("try again")
