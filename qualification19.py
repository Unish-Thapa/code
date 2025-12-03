age = int(input("Enter your age: "))
has_degree= input("Do you have a degree? (yes/no): ")

if age >= 18:
    if has_degree == "yes":
        experience = float(input("Enter years of work experience: "))
        if experience > 3:
            print("Highly Eligible.")
        else:
            if experience >= 1:
                print("Eligible.")
            else:
                print("Under Review.")
    else:
        print("Not Eligible: No degree.")
else:
    print("Not Eligible: Age below 18.")
